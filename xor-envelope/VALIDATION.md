# Xor Envelope verification record

Author: jayis1

Status: software-built and electrically CAD-checked unbuilt prototype. This is a standalone-owner implementation and self-review with supplied advisory reports, not a full collective engineering review. No physical target was programmed and no hardware measurements are claimed.

## Executed checks

- Repository: jayis1/hardware-design-lab, configured default branch main. Clean initial worktree; git pull --ff-only returned Already up to date at 464b9e6952c5868b97ade0acbac99bfa909cdfae. Device directories and README titles were inventoried. No daily-ideas files were touched.
- Test-first check: compiling the new analysis acceptance test before implementation failed because engine.h did not yet exist. The finished implementation passes that test.
- make -C xor-envelope/firmware clean all test fixture: passed. GNU Arm Embedded GCC 14.2.1, freestanding Cortex-M4 target, -Wall -Wextra -Werror. Linked image reports 2660 bytes text, zero initialized data and 1056 bytes BSS; stack is additional. Binary generation passed.
- Five host C test executables passed with AddressSanitizer and UndefinedBehaviorSanitizer. Analysis compares all 65536 retained sets with an independent translated XOR-span oracle, and checks every one-word extension for envelope growth and check/rank reduction. Acquisition covers 256 ordered input pairs, exact qualification, glitches, gaps, wrap, CRC, capacity rejection and transactional exhaustion. Separate tests exercise cached analysis, production clock checks and production serial-driver timeout/recovery.
- xvfb-run -a /usr/bin/python3 -m unittest discover -s xor-envelope/tests -p test_app.py -v: 13 tests passed with Python 3.13.5. C/Python summaries agree for every retained set. Odd witnesses are checked for valid parents, parity, target value, five-parent necessity and shortest/numeric-tuple tie behavior against literal subset enumeration for selected histories.
- Real C encoder fixtures produced 48 sparse and 960 dense synthetic snapshots with identical final evidence. Tests cover every forward sparse snapshot pair in that fixture. The new fixture creates hole seven, fills it, then removes parity constraints with additional observations. Real Tk screens display its hole and exclusion explanations.
- Desktop tests use actual Linux pseudoterminals for connection, duplicate-open refusal, reconnect, hangup and termios restoration, including constructor failure. They cover stale acquisition, retained evidence after failed opens, truncated framing, CRC-valid false summaries, sparse rollback/freeze, impossible qualification across gaps, replay bounds, FIFO rejection, CSV permissions, metadata and overwrite refusal.
- /usr/bin/python3 -m py_compile xor-envelope/app/*.py xor-envelope/tools/*.py: passed. No third-party Python application packages are required. Editor static-import warnings for tests' runtime sys.path setup are not target build failures; this record does not claim a clean external type-checker run.
- /usr/bin/python3 xor-envelope/tools/check_hardware.py: passed with KiCad 9.0.2. Native ERC found zero violations; native DRC found zero violations and zero unconnected items. Fresh schematic XML netlist, PCB and manifest match all 14 components, 30 pins and 10 nets, including values and full footprint identities.
- Schematic exported to SVG and PDF; PDF rendering was visually inspected. Labels, numbered connector pins, resistor values, channel rows and jayis1 title-block attribution are visible without overlapping net labels. Rendering through PDF was used after the optional cairosvg package was found absent; no dependency was installed.
- ST UM1724 Rev 17 was downloaded directly from ST. Table 16 confirms CN6.4=3V3, CN6.6=GND and CN8.1..4=PA0/PA1/PA4/PB0. The virtual-COM section confirms SB13/SB14 ON and SB62/SB63 OFF. The assembled harness remains unverified.
- README contains 3021 whitespace-delimited words. Production .c files contain 637 total lines and 577 nonblank lines after block-comment removal, excluding tests. Including headers gives 672 nonblank noncomment source lines. Shared platform code is explicitly attributed as reuse, not claimed as a new driver implementation.
- Authorship scan found jayis1 in every deliverable file using format-supported comments or metadata. No conflicting author credit or symlink was found. Generated firmware binaries, Python caches and KiCad local preferences are ignored.

## Interpretation and outstanding physical gates

These results verify source consistency, compilation, specified finite mathematics, synthetic acquisition behavior, desktop integration and passive-board electrical connectivity. They do not verify manufacturing tolerances, contact wetting, EMI/ESD behavior, USB power demand, oscillator accuracy, physical sample timing, reset behavior on a programmed MCU, switch alignment or usefulness to an actual workshop.

The external Nucleo regulator, decoupling and USB circuitry are purchased assemblies, not components represented by this passive schematic. Passive-only ERC cannot establish that the external source is correctly powered or wired. Only disconnected voltage-free contacts are allowed. There is no isolation, qualified overvoltage protection, safety output or authenticated evidence path.

Shared parity equations describe the retained electrical words only. Missing observations can exaggerate apparent constraints; additional observations can remove them. Model-admitted words are not proof of reachability or correctness. Empty history uses an explicit undefined-rank sentinel. No physical actuation, fixture safety, patentability, worldwide originality or regulatory suitability is asserted.

## Reproduction

    make -C xor-envelope/firmware clean all test fixture
    xvfb-run -a /usr/bin/python3 -m unittest discover -s xor-envelope/tests -p test_app.py -v
    /usr/bin/python3 xor-envelope/tools/check_hardware.py
    /usr/bin/python3 xor-envelope/app/main.py --replay xor-envelope/firmware/build/demo.xe1

The fixture is synthetic. For a live experiment, connect an independently checked carrier and external Nucleo, explicitly reset the target for a new history, and document the physical setup before relying on observations. Native compilation and CAD success are not permission to connect unknown circuits.
