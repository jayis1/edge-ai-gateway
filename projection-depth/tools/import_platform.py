#!/usr/bin/env python3
# Author: jayis1. SPDX-License-Identifier: MIT
"""Import a pinned, attributed platform. Refuse any existing destination."""
from pathlib import Path
import subprocess
ROOT = Path(__file__).resolve().parents[1]
REV = '65659bf40043051a20fb0bcc6126d088447d1a3c'
FILES = ['firmware/'+s for s in ['board.h','registers.h','drivers/board.c','drivers/clock.c','drivers/serial.c','startup.c','linker.ld','main.c','Makefile','wire.h','wire.c','engine.h','engine.c']]
FILES += ['tests/test_engine.c','tests/test_clock.c','tests/test_serial.c','tests/fixture.c','app/transport.py','app/model.py','app/main.py','tools/generate_hardware.py','tools/check_hardware.py','LICENSE','.gitignore']
for name in FILES:
    if (ROOT/name).exists():
        raise SystemExit('Refusing overwrite: '+name)
for name in FILES:
    text = subprocess.check_output(['git','show',f'{REV}:code-margin/{name}'],cwd=ROOT.parent,text=True)
    for old,new in [('code-margin','projection-depth'),('Code Margin','Projection Depth'),('MARGIN_','DEPTH_'),('CM1','PD1'),('demo.cm1','demo.pd1')]:
        text = text.replace(old,new)
    path=ROOT/name
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(text)
print('Imported platform; device-specific analysis and interface changes required.')
