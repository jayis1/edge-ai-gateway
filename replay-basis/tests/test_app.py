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
from model import FIELDS, analyze, project, cells, Session, transition, witnesses
from transport import Decoder, Serial, load_replay
FIXTURE=ROOT/'firmware/build/demo.rb1'

def encode(row):
    body=('RB1,'+','.join(str(row[f]) for f in FIELDS)).encode()
    return body+f'*{binascii.crc_hqx(body,65535):04X}\n'.encode()

class ModelTests(unittest.TestCase):
    def test_summaries_and_witnesses(self):
        class Analysis(ctypes.Structure):
            _fields_=[('basis',ctypes.c_uint16),('size',ctypes.c_uint16),
                      ('essential',ctypes.c_uint16),('saved',ctypes.c_uint8)]
        with tempfile.TemporaryDirectory() as tmp:
            lib=Path(tmp)/'engine.so'
            subprocess.run(['gcc','-shared','-fPIC','-O2','-I'+str(ROOT/'firmware'),
                str(ROOT/'firmware/engine.c'),str(ROOT/'firmware/analysis.c'),'-o',str(lib)],check=True)
            c=ctypes.CDLL(str(lib)); c.engine_analyze.argtypes=[ctypes.c_uint16]; c.engine_analyze.restype=Analysis
            for h in range(65536):
                a=c.engine_analyze(h)
                self.assertEqual(analyze(h),(a.basis,a.size,a.essential,a.saved))
        basis,size,essential,saved=analyze(65535)
        self.assertEqual((size,essential,saved),(5,0,11))
        self.assertEqual(project(basis),0xffffff)
        self.assertEqual(analyze(0),(0,0,0,0))
        for h in (1,3,0x68,0x1234,65535):
            selected=analyze(h)[0]
            for i,words in enumerate(witnesses(selected)):
                self.assertEqual(bool(words),bool(project(h)&(1<<i)))
                self.assertTrue(all(selected&(1<<w) and cells(w)&(1<<i) for w in words))
        for bad in (-1,65536,True):
            with self.assertRaises(ValueError): analyze(bad)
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
    def test_false_summary_and_framing(self):
        row=load_replay(FIXTURE).rows[-1]
        for key in ['basis','size','essential','saved','coverage','raw','hold']:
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
            for data in (b'',FIXTURE.read_bytes()+b'RB1',b'x'*(2*1024*1024+1)):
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
        self.assertIn('minimum replay',self.app.summary.get())
        self.assertEqual(len(self.app.table.get_children()),16)
        self.app.target.set('0'); self.app.inspect()
        self.assertIn('AB=00',self.app.result.get())
        self.assertIn('not a test result',self.app.details.get('1.0','end'))
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/'evidence.csv'; self.app.export(p)
            self.assertEqual(p.stat().st_mode&0o777,0o600)
            self.assertIn('author,jayis1',p.read_text())
            self.assertIn('basis,size,essential,saved',p.read_text())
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
            self.assertIn('minimum replay',self.app.summary.get())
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
            self.app.connect(os.ttyname(slave)); os.write(master,b'RB1,123'); self.app.poll()
            self.app.disconnect(); self.assertEqual(self.app.decoder.errors,1)
            self.app.disconnect(); self.assertEqual(self.app.decoder.errors,1)
        finally: os.close(master); os.close(slave)
if __name__=='__main__': unittest.main()
