# Cover Radius — farthest-from-observation configuration fixture

Author and creator: jayis1

Copyright (c) 2026 jayis1. Original source code, documentation and locally authored symbols are MIT licensed; see LICENSE. Installed KiCad footprint geometry retains its upstream licensing. Revision A is an unbuilt engineering prototype. Compilation, synthetic-input tests and electrical CAD checks establish properties of the delivered files, not physical accuracy, manufacturing readiness, safety certification or worldwide novelty. No fabricated carrier or programmed target is claimed. See VALIDATION.md for executed checks and remaining physical gates.

## Purpose and overview

Cover Radius is a four-contact bench fixture for exploring the configurations of a detached mechanical demonstrator or mock control panel. It asks a question that a simple counter cannot answer: which possible settings are most unlike everything actually observed so far? It retains jointly stable whole words, computes the nearest-observation distance for every four-bit word, and displays the largest of those distances together with all tied farthest words. A second screen identifies the actual observations nearest a selected word and shows how the coverage would change if that word were later observed.

Imagine a teaching panel with four captive hinged tabs and an interchangeable interference plate. An experimenter repeatedly exercises settings near all-open because they are easy to reach. The visit counter grows, but large parts of the configuration space remain unlike any retained example. Cover Radius exposes that imbalance without mistaking activity for exploration. If only all-open has qualified, all-closed is four changed contacts from the evidence. After both extremes qualify, the most distant words are the balanced two-open, two-closed settings. The display makes that change visible, including ties rather than a single unexplained recommendation.

This is not a mechanism controller. A farthest word may be impossible, irrelevant or unsafe to reach. The device neither knows the mechanism's geometry nor measures the force needed to move it. Its contribution is a transparent question for the operator: have we investigated this different part of the setting space, and if not, why? The operator can annotate that answer separately without adding an unobserved word to the record. The hypothetical preview never changes retained acquisition evidence.

Target users include mechanical-computing educators, makers of tactile exhibits, designers of disconnected control-panel mock-ups and workshop engineers exploring low-energy interlocking parts. A software checklist is cheaper when physical observation is unnecessary. A camera provides context that four contacts cannot, and a logic analyzer is better for fast electrical transitions. The proposed value is automatic slow-contact capture combined with an inspectable diversity measure and local export. That practical value remains to be demonstrated in user trials rather than assumed from a passing unit test.

## Distinction, prior art and provenance

The configured repository was verified as jayis1/hardware-design-lab, synchronized on its remotely advertised main branch, and its directories and device README titles inventoried before selection. Relevant purpose and measurement sections were read. Code Margin computes minimum separation among retained words and radius-one decoding ambiguity. Cover Radius instead computes the maximum nearest distance over the entire ambient space. These are different objectives: a widely separated pair can have good separation but leave most of the space distant from either observation.

Pair Cover records pairwise projection cells and suggests settings that add coverage. Replay Basis minimizes an observed subset while retaining pairwise coverage. Interval Void finds unseen shortest-route intermediates between observed endpoints. This device does not minimize a replay set, infer endpoint intervals, or claim that pairwise coverage establishes a dense full-space sample. It directly maps every ambient word to its nearest observed witnesses. An observed singleton is enough for a defined covering radius, whereas it is insufficient for a distinct-codeword minimum separation. These contrasting boundary cases help prevent accidental conflation of the instruments.

Hamming distance, covering codes and farthest-point exploration are established ideas. A bounded literature search located the explicit covering-radius definition at https://cs.stackexchange.com/questions/111609/covering-radius-of-a-code-in-the-hamming-space and the covering versus packing discussion in https://doi.org/10.48550/arxiv.2502.01984. These sources limit the novelty claim rather than support a claim to have invented the mathematics. The proposed original contribution is this small physical observation workflow, evidence contract, witness explanation and nonmutating preview. Worldwide uniqueness, patentability, freedom to operate and absence of an equivalent commercial product have not been established.

The acquisition engine, MCU startup, bounded serial transport, desktop connection shell and passive board platform intentionally reuse jayis1's Interval Void at immutable commit 6dadab4f04a33f04298d8bc00371ce88f15da855. tools/import_platform.py records the exact imported files and refuses existing destinations. It is an import record, not a normal build command or a way to recreate later specialization edits. Cover Radius supplies its own analyzer, CV1 summary contract, distance-map interface, nearest-witness inspection, hypothetical addition preview and exhaustive tests. Shared circuitry is not presented as a newly invented resistor topology.

## Hardware specifications and system boundary

The processor is a separately purchased ST NUCLEO-F401RE, MB1136 family, containing an STM32F401RET6 Cortex-M4 with 512 KiB flash and 96 KiB SRAM. Firmware establishes the nominal 16 MHz internal HSI clock, observes a one-millisecond SysTick schedule and transmits USART2 telemetry at 115200 baud with eight data bits, no parity and one stop bit. ST-LINK supplies programming and the USB virtual COM connection. The processor, voltage regulator, reset circuit, oscillator support, decoupling, debugger and USB circuitry are on the purchased development board, not the custom carrier.

The custom PCB is an 80 by 70 mm two-layer board, nominally 1.6 mm FR-4. It has six through-hole headers and eight axial resistors. Four independent sense nodes each have a 10 kilohm pull-up to regulated 3.3 V and a 1 kilohm series resistor to an external switch. The switch's other terminal connects to common ground. Closed contacts read electrical low and logical one. Internal MCU pull resistors are disabled. The carrier is cable-connected by insulated leads; it is not a mechanically mating Arduino shield.

The electrical BOM is four 10 kilohm resistors at R1/R3/R5/R7, four 1 kilohm resistors at R2/R4/R6/R8, five two-position headers at J1/J3/J4/J5/J6 and one four-position header at J2. Use one-percent resistors with DIN0207 axial bodies and 7.62 mm lead spacing. Headers are 2.54 mm vertical through-hole types. The machine-readable kicad/connectivity.json contains exact references, values, library footprint identities and pin nets; it is also checked against both electrical CAD representations. Match substitutions to mechanical dimensions and ratings, not merely nominal resistance.

The complete instrument additionally requires the Nucleo, its USB cable, four low-level voltage-free contacts, a short labelled harness, strain relief and an insulating enclosure. Omron D2F-01L lever microswitches are possible position witnesses, subject to supplier low-current ratings and physical commissioning. Reed contacts need their own magnetic threshold and hysteresis evaluation. There is no battery, charger, radio, cloud account, actuator, FPGA, local display or nonvolatile experiment storage. The host computer is required for the visible interface.

## Architecture and block diagram

    Four detached position contacts A / B / C / D
                            |
         J3..J6: pin 1 signal, pin 2 common ground
                            |
           Four 1k series / 10k pull-up channels
                            |
           J2: PA0 / PA1 / PA4 / PB0 on Nucleo
                            |
           Joint 100 ms whole-word qualification
                            |
             Retained observed-set bitmask H
                            |
         Every ambient word -> nearest observations
                            |
       Radius / farthest set / distance sum / near set
                            |
               CV1 + CRC / USART2 PA2 AF7
                            |
                    ST-LINK USB VCP
                            |
       Linux desktop: distance map / witnesses / limits
                            |
                Strict replay and private CSV

Carrier J1 pin one connects to Nucleo CN6 pin four, regulated 3V3; J1 pin two connects to CN6 pin six, ground. Carrier J2 pins one through four connect to CN8 pins one through four: A0/PA0, A1/PA1, A2/PA4 and A3/PB0. J3 through J6 correspond to A through D. Their signal nets are POSITION_A, POSITION_B, POSITION_C and POSITION_D. No channel is a special gate, clock, authorization input or response. A and B share one GPIO read with C; D comes from the subsequent GPIOB read, so this is not simultaneous high-speed sampling.

The external-board reference is ST UM1724, STM32 Nucleo-64 boards MB1136: https://www.st.com/resource/en/user_manual/um1724-stm32-nucleo64-boards-mb1136-stmicroelectronics.pdf. Check the purchased board revision, header orientation and virtual COM solder bridges before wiring. The shared platform specifies SB13/SB14 ON and SB62/SB63 OFF. Register definitions follow STM32F401 RM0368, while startup conventions follow Cortex-M4 PM0214. These references and the reused platform do not replace continuity checks on the actual harness.

At nominal values, a closed channel draws 3.3 V divided by 11 kilohms, or 0.30 mA, and its sensed low voltage is approximately 0.30 V. Four closed channels draw 1.20 mA. These ideal calculations cover only the passive carrier; the development board and debugger dominate USB demand. Measure actual open/closed voltages and total current before use. Low excitation may fail to wet oxidized contacts. Series resistance is not certified ESD, surge, reverse-polarity or overvoltage protection. USB ground is shared with every contact and there is no galvanic isolation.

Connect only disconnected voltage-free contacts. Never attach mains, vehicle wiring, powered logic or switches still wired into another appliance. Power down before rewiring. Open wires resemble open switches and shorts resemble closures; software cannot distinguish them without an independent check. Keep wires short and use a dry indoor bench. The PCB has no mounting holes: provide insulating edge supports and external strain relief rather than drilling through reviewed copper. Enclosure dimensions must include the Nucleo, connector heights and wire bends, not only the carrier outline.

## Firmware structure and acquisition semantics

Firmware is freestanding C11 with main.c, startup.c, linker.ld, board.h, registers.h and separate clock, board and serial drivers. It uses no heap, vendor SDK or operating system. engine.c owns acquisition and retained observations; analysis.c computes covering summaries; wire.c formats telemetry and CRC. The target Makefile links a Cortex-M4 executable and emits a binary. SysTick advances the tick counter; acquisition, analysis and serial draining run in the foreground. Only the core exceptions and SysTick are enabled; this is not a general-purpose bootloader handoff implementation.

The first acquired sample establishes a raw endpoint without stability credit. A whole word qualifies after one hundred consecutive unchanged acquired one-millisecond intervals. That endpoint adds one visit and retains the word. Continued stability earns qualified duration but not more visits. Any raw change restarts the entire window, even if too brief to become another qualified word. Qualification does not retroactively label those preceding intervals as settled. Joint qualification avoids constructing a word from independently filtered channels that were never simultaneously stable.

A missing acquisition interval increments gap and missed-tick counters, restarts qualification and preserves historical observations. Unknown time is never counted as settled dwell. Counter updates are transactional: exhaustion latches a fault without publishing half an admission. Faults are zero normal, one configuration error, two watchdog setup failure, three invalid input and four counter exhaustion. The first terminal cause wins. Acquisition evidence then freezes while device time and transmission-error diagnostics can continue. Reset or power loss erases history; reset is not an authenticated experiment boundary.

Clock-start waits have iteration budgets before SysTick is available. Watchdog setup uses bounded elapsed-time waits once ticks run. Clock failure stops before interface initialization rather than transmitting with an unknown clock. Serial transmission is nonblocking, rejects an additional pending frame and abandons a timed-out frame instead of blocking acquisition indefinitely. Cover analysis is cached by the observed set and evaluates at most sixteen targets against sixteen observations. Target execution time, oscillator error and cross-port sampling skew remain unmeasured. If processing misses a tick, the next acquired endpoint reports the loss instead of inventing continuity.

## Exact covering contract

The numeric word is A + 2*B + 4*C + 8*D. Displayed columns use A B C D order, so word three is 1 1 0 0. History H is a sixteen-bit set: bit w means word w qualified. For nonempty H, nearest distance d(w,H) is the smallest population count of w XOR h over h in H. The covering radius is the maximum d(w,H) over all sixteen ambient words. The farthest mask contains every word attaining that maximum, not merely the numerically first one.

The distance_sum field is the sum of those sixteen nearest distances. It is an integer diagnostic, not measured travel, time, effort or probability. Dividing by sixteen would describe a uniform ambient-word average, not the actual distribution of physically reachable settings. The near mask contains every word at distance zero or one from an observation. Neither near membership nor a small radius establishes that a setting was tested, that the mechanism works there, or that its response resembles the response at a nearby setting. Observed membership remains a separate column.

Empty history returns radius five and three zero fields. Five is an undefined sentinel, not a five-bit distance. The interface explicitly says undefined and supplies no nearest witnesses. A singleton has radius four and its bitwise opposite is the unique farthest word. A complete history has radius zero, distance sum zero, and every word in both farthest and near masks: all distances tie at zero. Thus farthest does not always mean unseen. Only when the radius is positive are all farthest words necessarily unobserved.

Adding an observation cannot increase the radius or distance sum and cannot shrink the near set. It may leave the radius unchanged because another distant word still determines the maximum. Repeated visits do not change these summaries. The hypothetical addition screen computes the new radius and sum using H plus the selected word, without mutating H. This is a one-addition preview, not an optimal multi-step test plan. It does not claim that choosing an arbitrary farthest word always minimizes the next radius or that all such words are mechanically achievable.

The witness inspector lists every nearest retained word in ascending numeric order, then names the differing A/B/C/D channels for each witness. Tied witnesses remain visible. Exact observed membership produces distance zero and the word itself as the sole nearest witness. No route is inferred and no within-transition motion order is claimed. The separate inherited suggestion field identifies the nearest unobserved word to the current raw word, with numeric tie break; it deliberately has a different purpose from farthest-from-history exploration and is labelled accordingly.

## Protocol and companion application

Each record is ASCII CV1 followed by twenty comma-separated unsigned decimal fields, an asterisk, four uppercase hexadecimal CRC digits and LF. The CRC is CRC-16/CCITT-FALSE with polynomial 0x1021 and initial value 0xFFFF, calculated over the body before the asterisk. Decimal fields have no sign or leading zeros except zero itself. The decoder bounds frames to 1024 bytes and read chunks to 65536 bytes. CRC detects accidental corruption, not malicious fabrication; there is no authentication or encryption.

Field order is now, samples, gaps, missed, tx_errors, raw, hold, credited, seeded, fault, visits, settings, coverage, qualified_ms, unknown_ms, suggestion, radius, farthest, distance_sum, near. The first five diagnostics and cumulative counts are unsigned 32-bit quantities. settings and summary masks fit sixteen bits; radius is zero through four or the empty sentinel five. coverage retains the six pairwise projection tables as an acquisition cross-check. suggestion is zero through fifteen or sixteen when all words have been observed. The companion recomputes every summary instead of trusting a CRC-correct claim.

The Python standard-library companion uses Tkinter and POSIX serial facilities on Linux. Its Distance map screen displays sixteen words with separate observed, nearest-distance and farthest columns. Nearest witnesses / what-if provides the target selector, tied observations, differing channels and hypothetical addition. Acquisition / limits exposes all raw fields and interpretation warnings. Connect, Disconnect, Replay and Export CSV are implemented actions. No third-party Python application package is required; the operating system must provide Tk and, for headless GUI tests, Xvfb.

The app checks schema, field bounds, checksums, qualification accounting, monotonic evidence and exact attribution for adjacent acquired snapshots. Sparse snapshots receive necessary consistency bounds, not a proof of every hidden event. Live operation detects serial hangup, stale acquisition and device/host progress mismatch. Reconnect clears previous displayed evidence only after a new port opens successfully; failed opens preserve the current session. Without persistent boot identity some resets remain indistinguishable from forward traffic, so separate experiments require deliberate reset and reconnection.

Replay is strict: the opened object must be a regular file no larger than two MiB, must contain accepted snapshots and must end with complete framing. FIFOs, empty files, oversized inputs and truncated tails are rejected. Live parsing may discard and count initial fragments and resynchronize on a full CV1 marker. The app retains the latest two thousand accepted snapshots and separately counts lifetime accepted rows. CSV export creates a new file exclusively with private permissions; existing files are not overwritten. Author, provenance, connection state, warnings, parser diagnostics and progress age accompany the data even without a completed experiment.

## Reproducible build and inspection

From the repository root:

    make -C cover-radius/firmware clean all test fixture
    xvfb-run -a /usr/bin/python3 -m unittest discover -s cover-radius/tests -p test_app.py -v
    /usr/bin/python3 cover-radius/tools/check_hardware.py
    /usr/bin/python3 cover-radius/app/main.py --replay cover-radius/firmware/build/demo.cv1

GNU Arm tools build the actual Cortex-M4 target, not merely a host simulation. Host C tests use AddressSanitizer and UndefinedBehaviorSanitizer. An independent graph-wavefront oracle compares every possible retained history against the analyzer; every single-word extension is checked for monotonic coverage. The app tests compare C and Python summaries, test witness ties and exercise real encoder records through both strict replay and a real Tk event loop with pseudo-terminal transport. These are synthetic inputs, not recorded physical measurements.

The generated fixture holds words zero, one, three, two, fifteen and eight independently. Its first retained singleton demonstrates radius four; subsequent records show how additional observations reduce distance without implying physical reachability. The host fixture can emit every acquired endpoint with --dense. Target programming is available through make flash using OpenOCD and ST-LINK, but no flashing is part of the recorded verification. Do not execute it against an unidentified connected board.

KiCad sources include device.kicad_sch, device.kicad_pcb and device.kicad_pro, a local symbol library and a connectivity manifest. tools/generate_hardware.py regenerates the passive design with installed KiCad Python bindings and footprint libraries. tools/check_hardware.py runs native ERC and DRC, exports a fresh schematic XML netlist, and compares reference/pin/net mappings, values and full footprint identities with the PCB and manifest. Passive-only ERC does not validate the external regulator or an assembled harness. Build products, Python caches and local KiCad preferences are ignored.

## Physical commissioning and responsible use

Before attaching the carrier to a mechanism, inspect resistor values, solder joints, copper clearances, connector orientation and header numbering. With power removed, check ground continuity and shorts. On a current-limited bench arrangement, measure supply and each open/closed sense voltage. Test four independent switches first, then verify the exact A/B/C/D mapping on screen. Exercise raw chatter, cable removal, reconnect and deliberate reset while retaining an independent handwritten record. Measure sample timing and telemetry behavior with suitable equipment before relying on nominal millisecond figures.

Only then attach witnesses to a detached, low-energy demonstrator. Verify switch overtravel and ensure the fixture cannot pinch, launch or unexpectedly release stored energy. Record a photograph and the meaning of each contact separately from the CSV. Compare repeated explorations with video or a manual checklist; revise mounting if the switches alter reachable configurations. A low radius can coexist with poor contact placement or an unrepresentative investigation. No amount of exhaustive software testing establishes the mechanical interpretation. The deliverable is a reproducible engineering design and software implementation, not a fabricated product, calibrated instrument, protective interlock or certification.
