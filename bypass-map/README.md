# Bypass Map — configuration bottleneck and bypass workbench

Author and creator: jayis1

Copyright (c) 2026 jayis1. Original source code, documentation and locally authored electrical symbols are MIT licensed; see LICENSE. Installed KiCad footprint geometry retains its upstream licensing. Revision A is an unbuilt engineering prototype. The package supplies target-linked firmware, a working desktop companion and a routed passive carrier; it is not a fabrication release, safety instrument or physically validated product. Exact software and electrical CAD results are recorded in VALIDATION.md.

## Purpose and practical value

Bypass Map asks a counterfactual question about a hand-operated mechanism: if one previously observed resting configuration became unavailable, which other observed configurations would lose their candidate connection? Four independently mounted voltage-free contacts witness positions A, B, C and D. The device retains stable whole configurations, constructs an abstract one-contact-change graph, and tests deletion of every retained configuration. It exposes cut vertices, counts newly separated survivor pairs, names those pairs and offers candidate routes avoiding a selected word.

Consider a small puzzle-box prototype with two movable tabs and two lid-position witnesses. The builder has recorded words zero, one and three. The retained graph contains the chain zero–one–three. Avoiding word one leaves zero and three disconnected. A designer considering a modification that makes the one-only position inconvenient can immediately see the associated experimental question. If word two is subsequently recorded, zero–two–three provides an alternative in the abstract graph. Neither route is automatically a physically demonstrated movement: hidden latch state, motion direction, force and geometry may defeat it.

The intended benefit is more precise exploration and comparison of alternatives. The device distinguishes a route with a single essential intermediate configuration from one with a recorded candidate bypass. It does not merely announce whether a path exists. A puzzle maker can look for alternative intermediate positions, an educator can demonstrate vertex vulnerability, and a museum workshop can compare the abstract consequences of excluding different resting arrangements. Counts give a reproducible way to prioritize questions, not a severity assessment of real mechanical failures.

The exclusion is entirely analytical. It does not delete recorded evidence, command an actuator, disable a sensor or assert that a position has actually disappeared. The device has no outputs capable of moving a mechanism. A user must not force a fixture into a suggested state or remove an operating safety constraint to collect more words. It is intended for detached, captive, low-energy tabletop mechanisms and insulated switches, not machinery, medical equipment, access-control systems or hazardous stored energy.

## Originality, prior art and repository differentiation

The repository was pulled on its configured main branch before implementation. Device directories and README purpose excerpts were inventoried, and the closest existing contracts were read. Step Islands constructs the same useful one-bit graph but studies disconnected islands, missing bridge candidates and ordinary shortest paths. Bypass Map studies failure of existing connectivity under deletion of an already retained vertex, excludes lost endpoints from its pair metric, explains newly separated surviving endpoints, and compares routes before and after a selected exclusion. It is not a renamed Step Islands bridge search.

Symmetry Orbit investigates label permutations. Projection Depth compares higher-order pattern projections. Mixing Gap tests Cartesian recombination of groups of positions. Closure Basis finds empirical positive implications. None of those is a vertex-removal sensitivity workflow. The circuit, acquisition qualifier and serial transport are intentionally shared infrastructure. The new contribution proposed here is the integrated bottleneck notebook and its experimental interpretation, rather than a new processor, switch circuit or graph theorem.

Graph bottlenecks and robotic configuration spaces are established prior art. A bounded external search located “A characterization of the reconfiguration space of self-reconfiguring robotic systems,” https://doi.org/10.1017/s0263574710000718, discussing connectivity and bottlenecks in reconfiguration spaces, and “The Geometry and Topology of Reconfiguration,” https://www2.math.upenn.edu/~ghrist/preprints/statecpx.pdf. These are related theoretical foundations, not proof that this exact contact workbench is commercially absent. Worldwide novelty, patentability, freedom to operate and exclusive originality are unverified. A logic analyzer with analysis software could reproduce the computation, while paper notes may suffice for a small predetermined exercise.

## Hardware specifications and system boundary

The controller assembly is a separately purchased ST NUCLEO-F401RE, MB1136 family. Its STM32F401RET6 contains an ARM Cortex-M4, 512 KiB flash and 96 KiB SRAM. Firmware establishes the nominal internal 16 MHz HSI clock, samples newly observed millisecond ticks in the foreground and transmits through USART2 at 115200 baud, eight data bits, no parity and one stop bit. The development board's ST-LINK USB virtual COM bridge connects to a Linux computer. The receiver is disabled in this firmware; there are no host-to-device commands.

The custom PCB is a cable-connected passive interface, not a standalone microcontroller motherboard or mechanically mating shield. It has an 80 by 70 mm outline, two copper layers and nominal 1.6 mm FR-4 thickness. Six through-hole headers and eight axial resistors form four independent sensing channels. The purchased Nucleo supplies its own regulator, processor decoupling, reset circuitry, programming/debug interface and USB bridge. Those functions are intentionally outside the carrier schematic and are mandatory parts of the full device.

Each channel uses a 10 kilohm pull-up from its sense node to regulated 3.3 V and a 1 kilohm series resistor between the sense node and an external switch. The switch closes to shared ground. Suggested contact technology is a low-level lever microswitch, such as a suitably mounted Omron D2F-01L, or a low-current reed contact with a captive magnet. The final sensor selection must account for wetting current, mechanical force, hysteresis, repeatability and overtravel. No component procurement lot, enclosure or physical contact placement has been qualified.

## Architecture and block diagram

    Detached low-energy mechanism
        | four binary position witnesses A / B / C / D
        v
    J3 / J4 / J5 / J6 voltage-free contact connectors
        | four 1k series resistors and 10k pull-ups
        v
    J2 sense harness --> external NUCLEO-F401RE digital inputs
        | unchanged whole-word 100 ms qualification
        v
    Volatile retained set H of up to sixteen configurations
        | one-bit graph, one-vertex deletion sensitivity
        v
    Cut mask / component count / maximum separated-pair count
        | BM1 checksummed telemetry over USART2 TX
        v
    ST-LINK USB virtual COM --> Linux Tk application
        | bottleneck table, deletion witnesses, candidate bypasses
        v
    Strict replay and private CSV evidence export

The word value is A + 2*B + 4*C + 8*D. Electrical low means closed, converted by the GPIO driver to logical one. App contact columns are in named A B C D order, not conventional most-significant-bit-first binary order. Word three therefore means A and B closed, C and D open. A retained-set bit at index w means word w qualified at least once; it is not the current electrical level.

J1 pin one connects to Nucleo CN6 pin four, regulated 3V3; J1 pin two connects to CN6 pin six, ground. J2 pins one through four connect respectively to CN8 pins one through four: A0/PA0, A1/PA1, A2/PA4 and A3/PB0. The analog-labelled pins are used as digital GPIO. J3 through J6 correspond to POSITION_A through POSITION_D, with signal on pin one and ground on pin two. USART2 transmit uses PA2 alternate function AF7.

The connector reference is ST UM1724, Table 16 for NUCLEO-F401RE. Inspect the actual MB1136 revision and virtual-COM solder bridges before connecting; the standard path uses SB13/SB14 ON and SB62/SB63 OFF. Register definitions refer to STM32F401 RM0368, with Cortex-M4 startup conventions documented in PM0214. Manufacturer reference: https://www.st.com/resource/en/user_manual/um1724-stm32-nucleo64-boards-mb1136-stmicroelectronics.pdf. Downloading a manual and checking software do not establish that a purchased assembly is wired correctly.

## BOM, power budget and physical assembly

R1, R3, R5 and R7 are 10 kilohm pull-ups. R2, R4, R6 and R8 are 1 kilohm series resistors. Use one-percent axial resistors compatible with DIN0207 footprints and 7.62 mm lead spacing. J1 and J3 through J6 are two-position 2.54 mm vertical headers; J2 is a four-position header. kicad/connectivity.json provides the reference, value, footprint and pin-net manifest. The complete system also needs the Nucleo, compatible USB cable, four switches, insulated leads, strain relief and an insulating enclosure. Supplier stock, prices and delivered cost are not verified.

Nominal closed-channel current is 0.30 mA, derived from 3.3 V across 11 kilohms. Four closed channels consume 1.20 mA and 3.96 mW from that rail; the closed sense node is approximately 0.30 V. These ideal calculations exclude tolerances, contact resistance and supply error. Total USB consumption is dominated by the Nucleo and must be measured on the assembled device. There is no battery, charger, radio, sleep implementation or battery-life claim. Supply quality depends on the external regulator and short harness; no carrier decoupling network is claimed.

Use independently adjustable insulated brackets and preserve a photograph of the meaning of each contact. Keep switch force small enough not to alter the mechanism appreciably. Avoid pinch points, sharp edges and uncaptive magnets. The carrier has no mounting holes: use insulating edge supports rather than drilling through reviewed copper. Label both ends of the harness and keep reset, USB and debugging access reachable without touching exposed joints. Mechanical bracket and enclosure geometry depend on the selected demonstrator and remain an explicit assembly task.

The shared USB ground is not galvanic isolation. The series resistors are not qualified external-voltage, ESD, reverse-polarity or surge protection. Never connect mains, powered outputs, vehicle wiring, industrial contacts with unknown voltage or active interlocks. Wire only with power removed. Open cables resemble open switches and shorted cables resemble closed switches, so channel continuity must be verified manually. Intended use is a dry indoor bench; no environmental rating, ingress rating, EMC compliance or calibrated temperature range is claimed.

## Firmware organization and design decisions

Firmware is freestanding C11 with main.c, startup vectors, linker.ld, board.h, registers.h and clock, GPIO and nonblocking serial drivers. It requires no vendor SDK, heap or operating system. engine.c handles evidence acquisition and consistency checks. analysis.c implements restricted graph traversal, vertex deletion impact and deterministic candidate bypass paths. wire.c serializes the complete bounded state and CRC. The target Makefile produces a real Cortex-M4 ELF and binary, not a host-only simulation.

Shared platform sources are imported from jayis1's Symmetry Orbit at immutable commit fd2d02ccc5d760800e6cd779da7e0e0995bf6bb7. tools/import_platform.py records the file list and refuses overwrites. It is provenance tooling and must not be rerun over a completed device. New graph algorithms, protocol summaries, application views and device-specific tests are already specialized. Reuse preserves tested initialization and transport behavior rather than manufacturing hundreds of lines of redundant new drivers.

The first sample establishes an endpoint with no qualification credit. One hundred unchanged consecutive one-millisecond intervals qualify a whole word. At that endpoint the visit counter increments and the word enters H. Continued stable samples earn qualified duration but not more visits. A raw change resets qualification, even if the disturbance never qualifies. The qualification endpoint does not retroactively grant settled dwell to its preceding interval. Stable intermediate positions are retained rather than guessed to be unintended.

A missed tick increments gap and missed-sample diagnostics and restarts the complete qualification window. History survives, but no missed interval becomes observed dwell. Every post-seed sample is accounted as an unknown interval, qualified interval or gap endpoint. Multi-counter acquisition updates are transactional, so overflow cannot leave a half-committed visit. Faults retain the first cause and freeze acquisition evidence; time and transmission-error diagnostics can continue. Codes are zero normal, one configuration error, two watchdog setup failure, three invalid input and four counter exhaustion.

The watchdog is fed only on new acquisition ticks. Clock waits use bounded iteration budgets before SysTick starts; watchdog initialization uses bounded tick waits. Serial service never busy-waits to send a complete frame and drops a pending transmission at its timeout. Mathematical analysis is cached by the retained set: only changed evidence triggers deletion analysis during telemetry generation. This avoids repeatedly imposing that workload during a new qualification window, but a recomputation can still delay foreground acquisition. Detected gaps remain visible. Actual worst-case execution time, sample jitter and GPIOA/GPIOB read skew must be measured; passing host tests does not establish one-millisecond physical performance.

Reset clears all volatile evidence. There is no persistent boot identity, flash journal, settings update protocol or signed remote updater. A watchdog or brownout restart starts another embedded history. The app detects many rollbacks but cannot distinguish every reset from forward-looking telemetry. Reconnection is an operator boundary, not authenticated continuity proof; reconnecting the app does not reset MCU evidence. Start a physically new experiment with an explicit target reset and separately identified notes.

## Mathematical contract and deletion semantics

Vertices are exactly the retained words. Two vertices are adjacent when their XOR has exactly one set bit. This is a hypothetical single-contact-change graph, not a graph of witnessed transitions. For each retained word r, temporarily remove r and its incident edges. Count unordered pairs of distinct surviving words that were connected before removal and disconnected afterward. These pairs must exclude r itself and pairs that were already disconnected. A positive count makes r a cut vertex, called a bottleneck on the screen.

The firmware finds r's original component, subtracts r, and counts pairs remaining connected within each resulting component. If n survivors remain and resulting component sizes are s_i, impact is n(n−1)/2 minus the sum of s_i(s_i−1)/2. Other original components cannot contribute. An absent vertex has zero impact. Empty history has zero components and no bottlenecks. A singleton has one component and no bottleneck. Deleting a leaf has zero separated survivor pairs even though an endpoint is lost. These distinctions prevent unavailable endpoints from masquerading as bypass failures.

The cuts field is a sixteen-bit mask. components counts original components before deletion. loss is the largest single-removal separated-pair count, not the sum over removals or a count of unique vulnerable pairs across all removals. worst is the lowest word attaining a positive maximum, or sentinel sixteen when every impact is zero. Deterministic tie-breaking makes exports reproducible but does not make the lowest-numbered bottleneck physically most important.

The inspector names every affected survivor pair for one selected removal and computes shortest routes before and after removal using ascending numeric neighbor order. Route length includes endpoints. The same retained start and end has a one-vertex route unless that vertex is excluded. Missing endpoints, excluded endpoints or disconnected endpoints have no route. The screen does not infer a physical failure from any such result. Removing an unobserved word changes nothing and is explicitly labelled as such.

The example zero, one, three has bottleneck one and affected pair zero/three. Adding two supplies an alternate route zero–two–three and removes that bottleneck. Adding further words can also introduce new dangling regions and new bottlenecks. Thus bottleneck count is not monotonic progress and zero cuts does not imply a globally connected or robust mechanism. Two disconnected cycles can have zero cuts. Hidden physical coordinates can make every inferred edge wrong; the graph is only a way to ask better experimental questions.

## Protocol and companion application

Each BM1 frame contains twenty unsigned decimal fields in this order: now, samples, gaps, missed, tx_errors, raw, hold, credited, seeded, fault, visits, settings, coverage, qualified_ms, unknown_ms, suggestion, cuts, components, loss, worst. A comma separates the marker and each field. An asterisk, four uppercase hexadecimal CRC digits and newline terminate the frame. CRC-16/CCITT-FALSE uses polynomial 0x1021 and initial value 0xffff over all bytes before the asterisk. coverage repeats settings as an acquisition consistency check.

The general suggestion is the unobserved word nearest the current raw word in Hamming distance, breaking ties numerically; sentinel sixteen means all words are retained. It does not optimize bottleneck removal and is not a motion command. BM1 is repeated in every periodic frame so late attachment does not depend on receiving a unique boot message. CRC detects accidental corruption, not a malicious sender. There is no pairing or authenticated measurement source; local serial access and replay files remain trust boundaries.

The companion is an appropriate Linux desktop application using Python standard-library Tk and POSIX termios rather than a mobile app with a proprietary USB dependency. Its Configuration bottlenecks screen lists all words, observation status, cut status and separated-pair counts. Removal / bypass inspector accepts the excluded word and two endpoints and shows witnesses plus both routes. Acquisition / limits displays the raw counters and interpretation constraints. Connect, Disconnect, Replay and Export CSV are implemented controls, not mock screens.

The parser checks frame bounds, exact fields, decimal ranges, CRC, qualification conservation and recomputed graph summaries. Session checks reject rollback, disappearing retained words, contradictory duplicates, impossible adjacent qualification and altered frozen evidence. Sparse checks are necessary bounds rather than proof of every hidden sample. Live parsing can recover at the next complete BM1 marker and counts corruption; replay rejects malformed records and partial tails. Replay is restricted to regular files no larger than two MiB and cannot replace an owned live port.

Acquisition progress, not mere byte receipt, controls freshness. Two seconds without sample-count advancement closes the link. A fixed one-second device/host elapsed-time discrepancy budget catches growing backlog or implausible clock jumps; oscillator drift can conservatively end long sessions. Failed opens preserve old evidence, successful reconnect begins a new companion session, and serial hangup restores terminal settings where possible. CSV export creates a new file with private permissions and refuses overwrite. It records jayis1 authorship, provenance, warnings, parser diagnostics, total accepted rows and the latest two thousand retained snapshots. Query choices are views, not measured events, and can be reconstructed from exported settings.

## Build, tests and commissioning

Install ARM bare-metal GCC, host GCC, Python with Tk, Xvfb for headless GUI tests, and KiCad 9 with Python bindings and footprint libraries. From the repository root run:

    make -C bypass-map/firmware clean all test fixture
    xvfb-run -a /usr/bin/python3 -m unittest discover -s bypass-map/tests -p test_app.py -v
    /usr/bin/python3 bypass-map/tools/check_hardware.py

The C tests check all retained graphs against an independent transitive-closure oracle and every possible vertex removal, plus qualification, CRC, clock and UART behavior. The Python suite compares summaries with the exhaustively checked C implementation, exercises bypass witnesses, decodes dense and sparse real-encoder traces, and drives actual Tk screens and serial pseudoterminals. The fixture is synthetic test evidence, never measured hardware output. Open it with `/usr/bin/python3 bypass-map/app/main.py --replay bypass-map/firmware/build/demo.bm1`.

The CAD checker runs native schematic ERC and board DRC, exports a fresh schematic XML netlist and compares reference/pin/net, values and footprints against the actual PCB and manifest. Passive-only ERC does not validate Nucleo power circuitry or the external harness. The generator can recreate the carrier with `/usr/bin/python3 bypass-map/tools/generate_hardware.py`; local KiCad preferences and build outputs are ignored. See VALIDATION.md for executed results and tool versions.

Before physical commissioning, inspect soldering, connector orientation, resistor values and unpowered continuity. Power the Nucleo alone and measure its regulated rail, then connect the verified carrier and measure each sense node open and closed. Program only after positively identifying the intended target; the Makefile flash target invokes OpenOCD and ST-LINK but was not executed in this run. Exercise all sixteen words, deliberate chatter, cable disconnection and USB loss. Measure acquisition latency during worst-case graph analysis. Finally compare a manually documented chain and bypass experiment against the displayed results without forcing motion. Fabrication, flashing, electrical operation, enclosure suitability, ESD/EMC and real user benefit remain unverified.
