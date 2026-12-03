#!/usr/bin/env python3
# Author: jayis1. SPDX-License-Identifier: MIT
"""One-time provenance import; refuses overwrites. Not a normal build step."""
from pathlib import Path
import subprocess
ROOT = Path(__file__).resolve().parents[1]
REV = '90841adee56882d129eefc3c8d8fccb390b537c2'
FILES = ['firmware/'+s for s in ['board.h','registers.h','drivers/board.c','drivers/clock.c','drivers/serial.c','startup.c','linker.ld','main.c','Makefile','wire.h','wire.c','engine.h','engine.c']]
FILES += ['tests/test_engine.c','tests/test_clock.c','tests/test_serial.c','tests/test_cache.c','tests/fixture.c','tests/test_app.py','app/transport.py','app/model.py','app/main.py','tools/generate_hardware.py','tools/check_hardware.py','LICENSE','.gitignore']
for name in FILES:
    if (ROOT/name).exists(): raise SystemExit('Refusing overwrite: '+name)
for name in FILES:
    text = subprocess.check_output(['git','show',f'{REV}:bypass-map/{name}'],cwd=ROOT.parent,text=True)
    for old,new in [('bypass-map','median-gap'),('Bypass Map','Median Gap'),('BYPASS_','MEDIAN_'),('BM1','MD1'),('demo.bm1','demo.md1')]:
        text = text.replace(old,new)
    path=ROOT/name
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(text)
print('Imported platform; specialize analysis, protocol, UI and tests before release.')
