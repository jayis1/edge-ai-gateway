#!/usr/bin/env python3
# Author: jayis1. SPDX-License-Identifier: MIT
"""Replay Basis: minimum observed-setting checklist with pair-cell witnesses."""
import argparse
import csv
import os
import termios
import time
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from model import FIELDS, Session, analyze, witnesses, PAIRS, project
from transport import Serial, Decoder, load_replay

class App:
    def __init__(self, root):
        analyze(0)  # Build desktop lookup before any live port is opened.
        self.root = root
        self.root.title('Replay Basis — jayis1 — unbuilt prototype')
        self.serial = None
        self.decoder = Decoder()
        self.session = Session('empty')
        self.last_progress = None
        self.last_samples = None
        self.anchor_host = None
        self.device_elapsed = 0
        self.last_device = None
        self.warning = ''
        self.timer = None
        self.path = tk.StringVar(value='/dev/ttyACM0')
        self.status = tk.StringVar(value='disconnected; no evidence')
        self.summary = tk.StringVar(value='No acquired settings')
        self.suggestion = tk.StringVar(value='No suggestion')
        toolbar = ttk.Frame(root, padding=8); toolbar.pack(fill='x')
        ttk.Entry(toolbar, textvariable=self.path, width=32).pack(side='left')
        for name,action in [('Connect',lambda:self.connect(self.path.get())),
                            ('Disconnect',self.disconnect),('Replay',self.choose_replay),
                            ('Export CSV',self.choose_export)]:
            ttk.Button(toolbar,text=name,command=lambda a=action:self.invoke(a)).pack(side='left')
        ttk.Label(root,textvariable=self.status,wraplength=850).pack(fill='x',padx=8)
        book=ttk.Notebook(root); book.pack(fill='both',expand=True,padx=8,pady=8)
        coverage=ttk.Frame(book); book.add(coverage,text='Minimum replay checklist')
        ttk.Label(coverage,textvariable=self.summary).pack(anchor='w')
        ttk.Label(coverage,textvariable=self.suggestion).pack(anchor='w')
        self.table=ttk.Treeview(coverage,columns=('input','seen','state','support'),show='headings',height=16)
        for key,title in [('input','Word / A B C D'),('seen','Observed?'),('state','Selected for replay?'),('support','Essential in every cover?')]:
            self.table.heading(key,text=title); self.table.column(key,width=220)
        self.table.pack(fill='both',expand=True)
        paths=ttk.Frame(book); book.add(paths,text='Pair witnesses')
        self.target=tk.StringVar(value='0')
        self.result=tk.StringVar(value='No retained words')
        ttk.Label(paths,text='Coverage is preserved, not outcomes, durations or safe movement paths').pack()
        ttk.Label(paths,text='Pair cell: 4 × pair index + value; AB AC AD BC BD CD').pack()
        ttk.Spinbox(paths,from_=0,to=23,textvariable=self.target).pack()
        ttk.Button(paths,text='Explain selected witnesses',command=lambda:self.invoke(self.inspect)).pack()
        ttk.Label(paths,textvariable=self.result,wraplength=850).pack()
        detail=ttk.Frame(book); book.add(detail,text='Acquisition / limits')
        self.details=tk.Text(detail,width=95,height=15,state='disabled'); self.details.pack(fill='both',expand=True)
        ttk.Label(root,text='Voltage-free contacts only. Stable observations do not prove causality or correctness.').pack()
        self.timer=root.after(25,self.poll)

    def invoke(self, action):
        try: action()
        except (OSError,ValueError,termios.error) as exc:
            messagebox.showerror('Replay Basis',str(exc),parent=self.root)

    def connect(self,path):
        if self.serial is not None: raise ValueError('Disconnect the owned port first')
        candidate=Serial(path)  # Failed opens must not erase retained evidence.
        self.serial=candidate
        self.decoder=Decoder(); self.session=Session('live serial')
        self.last_progress=time.monotonic(); self.last_samples=None
        self.anchor_host=None; self.last_device=None; self.device_elapsed=0
        self.warning=''; self.render()

    def disconnect(self):
        self.close_stream()
        self.render()

    def close_stream(self):
        if self.serial:
            try: self.decoder.finish()
            except ValueError as exc:
                self.warning='; '.join(s for s in (self.warning,str(exc)) if s)
                self.decoder.buffer=b''  # Account this discarded tail exactly once.
            self.serial.close(); self.serial=None

    def replay(self,path):
        if self.serial is not None: raise ValueError('Disconnect before replay')
        candidate=load_replay(path)
        self.session=candidate; self.decoder=Decoder()
        self.last_progress=None; self.last_samples=None; self.anchor_host=None
        self.last_device=None; self.device_elapsed=0; self.warning=''
        self.render()

    def choose_replay(self):
        path=filedialog.askopenfilename(parent=self.root)
        if path: self.replay(path)

    def choose_export(self):
        path=filedialog.asksaveasfilename(parent=self.root,defaultextension='.csv')
        if path: self.export(path)

    def export(self,path):
        # Exclusive creation, private permissions, metadata even without rows.
        fd=os.open(path,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
        with os.fdopen(fd,'w',newline='') as handle:
            writer=csv.writer(handle)
            writer.writerow(['author','jayis1'])
            writer.writerow(['provenance',self.session.provenance])
            writer.writerow(['connection',self.status.get()])
            writer.writerow(['warning',self.warning or self.session.error])
            writer.writerow(['parser_errors',self.decoder.errors])
            writer.writerow(['initial_fragments',self.decoder.initial_fragments])
            writer.writerow(['total_accepted',self.session.total])
            writer.writerow(['retained_rows',len(self.session.rows)])
            writer.writerow(['progress_age_seconds', '' if self.last_progress is None else
                             f'{time.monotonic()-self.last_progress:.3f}'])
            writer.writerow(FIELDS)
            for row in self.session.rows: writer.writerow([row[f] for f in FIELDS])

    def poll(self):
        try:
            if self.serial is not None:
                host=time.monotonic()
                if self.last_progress is not None and host-self.last_progress > 2:
                    raise ValueError('stale acquisition; reconnect required')
                rows=self.decoder.feed(self.serial.read())
                for row in rows:
                    advanced=self.session.accept(row)
                    if not advanced: continue
                    if self.anchor_host is None:
                        self.anchor_host=host; self.last_device=row['now']
                    else:
                        self.device_elapsed+=(row['now']-self.last_device)&0xffffffff
                        self.last_device=row['now']
                        # Fixed budget does not silently tolerate growing backlog forever.
                        if abs(self.device_elapsed/1000-(host-self.anchor_host)) > 1:
                            raise ValueError('device/host progress mismatch; reconnect required')
                    if self.last_samples is None or row['samples'] > self.last_samples:
                        self.last_progress=host; self.last_samples=row['samples']
                    if row['fault']: raise ValueError('terminal firmware fault '+str(row['fault']))
        except (OSError,ValueError,termios.error) as exc:
            self.warning=str(exc)
            self.close_stream()
        finally:
            self.render()  # Earlier accepted rows survive a later failing row in this read.
            self.timer=self.root.after(25,self.poll)

    def render(self):
        mode='live' if self.serial is not None else 'disconnected'
        self.status.set(f'{mode}; {self.session.provenance}; parser errors {self.decoder.errors}; {self.warning}')
        for child in self.table.get_children(): self.table.delete(child)
        if not self.session.rows:
            self.summary.set('No acquired settings'); self.suggestion.set('No suggestion')
            text='No evidence. Connect a serial device or load a RB1 recording.'
        else:
            row=self.session.rows[-1]
            self.summary.set(f"{row['size']} settings in minimum replay; {row['saved']} omitted; "
                f"{row['coverage'].bit_count()}/24 pair cells observed; "
                f"{row['essential'].bit_count()} essential settings"+
                ('; no history, not a coverage claim' if not row['settings'] else ''))
            m=row['suggestion']
            self.suggestion.set('All configurations observed; replay still preserves pairs only' if m==16 else
                'Unobserved A B C D: '+' '.join(str((m>>i)&1) for i in range(4))+'; record only if representative, never force'+
                (' (historical suggestion)' if self.serial is None else ''))
            for index in range(16):
                observed=bool(row['settings']&(1<<index))
                named=' '.join(str((index>>i)&1) for i in range(4))
                self.table.insert('', 'end', values=(str(index)+': '+named,'yes' if observed else 'no',
                    'yes' if row['basis']&(1<<index) else 'no',
                    'yes' if row['essential']&(1<<index) else 'no'))
            text='\n'.join(f'{key}: {row[key]}' for key in FIELDS)
            text+='\n\n100 consecutive unchanged 1 ms intervals qualify a setting.\n'
            text+='Raw disturbances and missing samples restart qualification.\n'
            text+='Raw word = A + 2*B + 4*C + 8*D. All channels are observed positions.\n'
            text+='A pair-cell witness is not a test result or a physical movement instruction.\n'
            text+='Selected settings cover exactly the observed pairs, not all higher-order patterns.\n'
            text+='Ties use the smallest numeric subset mask; essential means forced in every cover.\n'
            text+='Only the latest 2000 accepted rows are retained for export. No persistent boot identity.'
        self.details.configure(state='normal'); self.details.delete('1.0','end')
        self.details.insert('1.0',text); self.details.configure(state='disabled')
        try: self.inspect()
        except ValueError: self.result.set('Enter a pair cell 0 through 23')

    def inspect(self):
        settings=self.session.rows[-1]['settings'] if self.session.rows else 0
        target=int(self.target.get())
        if not 0<=target<24: raise ValueError('Pair cell outside 0..23')
        basis=analyze(settings)[0]
        a,b=PAIRS[target//4]; value=target%4
        label=f'{"ABCD"[a]}{"ABCD"[b]}={value&1}{value>>1}'
        selected=witnesses(basis)[target]
        all_words=witnesses(settings)[target]
        text=f'{label}: selected witnesses '+(', '.join(map(str,selected)) or 'none — unobserved cell')
        text+='\nAll observed witnesses: '+(', '.join(map(str,all_words)) or 'none')
        text+='\nSelected replay words: '+(', '.join(str(w) for w in range(16) if basis&(1<<w)) or 'none')
        text+=f'\nPreserved pair cells: {project(basis).bit_count()}/24. No result or outcome is implied.'
        self.result.set(text)

    def close(self):
        if self.timer is not None: self.root.after_cancel(self.timer); self.timer=None
        self.close_stream()

def main():
    parser=argparse.ArgumentParser(description='Replay Basis by jayis1')
    parser.add_argument('--replay')
    args=parser.parse_args()
    root=tk.Tk(); app=App(root)
    root.protocol('WM_DELETE_WINDOW',lambda:(app.close(),root.destroy()))
    if args.replay: app.invoke(lambda:app.replay(args.replay))
    root.mainloop()
if __name__=='__main__': main()
