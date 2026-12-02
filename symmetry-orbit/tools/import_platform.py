#!/usr/bin/env python3
# Author: jayis1. SPDX-License-Identifier: MIT
"""Import attributed platform from an immutable revision; never overwrite."""
from pathlib import Path
import subprocess
ROOT = Path(__file__).resolve().parents[1]
REV = 'e587989d6dd523b4be7610b2b58e115e6e3b810f'
FILES = ['firmware/'+s for s in ['board.h','registers.h','drivers/board.c','drivers/clock.c','drivers/serial.c','startup.c','linker.ld','main.c','Makefile','wire.h','wire.c','engine.h','engine.c']]
FILES += ['tests/test_engine.c','tests/test_clock.c','tests/test_serial.c','tests/fixture.c','app/transport.py','app/model.py','app/main.py','tools/generate_hardware.py','tools/check_hardware.py','LICENSE','.gitignore']
for name in FILES:
    if (ROOT/name).exists():
        raise SystemExit('Refusing overwrite: '+name)
for name in FILES:
    text = subprocess.check_output(['git','show',f'{REV}:projection-depth/{name}'],cwd=ROOT.parent,text=True)
    for old,new in [('projection-depth','symmetry-orbit'),('Projection Depth','Symmetry Orbit'),('DEPTH_','SYMMETRY_'),('PD1','SY1'),('demo.pd1','demo.sy1')]:
        text = text.replace(old,new)
    path=ROOT/name
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(text)
print('Imported platform; analysis, telemetry and screens require specialization.')
