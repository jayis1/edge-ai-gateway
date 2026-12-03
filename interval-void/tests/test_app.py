# Author: jayis1. SPDX-License-Identifier: MIT
import binascii
import ctypes
import os
from pathlib import Path
import pty
import subprocess
import sys
import tempfile
import time
import unittest
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'app'))
from model import FIELDS, analyze, Session, transition, explain, route, interval
from transport import Decoder, Serial, load_replay
FIXTURE=ROOT/'firmware/build/demo.iv1'

def encode(row):
    body=('IV1,'+','.join(str(row[f]) for f in FIELDS)).encode()
    return body+f'*{binascii.crc_hqx(body,65535):04X}\n'.encode()

class ModelTests(unittest.TestCase):
    def test_summaries_and_witnesses(self):
        class Analysis(ctypes.Structure):
            _fields_=[('envelope',ctypes.c_uint16),('pair_gaps',ctypes.c_uint16),
                      ('max_missing',ctypes.c_uint16),('holes',ctypes.c_uint16)]
        with tempfile.TemporaryDirectory() as tmp:
            lib=Path(tmp)/'engine.so'
            subprocess.run(['gcc','-shared','-fPIC','-O2','-I'+str(ROOT/'firmware'),
                str(ROOT/'firmware/engine.c'),str(ROOT/'firmware/analysis.c'),'-o',str(lib)],check=True)
            c=ctypes.CDLL(str(lib)); c.engine_analyze.argtypes=[ctypes.c_uint16]; c.engine_analyze.restype=Analysis
            for h in range(65536):
                a=c.engine_analyze(h)
                self.assertEqual(analyze(h),(a.envelope,a.pair_gaps,a.max_missing,a.holes))
        self.assertEqual(analyze(65535),(65535,0,0,0))
        self.assertEqual(analyze(0),(0,0,0,0))
        self.assertEqual(explain(0,0),('empty',()))
        for h in (1,3,0x16,0x117,0x1234,65535):
            for target in range(16):
                kind,witness=explain(h,target)
                self.assertEqual(kind=='observed',bool(h&(1<<target)))
                expected=tuple((a,b) for a in range(16) for b in range(a+1,16)
                    if h&(1<<a) and h&(1<<b) and ((a^target)&(b^target))==0)
                self.assertEqual(witness,expected)
                self.assertEqual(kind=='hole',not h&(1<<target) and bool(expected))
        self.assertEqual(explain(0xB,2),('hole',((0,3),)))
        self.assertEqual(explain(0xB,4),('outside',()))
        for bad in (-1,65536,True):
            with self.assertRaises(ValueError): analyze(bad)
    def test_shortest_routes_exhaustive(self):
        from itertools import permutations
        for a in range(16):
            for b in range(16):
                members=set()
                for order in permutations([i for i in range(4) if (a^b)&(1<<i)]):
                    w=a; members.add(w)
                    for bit in order: w^=1<<bit; members.add(w)
                self.assertEqual(interval(a,b),sum(1<<w for w in members))
                for target in range(16):
                    if target not in members:
                        with self.assertRaises(ValueError): route(a,b,target)
                        continue
                    path=route(a,b,target)
                    self.assertEqual(path[0],a); self.assertEqual(path[-1],b)
                    self.assertIn(target,path)
                    self.assertEqual(len(path)-1,(a^b).bit_count())
                    self.assertTrue(all((x^y).bit_count()==1 for x,y in zip(path,path[1:])))
    def test_real_encoder_dense_sparse(self):
        session=load_replay(FIXTURE); self.assertEqual(session.total,48)
        self.assertEqual(session.rows[23]['holes'],1<<2)
        self.assertEqual(session.rows[23]['pair_gaps'],1)
        self.assertEqual(session.rows[31]['holes'],0)
        self.assertEqual(session.rows[39]['max_missing'],11)
        self.assertEqual(session.rows[-1]['max_missing'],10)
        data=subprocess.check_output([str(FIXTURE.parent/'fixture'),'--dense'])
        decoder=Decoder(); dense=Session('synthetic dense')
        for offset in range(0,len(data),4096):
            for row in decoder.feed(data[offset:offset+4096],strict=True): dense.accept(row)
        decoder.finish(); self.assertEqual(dense.total,960)
        self.assertEqual(dense.rows[-1],session.rows[-1])
        for i,a in enumerate(session.rows):
            for b in session.rows[i+1:]: transition(a,b)
    def test_false_summary_and_framing(self):
        row=load_replay(FIXTURE).rows[-1]
        for key in ['envelope','pair_gaps','max_missing','holes','coverage','raw','hold']:
            wrong=dict(row); wrong[key]+=1
            with self.subTest(key=key),self.assertRaises(ValueError): Decoder().feed(encode(wrong),strict=True)
        data=encode(row); decoder=Decoder()
        self.assertEqual(len(decoder.feed(data[:10]+data)),1); self.assertEqual(decoder.errors,1)
        decoder.feed(data[:8])
        with self.assertRaises(ValueError): decoder.finish()
    def test_sparse_freeze_and_rollback(self):
        a=load_replay(FIXTURE).rows[-1]; b=dict(a); b['now']+=100
        with self.assertRaises(ValueError): transition(a,b)
        b['fault']=4; transition(a,b)
        b['settings']^=1
        with self.assertRaises(ValueError): transition(a,b)
        s=Session('test'); s.accept(a)
        b=dict(a); b['samples']-=1; b['now']+=100
        with self.assertRaises(ValueError): s.accept(b)
        with self.assertRaises(ValueError): s.accept(a)
    def test_sparse_gap_cannot_retain_qualification(self):
        a=load_replay(FIXTURE).rows[-1]
        b=dict(a)
        b['now']+=3; b['samples']+=2
        b['gaps']+=1; b['missed']+=1; b['unknown_ms']+=1
        # Both endpoints pass individual validation and CRC; a gap necessarily
        # clears hold, leaving at most one subsequent acquired interval here.
        session=Session('synthetic impossible gap')
        session.accept(a)
        wrong=Decoder().feed(encode(b),strict=True)[0]
        with self.assertRaises(ValueError): session.accept(wrong)
        b['hold']=1; b['credited']=0
        legal=Session('synthetic permitted sparse gap'); legal.accept(a)
        self.assertTrue(legal.accept(Decoder().feed(encode(b),strict=True)[0]))
    def test_replay_bounds(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/'fifo'; os.mkfifo(p)
            with self.assertRaises(ValueError): load_replay(p)
            p=Path(tmp)/'file'
            for data in (b'',FIXTURE.read_bytes()+b'IV1',b'x'*(2*1024*1024+1)):
                p.write_bytes(data)
                with self.assertRaises(ValueError): load_replay(p)
    def test_serial_restore(self):
        import termios
        master,slave=pty.openpty()
        try:
            old=termios.tcgetattr(slave)
            with patch('transport.termios.tcflush',side_effect=termios.error('failure')):
                with self.assertRaises(termios.error): Serial(os.ttyname(slave))
            self.assertEqual(termios.tcgetattr(slave),old)
            port=Serial(os.ttyname(slave)); os.write(master,b'hello'); time.sleep(.02)
            self.assertEqual(port.read(),b'hello'); port.close()
            self.assertEqual(termios.tcgetattr(slave),old)
        finally: os.close(master); os.close(slave)

class GuiTests(unittest.TestCase):
    def setUp(self):
        import tkinter as tk
        from main import App
        self.root=tk.Tk(); self.root.withdraw(); self.app=App(self.root)
    def tearDown(self):
        self.app.close(); self.root.destroy()
    def test_screens_inspector_export(self):
        self.app.replay(FIXTURE); self.root.update()
        self.assertIn('pairs with gaps',self.app.summary.get())
        self.assertEqual(len(self.app.table.get_children()),16)
        self.app.target.set('0'); self.app.inspect()
        self.assertIn('Word 0:',self.app.result.get())
        self.assertIn('not a test result',self.app.details.get('1.0','end'))
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/'evidence.csv'; self.app.export(p)
            self.assertEqual(p.stat().st_mode&0o777,0o600)
            self.assertIn('author,jayis1',p.read_text())
            self.assertIn('envelope,pair_gaps,max_missing,holes',p.read_text())
            with self.assertRaises(FileExistsError): self.app.export(p)
    def test_real_encoder_hole_explanation_screen(self):
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/'partial.iv1'
            path.write_bytes(b''.join(FIXTURE.read_bytes().splitlines(keepends=True)[:24]))
            self.app.replay(path); self.root.update()
            self.assertIn('1 unseen holes',self.app.summary.get())
            self.app.target.set('2'); self.app.inspect()
            self.assertIn('Word 2: hole',self.app.result.get())
            self.assertIn('0 -> 2 -> 3',self.app.result.get())
            self.app.target.set('4'); self.app.inspect()
            self.assertIn('Word 4: outside',self.app.result.get())
    def test_live_reconnect_hangup_stale(self):
        master,slave=pty.openpty()
        try:
            self.app.replay(FIXTURE); self.app.connect(os.ttyname(slave))
            self.assertEqual(self.app.summary.get(),'No acquired settings')
            with self.assertRaises(ValueError): self.app.connect(os.ttyname(slave))
            data=FIXTURE.read_bytes().splitlines(keepends=True)
            os.write(master,b''.join(data[:24])); self.app.poll(); self.root.update()
            self.assertEqual(len(self.app.session.rows),24)
            self.assertIn('pairs with gaps',self.app.summary.get())
            self.app.last_progress=time.monotonic()-3; self.app.poll()
            self.assertIsNone(self.app.serial); self.assertIn('stale',self.app.warning)
            self.app.connect(os.ttyname(slave)); self.assertFalse(self.app.session.rows)
            os.close(master); master=None; self.app.poll()
            self.assertIsNone(self.app.serial); self.assertIn('disconnect',self.app.warning)
        finally:
            if master is not None: os.close(master)
            os.close(slave)
    def test_failed_open_preserves(self):
        import termios
        self.app.replay(FIXTURE); old=self.app.session
        with self.assertRaises((OSError,termios.error)): self.app.connect('/dev/null')
        self.assertIs(self.app.session,old)
    def test_disconnect_accounts_tail(self):
        master,slave=pty.openpty()
        try:
            self.app.connect(os.ttyname(slave)); os.write(master,b'IV1,123'); self.app.poll()
            self.app.disconnect(); self.assertEqual(self.app.decoder.errors,1)
            self.app.disconnect(); self.assertEqual(self.app.decoder.errors,1)
        finally: os.close(master); os.close(slave)
if __name__=='__main__': unittest.main()
