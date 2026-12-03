# Interval Void validation record

Author: jayis1

Status: software-built and electrically CAD-checked unbuilt engineering prototype. This run used standalone-owner implementation and self-review with supplied advisory reports, not a full collective engineering review. No physical target was flashed and no hardware measurement is claimed.

## Executed verification

- Repository: jayis1/hardware-design-lab. Remote HEAD identifies main as default. The initial worktree was clean; git pull --ff-only origin main returned Already up to date at 7ae648b7eb510b849362bdc4110ff2d10181f9d7. Device directories and purpose excerpts were inventoried. Step Islands, Median Gap and Xor Envelope contracts were inspected for overlap. No daily-ideas files were touched.
- Test-first check: the interval acceptance test failed compilation before implementation because engine.h did not exist. The implemented analyzer now passes that test against an independent Hamming-distance oracle for every one of the 65536 retained sets.
- make -C interval-void/firmware clean all test fixture passed. The Cortex-M4 target linked with -Wall -Wextra -Werror and generated a binary. Image size was 2612 bytes text, zero initialized data and 1056 bytes BSS; stack is additional. Reused C platform code is explicitly attributed rather than claimed as newly invented drivers.
- Five host C executables passed with AddressSanitizer and UndefinedBehaviorSanitizer: interval analysis, analysis caching, acquisition/wire encoding, production clock checks and production serial-driver behavior. Acquisition covers 256 ordered input pairs, exact qualification, glitches, missed samples, timestamp wrap, CRC, output capacity, terminal freeze and transactional exhaustion at the final permitted increment. Serial checks cover bounded busy rejection, draining, wrap and timeout recovery.
- Interval cases distinguish a connected shortest path from complete interval coverage, an antipodal pair from a singleton, and the one-step union from its recursive convex hull. Empty history is represented without asserting completed endpoint comparisons.
- xvfb-run -a /usr/bin/python3 -m unittest discover -s interval-void/tests -p test_app.py -v passed all 13 tests. C and Python summaries agree for every retained set. Every ordered endpoint pair is checked against enumeration of coordinate-change permutations; every target is checked for a valid shortest route or rejection. Parent lists for selected histories are compared against an independent coordinate-agreement condition.
- The real C encoder generated 48 sparse and 960 dense synthetic snapshots with matching final evidence. Every forward sparse pair from that fixture passes transition checks. GUI tests load the intermediate hole, display its real endpoint explanation and candidate route, and distinguish an outside word. The fixture is synthetic, not a physical experiment.
- Actual Linux pseudoterminals exercise connect, duplicate-open refusal, reconnect, hangup, stale acquisition and terminal-attribute restoration, including constructor failure. Tests also cover replay FIFO/size/tail rejection, CRC-valid false summaries, sparse rollback/freeze, impossible qualification across gaps, CSV private permissions, metadata and overwrite refusal. Failed opens preserve prior evidence.
- Python byte compilation passed for application and tool files. The app requires no third-party Python packages. Tests intentionally add the app directory to sys.path; editor-only static import warnings are not presented as a clean external type-checker run.
- Native KiCad ERC found zero violations. PCB DRC found zero violations and zero unconnected items. A freshly exported schematic XML netlist, actual PCB pads and connectivity manifest agree on all 14 components, 30 pins and 10 nets, including values and full footprint identities.
- The schematic was exported to PDF, rendered and visually inspected. Channel rows, resistor values, numbered headers, net labels and the jayis1 title block are readable without overlapping net labels.
- README contains 2790 whitespace-delimited words. Production .c files contain 615 lines, or 557 nonblank lines after removing block comments, excluding headers and tests. The firmware minimum is met without counting generated artifacts or test code.
- All deliverables were scanned for format-supported jayis1 attribution, conflicting creator names, symlinks and obvious hardcoded credential assignments. Build products, Python caches and KiCad local preferences are ignored. These bounded pattern checks are not a general security certification.

## What these results establish

The tests establish target compilation, finite mathematical behavior, synthetic acquisition consistency, local desktop integration and passive-board electrical connectivity. They do not establish that the switch readings faithfully represent a physical mechanism or that suggested candidate routes are safe, feasible or actually traversed. A word's absence from history is not proof of impossibility. Repeated observations do not increase the number of distinct endpoint pairs.

The carrier uses an external purchased Nucleo for regulation, processor circuitry, USB and debugging. Passive-only ERC cannot establish that the external source is correctly powered or wired. Only disconnected voltage-free contacts are permitted. There is no isolation, qualified overvoltage protection, safety output, authenticated protocol or persistent boot identifier.

Remaining physical gates include fabrication inspection, target programming, current and sense-voltage measurement, clock accuracy, actual acquisition latency, reset behavior, EMI/ESD behavior, harness continuity, contact wetting, switch mounting and overtravel, enclosure strain relief, and usability evaluation with representative low-energy mechanisms. Component availability, worldwide novelty, patentability and regulatory suitability remain unverified.

## Reproduction

    make -C interval-void/firmware clean all test fixture
    xvfb-run -a /usr/bin/python3 -m unittest discover -s interval-void/tests -p test_app.py -v
    /usr/bin/python3 interval-void/tools/check_hardware.py
    /usr/bin/python3 interval-void/app/main.py --replay interval-void/firmware/build/demo.iv1

Do not run the one-time platform import against this completed tree. Do not equate replay success with a physical demonstration. For live experiments, independently inspect the carrier and external Nucleo, reset for a new history and document the mechanical setup before interpreting contact evidence.
