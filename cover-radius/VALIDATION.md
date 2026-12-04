# Cover Radius validation record

Author: jayis1

## Scope and provenance

Executed in degraded standalone-owner mode. Peer reports were advisory, not a completed independent collective review. The verified repository is jayis1/hardware-design-lab, whose remote HEAD advertises main. Initial worktree was clean and `git pull --ff-only` returned already up to date at 6dadab4f04a33f04298d8bc00371ce88f15da855. Device directories and 172 existing top-level device README titles were inventoried. Code Margin, Pair Cover and Interval Void measurement contracts were compared with the new covering-radius workflow. No daily-ideas files, workflows, credentials or other device designs were changed.

The shared attributed platform is intentionally reused from the immutable commit above; tools/import_platform.py records the import scope. The first new-analysis test invocation failed because analysis.c did not exist. The new implementation subsequently passed the full suite. Local self-review is not represented as an independent hardware review.

## Executed software checks

- `make -C cover-radius/firmware clean all test fixture`: passed.
- GNU Arm compiler: arm-none-eabi-gcc 14.2.1, 20241119. Actual Cortex-M4 freestanding target linked with warnings as errors, startup vectors and linker script. ELF section sizes: text 2596 bytes, data 0 bytes, BSS 1056 bytes. Stack and local variables are additional RAM use; no physical stack high-water measurement was performed.
- Five host C test executables passed with AddressSanitizer and UndefinedBehaviorSanitizer. These cover every one of 65536 retained histories against an independent graph-wavefront oracle, every one-word extension of each nonempty history, analysis-cache invalidation, 256 ordered input pairs, qualification boundaries, chatter, sample gaps, timestamp wrap, CRC, terminal faults, exhaustion, clock masks and bounded UART recovery.
- `xvfb-run -a /usr/bin/python3 -m unittest discover -s cover-radius/tests -p test_app.py -v`: eleven tests passed using Python 3.13.5. The C/Python analyzer comparison covers all retained histories. Independent bit-string mismatch counting verifies nearest-witness ties on representative histories. Empty and full-space boundaries are explicit.
- Real C encoder output was accepted as 48 sparse snapshots and 960 dense endpoints with matching final evidence; every ordered sparse prefix/end pair passed transition validation. Fixtures are synthetic, not physical measurements.
- Real Tk event-loop tests exercised the distance screen, nearest witnesses, nonmutating what-if preview, private CSV export, overwrite refusal, PTY live reception, stale disconnect, PTY hangup, failed connection preservation and permission denial. Serial attribute restoration was tested both on ordinary close and an injected setup failure.
- Parser tests rejected false summaries with valid CRC, an incompatible protocol marker, oversized files, FIFO input, empty recordings and truncated tails. Live truncated-frame resynchronization was tested separately.
- Python source compilation passed for app, test and tool files. Static editor import lookup cannot infer the test's explicit app-directory sys.path insertion; runtime imports and tests passed under the documented invocation.

## Executed electrical CAD checks

- `/usr/bin/python3 cover-radius/tools/generate_hardware.py`: generated 14 components and 10 nets using KiCad 9 bindings and installed footprint libraries.
- `/usr/bin/python3 cover-radius/tools/check_hardware.py`: passed with kicad-cli 9.0.2.
- Native schematic ERC: zero violations.
- Native PCB DRC: zero violations and zero unconnected items.
- Fresh XML schematic netlist, PCB pads and connectivity manifest agree on all 14 components, 30 pins and 10 nets, including values and full footprint-library identities.
- Schematic exported to SVG, rendered with rsvg-convert and visually inspected. Header labels, four repeated resistor channels, signal/ground labels and jayis1 title-block credit are visible without obvious label collisions. The custom resistor symbols are labelled rectangles with passive pins, not decorative graphics lacking electrical pin objects.
- CAD checks cover the passive carrier only. They do not validate the purchased Nucleo power system, actual solder bridges, harness construction or switch behavior.

## Content and attribution gates

README contains 3174 whitespace-delimited words. Production firmware contains 550 nonblank comment-stripped lines in .c files, plus 95 in headers; tests and build outputs are excluded. Shared platform lines are counted transparently, not claimed as newly invented logic. Every deliverable text file contains jayis1 attribution using format-valid comments, title-block properties, JSON metadata or library descriptions. Generated build products, caches and KiCad local preferences are ignored. The new folder is the only intended repository change.

## Outstanding physical gates

No fabrication, flashing, electrical measurement, mechanism assembly, switch wetting qualification, contact-force evaluation, USB power measurement, timing characterization, mechanical calibration, environmental testing or user trial was performed. Confirm the actual board revision and header map against ST documentation before wiring. Inspect the assembled board and harness, measure input voltages and current, verify contact mapping, and compare retained configurations with an independent record before relying on observations. A low covering radius is not proof of reachability, representative sampling, functional test success or safe operation. Worldwide novelty and freedom to operate remain unestablished.

## Reproduction

Run the README commands from the repository root. Generation requires the system KiCad Python bindings, so use /usr/bin/python3 rather than an unrelated virtual environment. The companion itself uses only the Python standard library plus OS Tk support. Hardware checks must continue to export a fresh netlist; merely loading an existing manifest does not establish schematic-to-board agreement.
