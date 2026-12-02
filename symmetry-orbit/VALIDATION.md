# Symmetry Orbit verification record

Author: jayis1

Status: build-tested, software-tested, electrically checked prototype design. Not fabricated or physically validated. This recovery was performed by the standalone owner; advisory reports were considered, but no full collective engineering review is claimed.

## Repository and recovery scope

The working repository is jayis1/hardware-design-lab, not daily-ideas or creative-projects. The remote advertised refs/heads/main as its default branch. `git pull --ff-only origin main` completed with the tracked tree already current at e587989d6dd523b4be7610b2b58e115e6e3b810f. The only pre-existing untracked directory was symmetry-orbit, containing interrupted output of this same device-design task. Its source, build scripts, application, tests and CAD were inspected and rebuilt rather than trusting old binaries. No task branch was created. Publication includes this device and its root README index entry only.

## Executed software checks

Command:

    make -C symmetry-orbit/firmware clean all test fixture

Result: PASS. ARM GCC 14.2.1 compiled and linked the actual Cortex-M4 target with `-Wall -Wextra -Werror`, freestanding startup, linker script and drivers. Fresh ELF and binary outputs were generated. GNU size reported text 2680 bytes, data 0 bytes and BSS 1044 bytes. Stack and local variables are additional runtime RAM use, not included in BSS. The linker reserves stack headroom. No physical target was flashed.

Four host C suites ran with AddressSanitizer and UndefinedBehaviorSanitizer:

- Analysis: every one of the 65536 retained word sets against all 24 label permutations, independent destination-to-source oracle, missing images, least-defect choice and empty-history sentinel.
- Acquisition/encoding: all 256 ordered input-word pairs, exact qualification boundary, raw glitch, missing samples, timestamp wrap, CRC check vector, bounded output buffer, terminal freeze and counter exhaustion.
- Clock/configuration: production clock-mask behavior, bounded failure paths and input configuration checks with substituted registers.
- Serial: production UART bounds, busy rejection, nonblocking draining, timestamp wrap, timeout and recovery using substituted register/time access.

The fixture target used the production C engine and encoder to emit synthetic SY1 evidence. This does not constitute a measurement from physical switches.

Command:

    xvfb-run -a /usr/bin/python3 -m unittest discover -s symmetry-orbit/tests -p 'test_app.py' -v

Result: PASS, 11 tests under Python 3.13.5. Tests include exhaustive independent Python symmetry results, exchange witnesses, 48 sparse and 960 dense real-encoder fixture records, legal sparse transitions, CRC-valid false summaries, framing resynchronization, partial tails, replay size/type bounds, serial attribute restoration, actual Tk screens and witness inspection, private CSV creation and overwrite refusal, PTY live reception, stale acquisition, reconnect, failed port open and hangup. Pseudoterminals simulate the serial transport; they do not prove ST-LINK USB operation on a purchased board.

## Executed CAD checks

Command:

    /usr/bin/python3 symmetry-orbit/tools/check_hardware.py

Result: PASS using KiCad 9.0.2. Schematic ERC found zero violations. PCB DRC found zero violations and zero unconnected items. A freshly exported schematic XML netlist matched the manifest and actual PCB pad nets for all 14 components, 30 pins and 10 nets. Component values and full footprint library identifiers also matched. These are real symbols, footprints and routed connections, not merely a prose netlist.

The schematic was exported with `kicad-cli sch export svg`, rasterized and visually inspected. All four resistor/contact rows, supply and signal headers, net labels and jayis1 title-block attribution were visible without obvious overlap. CAD export images and temporary reports are scratch inspection outputs, not committed design artifacts. All symbols on this carrier are passive; ERC cannot establish that the external Nucleo supply, USB wiring, bridge configuration or electrical input margins are correct in an assembled system.

## Interface and documentary review

ST UM1724 Rev 17 was downloaded from the manufacturer's published URL in README.md. Table 16 confirmed CN6.4 3V3, CN6.6 GND, and CN8.1 through CN8.4 as PA0, PA1, PA4 and PB0. Section 7.10 confirmed the default virtual COM bridge configuration SB13/SB14 ON and SB62/SB63 OFF. Those mappings agree with board.h, GPIO acquisition, and carrier connector nets. Verify the actual board revision and unmodified bridges during bring-up.

The target and companion use the same SY1 field order, source-to-destination permutation convention, logical contact polarity, stable qualification duration and empty-history sentinel. Nominal power estimates were calculated, not measured. The README distinguishes missing evidence from physical impossibility, set symmetry from geometric symmetry, and historical suggestions from motion instructions.

Firmware contains 563 nonblank C implementation lines after removing comments, excluding headers, tests and vendor code; headers bring the equivalent C/header count to 661. The device README exceeds the requested 2000-word minimum. Build products, Python caches and KiCad local preferences are ignored. Deliverable files carry jayis1 attribution using valid comments or format metadata; third-party footprint licensing is preserved rather than reassigned.

## Remaining physical acceptance gates

Before using results operationally, fabricate and inspect the carrier; confirm continuity, resistor values and connector orientation; measure supply, closed/open input levels and total current; program the intended target; verify USB VCP wiring; measure sampling jitter and worst-case analysis/telemetry load; exercise switch chatter and lead disconnection; and validate the mechanical witness mounting against independent observation. Contact wear, EMC, ESD, durability, enclosure quality and useful experimental repeatability remain untested. No safety, certification, manufacturing-readiness or worldwide-novelty claim follows from these checks.
