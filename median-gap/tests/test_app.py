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
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'app'))
from model import FIELDS, analyze, support, witnesses, median, Session, transition
from transport import Decoder, Serial, load_replay
ROOT=Path(__file__).resolve().parents[1]
FIXTURE=ROOT/'firmware/build/demo.md1'

def encode(row):
    body=('MD1,'+','.join(str(row[f]) for f in FIELDS)).encode()
    return body+f'*{binascii.crc_hqx(body,65535):04X}\n'.encode()

class ModelTests(unittest.TestCase):
    def test_all_sets_against_exhaustively_verified_c(self):
        class Analysis(ctypes.Structure):
            _fields_=[('holes',ctypes.c_uint16),('triples',ctypes.c_uint16),
                      ('max_support',ctypes.c_uint16),('first',ctypes.c_uint8)]
        with tempfile.TemporaryDirectory() as tmp:
            lib=Path(tmp)/'engine.so'
            subprocess.run(['gcc','-shared','-fPIC','-O2','-I'+str(ROOT/'firmware'),
                str(ROOT/'firmware/engine.c'),str(ROOT/'firmware/analysis.c'),'-o',str(lib)],check=True)
            c=ctypes.CDLL(str(lib)); c.engine_analyze.argtypes=[ctypes.c_uint16]; c.engine_analyze.restype=Analysis
            for h in range(65536):
                expected=c.engine_analyze(h)
                self.assertEqual(analyze(h),(expected.holes,expected.triples,expected.max_support,expected.first))
    def test_witnesses_and_empty_history(self):
        for h in (0,1,3,0xffff): self.assertEqual(analyze(h),(0,0,0,16))
        h=(1<<3)|(1<<5)|(1<<6)
        self.assertEqual(analyze(h),(128,1,1,7))
        self.assertEqual(witnesses(h)[7],((3,5,6),))
        self.assertEqual(analyze(h|(1<<7)),(0,0,0,16))
        for h in (0,1,0x68,0x8b,0xf,0x800b,0x1234,0xffff):
            for target,parents in enumerate(witnesses(h)):
                self.assertEqual(len(parents),support(h)[target])
                for triple in parents:
                    self.assertEqual(len(set(triple)),3)
                    self.assertTrue(all(h&(1<<w) for w in triple))
                    self.assertEqual(median(*triple),target)
        for bad in (-1,65536):
            with self.assertRaises(ValueError): analyze(bad)
        for bad in (-1,16,True):
            with self.assertRaises(ValueError): median(0,1,bad)
    def test_real_encoder_dense_sparse(self):
        session=load_replay(FIXTURE); self.assertEqual(session.total,48)
        data=subprocess.check_output([str(FIXTURE.parent/'fixture'),'--dense'])
        decoder=Decoder(); dense=Session('synthetic dense')
        for offset in range(0,len(data),4096):
            for row in decoder.feed(data[offset:offset+4096],strict=True): dense.accept(row)
        decoder.finish(); self.assertEqual(dense.total,960)
        self.assertEqual(dense.rows[-1],session.rows[-1])
        for i,a in enumerate(session.rows):
            for b in session.rows[i+1:]: transition(a,b)
    def test_crc_valid_false_summary(self):
        row=load_replay(FIXTURE).rows[-1]
        for key in ['holes','triples','max_support','first','coverage','raw','hold']:
            wrong=dict(row); wrong[key]+=1
            with self.subTest(key=key),self.assertRaises(ValueError): Decoder().feed(encode(wrong),strict=True)
        data=encode(row); decoder=Decoder()
        self.assertEqual(len(decoder.feed(data[:10]+data)),1); self.assertEqual(decoder.errors,1)
        decoder.feed(data[:8])
        with self.assertRaises(ValueError): decoder.finish()
    def test_sparse_freeze(self):
        a=load_replay(FIXTURE).rows[-1]; b=dict(a); b['now']+=100
        with self.assertRaises(ValueError): transition(a,b)
        b['fault']=4; transition(a,b)
        b['settings']^=1
        with self.assertRaises(ValueError): transition(a,b)
    def test_replay_bounds(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/'fifo'; os.mkfifo(p)
            with self.assertRaises(ValueError): load_replay(p)
            p=Path(tmp)/'file'
            for data in (b'',FIXTURE.read_bytes()+b'MD1',b'x'*(2*1024*1024+1)):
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
        self.assertIn('missing medians',self.app.summary.get())
        self.assertEqual(len(self.app.table.get_children()),16)
        self.app.target.set('7'); self.app.inspect()
        self.assertIn('3 / 5 / 6',self.app.result.get())
        self.assertIn('not physical feasibility',self.app.details.get('1.0','end'))
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/'evidence.csv'; self.app.export(p)
            self.assertEqual(p.stat().st_mode&0o777,0o600)
            self.assertIn('author,jayis1',p.read_text())
            self.assertIn('holes,triples,max_support,first',p.read_text())
            with self.assertRaises(FileExistsError): self.app.export(p)
    def test_live_reconnect_hangup_stale(self):
        master,slave=pty.openpty()
        try:
            self.app.replay(FIXTURE); self.app.connect(os.ttyname(slave))
            self.assertEqual(self.app.summary.get(),'No acquired settings')
            with self.assertRaises(ValueError): self.app.connect(os.ttyname(slave))
            data=FIXTURE.read_bytes().splitlines(keepends=True)
            os.write(master,b''.join(data[:24])); self.app.poll(); self.root.update()
            self.assertEqual(len(self.app.session.rows),24)
            self.assertIn('1 missing medians',self.app.summary.get())
            self.app.target.set('7'); self.app.inspect()
            self.assertIn('3 / 5 / 6',self.app.result.get()); self.assertIn('unobserved',self.app.result.get())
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
            self.app.connect(os.ttyname(slave)); os.write(master,b'MD1,123'); self.app.poll()
            self.app.disconnect(); self.assertEqual(self.app.decoder.errors,1)
            self.app.disconnect(); self.assertEqual(self.app.decoder.errors,1)
        finally: os.close(master); os.close(slave)
if __name__=='__main__': unittest.main()
