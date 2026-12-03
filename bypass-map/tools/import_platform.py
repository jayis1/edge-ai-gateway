#!/usr/bin/env python3
# Author: jayis1. SPDX-License-Identifier: MIT
"""One-time provenance import. Refuse all overwrites; not a build step."""
from pathlib import Path
import subprocess
ROOT = Path(__file__).resolve().parents[1]
REV = 'fd2d02ccc5d760800e6cd779da7e0e0995bf6bb7'
FILES = ['firmware/'+s for s in ['board.h','registers.h','drivers/board.c','drivers/clock.c','drivers/serial.c','startup.c','linker.ld','main.c','Makefile','wire.h','wire.c','engine.h','engine.c']]
FILES += ['tests/test_engine.c','tests/test_clock.c','tests/test_serial.c','tests/fixture.c','app/transport.py','app/model.py','app/main.py','tools/generate_hardware.py','tools/check_hardware.py','LICENSE','.gitignore']
for name in FILES:
    if (ROOT/name).exists(): raise SystemExit('Refusing overwrite: '+name)
for name in FILES:
    text = subprocess.check_output(['git','show',f'{REV}:symmetry-orbit/{name}'],cwd=ROOT.parent,text=True)
    for old,new in [('symmetry-orbit','bypass-map'),('Symmetry Orbit','Bypass Map'),('SYMMETRY_','BYPASS_'),('SY1','BM1'),('demo.sy1','demo.bm1')]:
        text = text.replace(old,new)
    path=ROOT/name
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(text)
print('Platform imported; device-specific analysis, protocol and screens must be specialized.')
