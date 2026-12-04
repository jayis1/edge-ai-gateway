# Author: jayis1. SPDX-License-Identifier: MIT
import binascii
import ctypes
import os
from pathlib import Path
import pty
import subprocess
import sys
import tempfile
import termios
import time
import unittest
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'app'))
from model import FIELDS, analyze, explain, improvement, Session, transition
from transport import Decoder, Serial, load_replay
FIXTURE=ROOT/'firmware/build/demo.cz1'

def encode(row):
    body=('CZ1,'+','.join(str(row[f]) for f in FIELDS)).encode()
    return body+f'*{binascii.crc_hqx(body,65535):04X}\n'.encode()

class ModelTests(unittest.TestCase):
    def test_all_histories_and_witnesses(self):
        class Analysis(ctypes.Structure):
            _fields_=[(k,ctypes.c_uint16) for k in ('budget','centers','diameter','observed_centers')]
        with tempfile.TemporaryDirectory() as tmp:
            lib=Path(tmp)/'engine.so'
            subprocess.run(['gcc','-shared','-fPIC','-O2','-I'+str(ROOT/'firmware'),
                str(ROOT/'firmware/engine.c'),str(ROOT/'firmware/analysis.c'),'-o',str(lib)],check=True)
            c=ctypes.CDLL(str(lib)); c.engine_analyze.argtypes=[ctypes.c_uint16]
            c.engine_analyze.restype=Analysis
            for h in range(65536):
                a=c.engine_analyze(h)
                self.assertEqual(analyze(h),(a.budget,a.centers,a.diameter,a.observed_centers))
        self.assertEqual(analyze(0),(5,0,0,0))
        self.assertEqual(analyze(65535),(4,65535,4,65535))
        self.assertEqual(explain(0,0),(5,()))
        self.assertEqual(explain(0x8001,3),(2,(0,15)))
        self.assertEqual(explain(1,15),(4,(0,)))
        # Independent literal bit-string mismatch counting verifies witness ties.
        for h in (1,3,0x8001,0x117,0x1234,65535):
            for w in range(16):
                costs={v:sum(a!=b for a,b in zip(f'{w:04b}',f'{v:04b}'))
                       for v in range(16) if h&(1<<v)}
                d=max(costs.values())
                self.assertEqual(explain(h,w),(d,tuple(v for v in costs if costs[v]==d)))
                expected=analyze(h|(1<<w))
                self.assertEqual(improvement(h,w),(expected[0],expected[2]))
        for bad in (-1,65536,True):
            with self.assertRaises(ValueError): analyze(bad)
        for bad in (-1,16,True):
            with self.assertRaises(ValueError): explain(1,bad)
    def test_real_encoder_dense_sparse(self):
        session=load_replay(FIXTURE); self.assertEqual(session.total,48)
        self.assertEqual(session.rows[7]['budget'],0)
        self.assertEqual(session.rows[7]['centers'],1)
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
        for key in ['budget','centers','diameter','observed_centers','coverage','raw','hold']:
            wrong=dict(row); wrong[key]+=1
            with self.subTest(key=key),self.assertRaises(ValueError): Decoder().feed(encode(wrong),strict=True)
        data=encode(row); decoder=Decoder()
        self.assertEqual(len(decoder.feed(data[:10]+data)),1)
        self.assertEqual(decoder.errors,1)
        with self.assertRaises(ValueError): Decoder().feed(data.replace(b'CZ1',b'CT1'),strict=True)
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
    def test_gap_requires_new_qualification(self):
        a=load_replay(FIXTURE).rows[-1]; b=dict(a)
        b['now']+=3; b['samples']+=2
        b['gaps']+=1; b['missed']+=1; b['unknown_ms']+=1
        wrong=Decoder().feed(encode(b),strict=True)[0]
        with self.assertRaises(ValueError): transition(a,wrong)
        b['hold']=1; b['credited']=0
        transition(a,Decoder().feed(encode(b),strict=True)[0])
    def test_replay_bounds(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/'fifo'; os.mkfifo(p)
            with self.assertRaises(ValueError): load_replay(p)
            p=Path(tmp)/'file'
            for data in (b'',FIXTURE.read_bytes()+b'CZ1',b'x'*(2*1024*1024+1)):
                p.write_bytes(data)
                with self.assertRaises(ValueError): load_replay(p)
    def test_serial_restore(self):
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
        self.assertIn('Minimax budget',self.app.summary.get())
        self.assertEqual(len(self.app.table.get_children()),16)
        old=[dict(r) for r in self.app.session.rows]
        for target in range(16):
            self.app.target.set(str(target)); self.app.inspect()
            self.assertIn('What-if observed (not recorded)',self.app.result.get())
        self.assertEqual(self.app.session.rows,old)
        self.assertIn('not a test result',self.app.details.get('1.0','end'))
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/'evidence.csv'; self.app.export(p)
            self.assertEqual(p.stat().st_mode&0o777,0o600)
            self.assertIn('author,jayis1',p.read_text())
            self.assertIn('budget,centers,diameter,observed_centers',p.read_text())
            with self.assertRaises(FileExistsError): self.app.export(p)
    def test_singleton_farthest_and_empty(self):
        self.app.target.set('15'); self.app.inspect()
        self.assertIn('undefined',self.app.result.get())
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/'partial.cz1'
            path.write_bytes(b''.join(FIXTURE.read_bytes().splitlines(keepends=True)[:8]))
            self.app.replay(path); self.root.update(); self.app.inspect()
            self.assertIn('Minimax budget 0',self.app.summary.get())
            self.assertIn('Farthest observed words: 0',self.app.result.get())
            self.assertIn('budget 2',self.app.result.get())
            self.assertEqual(self.app.table.item(self.app.table.get_children()[0])['values'][-1],'yes')
            self.assertEqual(self.app.table.item(self.app.table.get_children()[15])['values'][-1],'no')
    def test_live_reconnect_hangup_stale(self):
        master,slave=pty.openpty()
        try:
            self.app.replay(FIXTURE); self.app.connect(os.ttyname(slave))
            self.assertEqual(self.app.summary.get(),'No acquired settings')
            with self.assertRaises(ValueError): self.app.connect(os.ttyname(slave))
            data=FIXTURE.read_bytes().splitlines(keepends=True)
            os.write(master,b''.join(data[:24])); self.app.poll(); self.root.update()
            self.assertEqual(len(self.app.session.rows),24)
            self.assertIn('Minimax budget',self.app.summary.get())
            self.app.last_progress=time.monotonic()-3; self.app.poll()
            self.assertIsNone(self.app.serial); self.assertIn('stale',self.app.warning)
            self.app.connect(os.ttyname(slave))
            os.close(master); master=None; self.app.poll()
            self.assertIsNone(self.app.serial)
        finally:
            if master is not None: os.close(master)
            os.close(slave)
    def test_failed_connection_preserves_evidence(self):
        self.app.replay(FIXTURE); before=list(self.app.session.rows)
        for path in ('/dev/null','/no/such/serial'):
            with self.assertRaises((OSError,ValueError,termios.error)): self.app.connect(path)
            self.assertEqual(self.app.session.rows,before)
        with patch('main.Serial',side_effect=PermissionError('denied')):
            with self.assertRaises(PermissionError): self.app.connect('/dev/ttyACM0')
        self.assertEqual(self.app.session.rows,before)

if __name__=='__main__': unittest.main()
