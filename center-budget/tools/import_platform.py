#!/usr/bin/env python3
# Author: jayis1. SPDX-License-Identifier: MIT
"""One-time immutable import; refuses overwrites. Not a normal build step."""
from pathlib import Path
import subprocess
ROOT=Path(__file__).resolve().parents[1]
REV='8b0af5d1d2fbbac49ab8bbec51d4886fdae7cbea'
FILES=['firmware/'+s for s in ['board.h','registers.h','drivers/board.c','drivers/clock.c','drivers/serial.c','startup.c','linker.ld','main.c','Makefile','wire.h','wire.c','engine.h','engine.c']]
FILES+=['tests/test_engine.c','tests/test_clock.c','tests/test_serial.c','tests/test_cache.c','tests/fixture.c','tests/test_app.py','app/transport.py','app/model.py','app/main.py','tools/generate_hardware.py','tools/check_hardware.py','LICENSE','.gitignore']
for name in FILES:
    if (ROOT/name).exists(): raise SystemExit('Refusing overwrite: '+name)
for name in FILES:
    text=subprocess.check_output(['git','show',f'{REV}:cover-radius/{name}'],cwd=ROOT.parent,text=True)
    for old,new in [('cover-radius','center-budget'),('Cover Radius','Center Budget'),('COVER_','CENTER_'),('CV1','CZ1'),('demo.cv1','demo.cz1'),('radius','budget'),('farthest','centers'),('distance_sum','diameter'),('near','observed_centers')]:
        # Field identifiers only: do not damage prose words such as nearest.
        if old in ('radius','farthest','distance_sum','near'):
            import re
            text=re.sub(r'\b'+old+r'\b',new,text)
        else:
            text=text.replace(old,new)
    path=ROOT/name; path.parent.mkdir(parents=True,exist_ok=True); path.write_text(text)
print('Imported attributed platform; analyzer and interface require specialization.')
