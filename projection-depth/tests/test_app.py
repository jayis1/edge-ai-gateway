# Author: jayis1. SPDX-License-Identifier: MIT
import binascii
import itertools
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
from model import FIELDS, closure, depth, explain, Session, transition
from transport import Decoder, Serial, load_replay
FIXTURE=Path(__file__).resolve().parents[1]/'firmware/build/demo.pd1'

def encode(row):
    body=('PD1,'+','.join(str(row[f]) for f in FIELDS)).encode()
    return body+f'*{binascii.crc_hqx(body,65535):04X}\n'.encode()

class ModelTests(unittest.TestCase):
    def test_all_sets(self):
        # Independently precompute full-word cylinders by tuple coordinates.
        constraints={}
        for order in range(1,5):
            constraints[order]=[]
            for indices in itertools.combinations(range(4),order):
                for assignment in itertools.product((0,1),repeat=order):
                    cylinder=sum(1<<w for w in range(16)
                        if tuple((w>>i)&1 for i in indices)==assignment)
                    constraints[order].append(cylinder)
        for history in range(65536):
            expected_depth=0
            for order in range(1,5):
                want=65535
                for cylinder in constraints[order]:
                    if not history&cylinder: want &= ~cylinder
                self.assertEqual(closure(history,order),want)
                if history and not expected_depth and want==history: expected_depth=order
            self.assertEqual(depth(history),expected_depth)
    def test_explanations(self):
        for history in (0,1,0x8001,0x6996,65535):
            for word in range(16):
                for order in range(1,5):
                    rows=explain(history,word,order)
                    allowed=True
                    for scope,witness in rows:
                        matches=[w for w in range(16) if history&(1<<w) and (w&scope)==(word&scope)]
                        self.assertEqual(witness,min(matches) if matches else None)
                        allowed &= bool(matches)
                    self.assertEqual(allowed,bool(closure(history,order)&(1<<word)))
        self.assertEqual(depth(0),0)
        self.assertEqual(depth(0x8001),2)
        self.assertEqual(depth(0x6996),4)
        self.assertEqual(depth(65535),1)
        for word,order in [(-1,1),(16,2),(True,1),(0,0),(0,5)]:
            with self.assertRaises(ValueError): explain(1,word,order)
    def test_real_encoder(self):
        session=load_replay(FIXTURE)
        self.assertEqual(session.total,48)
        data=subprocess.check_output([str(FIXTURE.parent/'fixture'),'--dense'])
        decoder=Decoder(); dense=Session('synthetic dense')
        for offset in range(0,len(data),4096):
            for row in decoder.feed(data[offset:offset+4096],strict=True): dense.accept(row)
        decoder.finish()
        self.assertEqual(dense.total,960)
        self.assertEqual(dense.rows[-1],session.rows[-1])
        for i,a in enumerate(session.rows):
            for b in session.rows[i+1:]: transition(a,b)
    def test_crc_valid_false_summary(self):
        row=load_replay(FIXTURE).rows[-1]
        for key in ['depth','join1','join2','join3','coverage','raw','hold']:
            wrong=dict(row); wrong[key]=row[key]+1
            with self.subTest(key=key),self.assertRaises(ValueError): Decoder().feed(encode(wrong),strict=True)
        data=encode(row); decoder=Decoder()
        self.assertEqual(len(decoder.feed(data[:10]+data)),1)
        self.assertEqual(decoder.errors,1)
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
            path=Path(tmp)/'fifo'; os.mkfifo(path)
            with self.assertRaises(ValueError): load_replay(path)
            path=Path(tmp)/'file'
            for data in (b'',FIXTURE.read_bytes()+b'PD1',b'x'*(2*1024*1024+1)):
                path.write_bytes(data)
                with self.assertRaises(ValueError): load_replay(path)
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
        self.assertIn('empirical depth',self.app.summary.get())
        self.assertEqual(len(self.app.table.get_children()),16)
        self.app.reading.set('0'); self.app.order.set('2'); self.app.inspect()
        self.assertIn('observed',self.app.result.get())
        self.assertIn('not physical impossibility',self.app.details.get('1.0','end'))
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/'evidence.csv'; self.app.export(path)
            self.assertEqual(path.stat().st_mode&0o777,0o600)
            self.assertIn('author,jayis1',path.read_text())
            self.assertIn('depth,join1,join2,join3',path.read_text())
            with self.assertRaises(FileExistsError): self.app.export(path)
    def test_live_reconnect_hangup_stale(self):
        master,slave=pty.openpty()
        try:
            self.app.replay(FIXTURE); self.app.connect(os.ttyname(slave))
            self.assertEqual(self.app.summary.get(),'No acquired settings')
            with self.assertRaises(ValueError): self.app.connect(os.ttyname(slave))
            data=FIXTURE.read_bytes().splitlines(keepends=True)
            os.write(master,b''.join(data[:16])); self.app.poll(); self.root.update()
            self.assertEqual(len(self.app.session.rows),16)
            self.assertIn('empirical depth 2',self.app.summary.get())
            self.app.reading.set('1'); self.app.order.set('1'); self.app.inspect()
            self.assertIn('PHANTOM',self.app.result.get())
            self.app.order.set('2'); self.app.inspect()
            self.assertIn('excluded',self.app.result.get())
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
            self.app.connect(os.ttyname(slave)); os.write(master,b'PD1,123'); self.app.poll()
            self.app.disconnect(); self.assertEqual(self.app.decoder.errors,1)
            self.app.disconnect(); self.assertEqual(self.app.decoder.errors,1)
        finally: os.close(master); os.close(slave)

if __name__=='__main__': unittest.main()
