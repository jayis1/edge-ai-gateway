#!/usr/bin/env python3
# Author: jayis1. SPDX-License-Identifier: MIT
"""One-time pinned platform import; refuses overwrites, not a build step."""
from pathlib import Path
import subprocess
import re
ROOT = Path(__file__).resolve().parents[1]
REV = 'd857d7092263993071cd00e08cc5c2bbf8d9f609'
FILES = ['firmware/'+s for s in ['board.h','registers.h','drivers/board.c','drivers/clock.c','drivers/serial.c','startup.c','linker.ld','main.c','Makefile','wire.h','wire.c','engine.h','engine.c']]
FILES += ['tests/test_engine.c','tests/test_clock.c','tests/test_serial.c','tests/test_cache.c','tests/fixture.c','tests/test_app.py','app/transport.py','app/model.py','app/main.py','tools/generate_hardware.py','tools/check_hardware.py','LICENSE','.gitignore']
for name in FILES:
    if (ROOT/name).exists():
        raise SystemExit('Refusing overwrite: '+name)
for name in FILES:
    text = subprocess.check_output(['git','show',f'{REV}:center-budget/{name}'],cwd=ROOT.parent,text=True)
    for old,new in [('center-budget','probe-partition'),('Center Budget','Probe Partition'),('CENTER_','PROBE_'),('CZ1','QP1'),('demo.cz1','demo.qp1'),('partial.cz1','partial.qp1')]:
        text = text.replace(old,new)
    for old,new in [('budget','depth'),('centers','probes'),('diameter','fixed_width'),('observed_centers','fixed_masks')]:
        text = re.sub(r'\b'+old+r'\b',new,text)
    path = ROOT/name
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(text)
print('Imported attributed platform; analyze, model, UI and tests require specialization.')
