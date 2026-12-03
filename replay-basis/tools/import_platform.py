#!/usr/bin/env python3
# Author: jayis1. SPDX-License-Identifier: MIT
"""One-time platform provenance import. Refuses existing destination files."""
from pathlib import Path
import subprocess
ROOT = Path(__file__).resolve().parents[1]
REV = 'c80b88c49d8a7cf73da3d7f056f571edd490c61d'
FILES = ['firmware/'+s for s in ['board.h','registers.h','drivers/board.c','drivers/clock.c','drivers/serial.c','startup.c','linker.ld','main.c','Makefile','wire.h','wire.c','engine.h','engine.c']]
FILES += ['tests/test_engine.c','tests/test_clock.c','tests/test_serial.c','tests/test_cache.c','tests/fixture.c','app/transport.py','app/model.py','app/main.py','tools/generate_hardware.py','tools/check_hardware.py','LICENSE','.gitignore']
for name in FILES:
    if (ROOT/name).exists():
        raise SystemExit('Refusing overwrite: '+name)
for name in FILES:
    text = subprocess.check_output(['git','show',f'{REV}:median-gap/{name}'],cwd=ROOT.parent,text=True)
    for old,new in [('median-gap','replay-basis'),('Median Gap','Replay Basis'),('MEDIAN_','REPLAY_'),('MD1','RB1'),('demo.md1','demo.rb1')]:
        text = text.replace(old,new)
    path=ROOT/name
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(text)
print('Imported platform; specialize analysis, protocol and interface before use.')
