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
from model import FIELDS, analyze, Session, transition, explain
from transport import Decoder, Serial, load_replay
FIXTURE=ROOT/'firmware/build/demo.xe1'

def encode(row):
    body=('XE1,'+','.join(str(row[f]) for f in FIELDS)).encode()
    return body+f'*{binascii.crc_hqx(body,65535):04X}\n'.encode()

class ModelTests(unittest.TestCase):
    def test_summaries_and_witnesses(self):
        class Analysis(ctypes.Structure):
            _fields_=[('envelope',ctypes.c_uint16),('rank',ctypes.c_uint16),
                      ('checks',ctypes.c_uint16),('holes',ctypes.c_uint16)]
        with tempfile.TemporaryDirectory() as tmp:
            lib=Path(tmp)/'engine.so'
            subprocess.run(['gcc','-shared','-fPIC','-O2','-I'+str(ROOT/'firmware'),
                str(ROOT/'firmware/engine.c'),str(ROOT/'firmware/analysis.c'),'-o',str(lib)],check=True)
            c=ctypes.CDLL(str(lib)); c.engine_analyze.argtypes=[ctypes.c_uint16]; c.engine_analyze.restype=Analysis
            for h in range(65536):
                a=c.engine_analyze(h)
                self.assertEqual(analyze(h),(a.envelope,a.rank,a.checks,a.holes))
        self.assertEqual(analyze(65535),(65535,0,0,0))
        self.assertEqual(analyze(0),(0,5,0,0))
        self.assertEqual(explain(0,0),('empty',()))
        from functools import reduce
        from operator import xor
        for h in (1,3,0x16,0x117,0x1234,65535):
            for target in range(16):
                kind,witness=explain(h,target)
                if kind=='excluded':
                    self.assertTrue(witness)
                    for m,r in witness:
                        self.assertNotEqual((target&m).bit_count()%2,r)
                        self.assertTrue(all((w&m).bit_count()%2==r for w in range(16) if h&(1<<w)))
                else:
                    self.assertEqual(len(witness)%2,1)
                    self.assertLessEqual(len(witness),5)
                    self.assertEqual(reduce(xor,witness),target)
                    self.assertTrue(all(h&(1<<w) for w in witness))
                    self.assertEqual(kind=='observed',bool(h&(1<<target)))
        self.assertEqual(explain(0x117,15),('hole',(0,1,2,4,8)))
        self.assertEqual(explain(0x16,7),('hole',(1,2,4)))
        for bad in (-1,65536,True):
            with self.assertRaises(ValueError): analyze(bad)
    def test_shortest_witness_bruteforce(self):
        # Enumerate literal odd subsets, independently of model's state DP.
        from functools import reduce
        from operator import xor
        for history in (0x16,0x117,0x1234,0xffff):
            expected={}
            subset=history
            while subset:
                if subset.bit_count()%2:
                    parents=tuple(w for w in range(16) if subset&(1<<w))
                    value=reduce(xor,parents)
                    if value not in expected or (len(parents),parents)<(len(expected[value]),expected[value]):
                        expected[value]=parents
                subset=(subset-1)&history
            for value,parents in expected.items():
                self.assertEqual(explain(history,value)[1],parents)
    def test_real_encoder_dense_sparse(self):
        session=load_replay(FIXTURE); self.assertEqual(session.total,48)
        self.assertEqual(session.rows[23]['holes'],1<<7)
        self.assertEqual(session.rows[23]['rank'],2)
        self.assertEqual(session.rows[31]['holes'],0)
        self.assertEqual(session.rows[39]['rank'],1)
        self.assertEqual(session.rows[-1]['rank'],0)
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
        for key in ['envelope','rank','checks','holes','coverage','raw','hold']:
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
            for data in (b'',FIXTURE.read_bytes()+b'XE1',b'x'*(2*1024*1024+1)):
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
        self.assertIn('independent parity checks',self.app.summary.get())
        self.assertEqual(len(self.app.table.get_children()),16)
        self.app.target.set('0'); self.app.inspect()
        self.assertIn('Word 0:',self.app.result.get())
        self.assertIn('not a test result',self.app.details.get('1.0','end'))
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/'evidence.csv'; self.app.export(p)
            self.assertEqual(p.stat().st_mode&0o777,0o600)
            self.assertIn('author,jayis1',p.read_text())
            self.assertIn('envelope,rank,checks,holes',p.read_text())
            with self.assertRaises(FileExistsError): self.app.export(p)
    def test_real_encoder_hole_explanation_screen(self):
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/'partial.xe1'
            path.write_bytes(b''.join(FIXTURE.read_bytes().splitlines(keepends=True)[:24]))
            self.app.replay(path); self.root.update()
            self.assertIn('1 unseen holes',self.app.summary.get())
            self.app.target.set('7'); self.app.inspect()
            self.assertIn('Word 7: hole',self.app.result.get())
            self.assertIn('1 XOR 2 XOR 4 = 7',self.app.result.get())
            self.app.target.set('0'); self.app.inspect()
            self.assertIn('Word 0: excluded',self.app.result.get())
            self.assertIn('A XOR B XOR C = 1',self.app.result.get())
    def test_live_reconnect_hangup_stale(self):
        master,slave=pty.openpty()
        try:
            self.app.replay(FIXTURE); self.app.connect(os.ttyname(slave))
            self.assertEqual(self.app.summary.get(),'No acquired settings')
            with self.assertRaises(ValueError): self.app.connect(os.ttyname(slave))
            data=FIXTURE.read_bytes().splitlines(keepends=True)
            os.write(master,b''.join(data[:24])); self.app.poll(); self.root.update()
            self.assertEqual(len(self.app.session.rows),24)
            self.assertIn('independent parity checks',self.app.summary.get())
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
            self.app.connect(os.ttyname(slave)); os.write(master,b'XE1,123'); self.app.poll()
            self.app.disconnect(); self.assertEqual(self.app.decoder.errors,1)
            self.app.disconnect(); self.assertEqual(self.app.decoder.errors,1)
        finally: os.close(master); os.close(slave)
if __name__=='__main__': unittest.main()
