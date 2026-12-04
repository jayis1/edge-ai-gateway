#!/usr/bin/env python3
# Author: jayis1. SPDX-License-Identifier: MIT
"""One-time immutable import of jayis1's platform, not a build command."""
from pathlib import Path
import subprocess
ROOT=Path(__file__).resolve().parents[1]
REV='6dadab4f04a33f04298d8bc00371ce88f15da855'
FILES=['firmware/'+s for s in ['board.h','registers.h','drivers/board.c','drivers/clock.c','drivers/serial.c','startup.c','linker.ld','main.c','Makefile','wire.h','wire.c','engine.h','engine.c']]
FILES+=['tests/test_engine.c','tests/test_clock.c','tests/test_serial.c','tests/test_cache.c','tests/fixture.c','app/transport.py','app/model.py','app/main.py','tools/generate_hardware.py','tools/check_hardware.py','LICENSE','.gitignore']
for name in FILES:
    if (ROOT/name).exists(): raise SystemExit('Refusing overwrite: '+name)
for name in FILES:
    text=subprocess.check_output(['git','show',f'{REV}:interval-void/{name}'],cwd=ROOT.parent,text=True)
    for old,new in [('interval-void','cover-radius'),('Interval Void','Cover Radius'),('INTERVAL_','COVER_'),('IV1','CV1'),('demo.iv1','demo.cv1')]:
        text=text.replace(old,new)
    path=ROOT/name; path.parent.mkdir(parents=True,exist_ok=True); path.write_text(text)
print('Imported attributed platform; specialize analysis, protocol and interface before use.')
