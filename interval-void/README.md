# Interval Void — shortest-route intermediate coverage fixture

Author and creator: jayis1

Copyright (c) 2026 jayis1. Original source code, documentation and locally authored symbols are MIT licensed; see LICENSE. Installed KiCad footprint geometry retains its upstream licensing. Revision A is an unbuilt engineering prototype. Target compilation, synthetic acquisition, desktop operation and electrical CAD checks do not establish physical performance, manufacturing readiness, safety certification or worldwide novelty. See VALIDATION.md for executed checks and outstanding physical gates.

## Purpose and overview

Interval Void helps the designer of a small mechanical demonstrator distinguish having seen one route between two arrangements from having seen every intermediate arrangement that could occur on any shortest one-position-at-a-time route. Four voltage-free contacts witness positions A, B, C and D. The device retains jointly stable whole words, compares each unordered pair of retained words, and highlights unseen words that lie between the endpoints in Hamming distance. It supplies the actual observed endpoint pairs behind each highlighted word, rather than suggesting an unexplained checklist item.

Imagine a tabletop teaching panel with four captive hinged tabs. A removable interference piece may constrain which tabs can close together. The operator records all-open, A-only closed, and A+B closed. A simple connectivity display can already show a path between the endpoints. Interval Void nevertheless identifies B-only closed as an unobserved alternative intermediate. If that arrangement is freely reachable, the experimenter can record it. If it is not, the explanation suggests a useful question about the mechanism, but never authorizes forcing it. The device does not distinguish an unexplored state from an impossible or incorrectly sensed state.

This is useful for low-energy puzzle prototypes, mechanical-computing lessons, tactile exhibit design and classroom discussion of ordering constraints. Its purpose is to make exploration evidence inspectable while preserving the distinction between an observation and a mathematical candidate. A camera remains better for hidden motion, force and operator context. A logic analyzer is better for fast electrical transitions. A worksheet is cheaper for a very small demonstration. The proposed device is worthwhile only where automatic slow-contact recording and endpoint explanations make repeated investigations easier; that practical advantage still needs user trials.

## Distinction from existing devices

The configured hardware repository was synchronized on main before implementation. Existing device directories and README purpose excerpts were inventoried. Step Islands constructs the induced one-bit adjacency graph of observed configurations and reports connected groups and bridge candidates. Interval Void instead inspects the full hypercube interval of each observed pair, even when a shortest path through already observed words exists. The example with words zero, one and three distinguishes those questions directly: connectivity is present while word two remains an interval hole.

Median Gap computes coordinate-wise majority of distinct historical triples. Xor Envelope computes shared parity equations and their affine solution set. Mixing Gap splices fixed group projections. This device uses pairs as endpoints and all subsets of the differing coordinates, with per-pair missing counts and explicit candidate routes through selected holes. These related finite-relation instruments share mathematical territory; the new contribution is a bounded physical observation workflow, not a claim to have invented Hamming distance, graph intervals, convexity or shortest paths. Worldwide originality, patentability, freedom to operate and absence of similar commercial products have not been established.

Acquisition, startup, serial transport, desktop connection management and the passive board intentionally reuse jayis1's existing platform at commit 7ae648b7eb510b849362bdc4110ff2d10181f9d7, from xor-envelope. The exact immutable import list is recorded in tools/import_platform.py. That script refuses existing destinations and is not a build step. The interval analyzer, IV1 summary fields, endpoint explanation workflow and interval-specific tests are new specializations. Reused infrastructure is not presented as a newly invented MCU or sensor circuit.

## Hardware specification and system boundary

The processor is a separately purchased ST NUCLEO-F401RE board, MB1136 family, with an STM32F401RET6 Cortex-M4, 512 KiB flash and 96 KiB SRAM. Firmware establishes the nominal 16 MHz internal HSI clock, samples through a one-millisecond SysTick schedule, and sends USART2 telemetry at 115200 baud with eight data bits, no parity and one stop bit. ST-LINK supplies programming and the USB virtual COM connection. The processor, regulator, decoupling, reset network, debugger and USB circuitry are on the purchased Nucleo, not on the custom PCB.

The custom carrier is an 80 by 70 mm two-layer board, nominally 1.6 mm FR-4. It has six through-hole headers and eight axial resistors. Four independent sense nodes each have a 10 kilohm pull-up to regulated 3.3 V and a 1 kilohm series resistor leading to an external switch. The switch's other terminal connects to common ground. Closed contacts read electrical low and logical one. Internal MCU pull resistors are disabled. The carrier is connected by insulated leads; it is not a mechanically mating Arduino shield.

The assembly bill of materials is four 10 kilohm one-percent resistors at R1/R3/R5/R7, four 1 kilohm one-percent resistors at R2/R4/R6/R8, five two-position headers at J1/J3/J4/J5/J6, and one four-position header at J2. Resistors use DIN0207 axial bodies with 7.62 mm lead spacing. Headers are 2.54 mm vertical through-hole types. The exact footprint identifiers, values, references and pin nets are recorded in kicad/connectivity.json. Procurement must match these dimensions; a supplier substitution is not automatically qualified by matching resistance alone.

The complete instrument also requires the Nucleo, a compatible USB cable, four low-level dry contacts, insulated harness wires, strain relief and an insulating enclosure. Omron D2F-01L lever microswitches are possible position witnesses, not a qualified procurement recommendation. Check minimum load, repeatability, operating force and overtravel against the mechanism. Contact forces can change the behavior being investigated. There is no battery, charger, radio, cloud account, actuator, FPGA, local display or nonvolatile experiment storage.

## Architecture, connector map and power

    Four disconnected position contacts A / B / C / D
                            |
    J3..J6: signal pin 1, common-ground pin 2
                            |
    Four 1k series / 10k pull-up sensing channels
                            |
    J2: PA0 / PA1 / PA4 / PB0 on external Nucleo
                            |
    Whole-word qualification -> retained observed set
                            |
    Observed endpoint pairs -> interval union and missing words
                            |
    IV1 telemetry / USART2 TX PA2 AF7 / ST-LINK USB
                            |
    Linux desktop: coverage / endpoint explanations / diagnostics
                            |
    Local replay and private CSV evidence export

Carrier J1 pin one connects to Nucleo CN6 pin four, regulated 3V3. J1 pin two connects to CN6 pin six, ground. Carrier J2 pins one through four connect to CN8 pins one through four: A0/PA0, A1/PA1, A2/PA4 and A3/PB0. J3 through J6 correspond to A through D in order. Their pin-one nets are POSITION_A, POSITION_B, POSITION_C and POSITION_D. No channel is a special gate, clock or response signal. The UART receiver is not enabled; the companion cannot command the device.

The external-board reference is ST UM1724, STM32 Nucleo-64 boards MB1136: https://www.st.com/resource/en/user_manual/um1724-stm32-nucleo64-boards-mb1136-stmicroelectronics.pdf. Check the actual purchased revision, connector orientation and virtual COM solder bridges before wiring. The shared platform specifies SB13/SB14 ON and SB62/SB63 OFF. Register definitions follow STM32F401 RM0368; startup conventions follow Cortex-M4 PM0214. These references and the reused platform do not replace a continuity check of the actual harness.

At nominal values, a closed channel draws 3.3 V divided by 11 kilohms, or 0.30 mA, and the sensed low voltage is approximately 0.30 V. Four closed channels draw 1.20 mA. These ideal calculations cover only the passive carrier; the Nucleo and debugger dominate USB demand. Measure actual open/closed voltages and total current during bring-up. Series resistance is not certified ESD, surge, reverse-polarity or overvoltage protection. USB ground is shared with every contact and there is no galvanic isolation.

Connect only disconnected voltage-free contacts. Never attach mains, vehicle wiring, powered outputs or switches still wired into another appliance. Power down before rewiring. Open wires resemble open switches and shorts resemble closures; software cannot distinguish them without an independent physical check. Keep wires short and use a dry indoor bench. The PCB has no mounting holes: use insulating edge supports and external strain relief. Enclosure dimensions must include the Nucleo, connector heights and wire bends, not just the carrier outline.

## Firmware organization and qualification

Firmware is freestanding C11 with main.c, startup.c, linker.ld, board.h, registers.h and separate clock, board and serial drivers. It uses no heap, vendor SDK or operating system. engine.c owns acquisition and retained observations; analysis.c computes interval summaries; wire.c formats telemetry and CRC. The target Makefile links a Cortex-M4 image with GNU Arm tools and emits an executable image and binary. The interrupt advances the tick; acquisition, analysis and serial draining happen in the foreground.

The first acquired sample establishes a raw endpoint without stability credit. A whole word qualifies after one hundred consecutive unchanged acquired one-millisecond intervals. That endpoint adds a visit and retains the word. Continued stability earns qualified duration but not more visits. Any raw change restarts the entire window, even if too brief to become another qualified word. Qualification does not retroactively label those preceding intervals as settled. Joint qualification avoids constructing a whole setting from independently filtered channels that were never simultaneously stable.

A missing acquisition interval increments gap and missed-tick counters, restarts qualification and preserves historical observations. Unknown time is never counted as settled dwell. Counter updates are transactional: exhaustion latches a fault without publishing half an admission. Faults are zero normal, one configuration error, two watchdog setup failure, three invalid input and four counter exhaustion. The first terminal cause wins. Acquisition evidence then freezes, while device time and transmission-error diagnostics can continue. Reset or power loss erases history; reset is not an authenticated experiment boundary.

Clock-start waits are bounded before SysTick is available. Watchdog setup uses bounded waits. Serial transmission is nonblocking, rejects an additional pending frame, and abandons a timed-out frame instead of blocking acquisition indefinitely. Interval analysis is cached by the observed set. It examines at most the distinct endpoint pairs and sixteen words per interval, without recursion. Target execution time, oscillator error and cross-port sampling skew remain unmeasured. If processing misses a tick, the next acquired endpoint reports the loss instead of inventing continuity.

## Exact interval contract

The raw word is A + 2*B + 4*C + 8*D. Displayed columns use A B C D order, so word three is 1 1 0 0. History H is a sixteen-bit set: bit w means word w qualified. For two observed endpoints a and b, their interval contains every word w satisfying d(a,w) + d(w,b) = d(a,b), where d is the number of differing bits. Equivalently, w agrees with the endpoints wherever they agree and may take either value wherever they differ.

The envelope field is the union of those intervals plus H. The holes field is that union minus H. The pair_gaps field counts distinct unordered observed pairs whose interval contains at least one missing word. The max_missing field is the largest missing-word count for any one pair. Repeated visits do not multiply these counts. Pair gaps and unique holes have different units and must not be added. Inferred words never enter H and never become parents for further interval expansion. This is a one-step interval union, not an iterated convex hull.

Empty history returns four zero summary fields and the interface says there is no evidence. A singleton has its own bit in the envelope and no pair comparisons. Adjacent endpoints have no intermediate holes. Endpoints zero and fifteen admit every four-bit word; if only those two have been seen, the other words are all holes. With zero, one and three retained, word two is a hole despite an already observed candidate shortest path zero-one-three. Adding word two closes that hole; adding a farther endpoint can open additional holes. Zero holes is not a claim that the mechanism is fully explored.

The inspector lists every observed endpoint pair containing the selected target in its interval, in ascending numeric pair order. It also constructs one deterministic shortest candidate route through the target for the first pair: change differing coordinates in A/B/C/D order on the way to the target, then in that order on the way to the other endpoint. This route is abstract, may contain unobserved words, and is never a measured motion sequence. A target outside the union is labeled outside, not forbidden or unreachable.

## Protocol and companion application

Each record is ASCII IV1 followed by twenty comma-separated unsigned decimal fields, an asterisk, four uppercase hexadecimal CRC digits and LF. The CRC is CRC-16/CCITT-FALSE with polynomial 0x1021 and initial value 0xFFFF, calculated over the body before the asterisk. There is no authentication or encryption; checksums detect accidental corruption, not malicious fabrication. The receive-only, local serial interface has no remote control or update command and makes no secure-boot claim.

Field order is now, samples, gaps, missed, tx_errors, raw, hold, credited, seeded, fault, visits, settings, coverage, qualified_ms, unknown_ms, suggestion, envelope, pair_gaps, max_missing, holes. coverage retains the platform's six pairwise projection cells as an acquisition cross-check. suggestion is the nearest unobserved whole word to the raw word by Hamming distance, with numeric tie break; sixteen means none remain. It is not necessarily an interval hole, a safe target or a recommended physical motion. All summary fields are recomputed by the companion rather than trusted solely because a CRC matches.

The Python standard-library companion uses Tkinter and POSIX serial facilities on Linux. Its Interval union screen shows sixteen words with separate observed, union-membership and missing-intermediate columns. Endpoint explanations provides a word selector, parent pairs and a candidate route. Acquisition / limits exposes all raw fields and interpretation warnings. Connect, Disconnect, Replay and Export CSV are implemented actions. No third-party Python application package or account is required; the operating system must provide Tk and, for headless GUI tests, Xvfb.

The app checks schema, field bounds, checksums, qualification accounting, monotonic evidence and exact attribution for adjacent acquired snapshots. Sparse snapshots receive necessary consistency bounds, not a proof of every hidden intermediate event. Live operation detects serial hangup, stale acquisition and device/host progress mismatch. Reconnect clears prior displayed evidence only after a new port opens successfully; failed opens preserve the current session. Without a persistent boot identity some resets remain indistinguishable from forward traffic, so separate experiments require deliberate reset and reconnection.

Replay is strict: the opened object must be a regular file no larger than two MiB, must contain accepted snapshots, and must end with complete framing. FIFOs, empty files, oversized inputs and truncated tails are rejected. Live parsing can discard and count initial fragments and resynchronize on a full IV1 marker. The app retains the latest two thousand accepted snapshots and records the lifetime accepted count separately. CSV export creates a new file exclusively with private permissions; existing files are not overwritten. Author, provenance, connection, warnings, parser diagnostics and progress age accompany the data even when no trials exist.

## Build, operate and inspect

From the repository root, build and run the checks with:

    make -C interval-void/firmware clean all test fixture
    xvfb-run -a /usr/bin/python3 -m unittest discover -s interval-void/tests -p test_app.py -v
    /usr/bin/python3 interval-void/tools/check_hardware.py
    /usr/bin/python3 interval-void/app/main.py --replay interval-void/firmware/build/demo.iv1

The generated recording is synthetic, not a measurement. It records zero, one, three, two, fifteen and eight as separately held inputs, making a hole appear, close and then expand into a larger investigation. The host fixture can also emit every acquired endpoint using --dense. Target programming is available through make flash with OpenOCD and ST-LINK, but no physical target programming is part of the recorded verification. Do not execute flashing against an unidentified connected board.

KiCad sources include device.kicad_sch, device.kicad_pcb and device.kicad_pro, a local symbol library and a connectivity manifest. tools/generate_hardware.py regenerates the passive design with installed KiCad Python bindings and footprint libraries. tools/check_hardware.py runs native ERC and DRC, exports a fresh schematic XML netlist and compares reference/pin/net mappings, values and full footprint identities with the PCB and manifest. Passive-only ERC does not validate the external regulator or a real harness. Generated binaries, Python caches and local KiCad preference files are ignored.

## Physical acceptance and responsible interpretation

Before attaching the carrier to a mechanism, inspect assembly polarity, resistor values, solder joints, copper clearances and header numbering. With power removed, check ground continuity and shorts. On a current-limited bench arrangement, measure supply and each open/closed sense voltage. Test four independent switches first, then verify the exact A/B/C/D mapping on screen. Exercise raw chatter, reconnect, cable removal and deliberate reset while retaining an independent handwritten record. Measure sample timing and telemetry behavior with appropriate equipment before relying on nominal millisecond figures.

Only then attach witnesses to a detached, low-energy demonstrator. Verify switch overtravel and ensure the fixture cannot pinch, launch or unexpectedly release stored energy. Record a photograph and the meaning of each contact separately from the CSV. Compare repeated explorations with video or a manual checklist; revise the mounting if switches alter reachable arrangements. No amount of exhaustive software testing establishes the mechanical interpretation. The final deliverable is a reproducible engineering design and software implementation, not a fabricated product, calibrated instrument, protective interlock or certification.
