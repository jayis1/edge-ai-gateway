# Median Gap — three-configuration compromise workbench

Author and creator: jayis1

Copyright (c) 2026 jayis1. Original source code, documentation and locally authored electrical symbols are MIT licensed; see LICENSE. Installed KiCad footprint geometry retains its upstream licensing. Revision A is an unbuilt engineering prototype. The package includes target-linked firmware, a working Linux desktop companion and a routed passive carrier. It is not a fabrication release, calibrated instrument, safety controller or physically validated product. Exact software and electrical CAD checks appear in VALIDATION.md.

## Purpose and overview

Median Gap helps a designer investigate a counterintuitive property of a small mechanical mock-up: three individually observed arrangements can have a coordinate-wise compromise arrangement that has never been observed. Four independent, voltage-free contacts witness positions A, B, C and D on a detached, low-energy mechanism. The instrument collects qualified whole configurations, enumerates distinct triples of those configurations and computes the majority value separately for each position. It reports missing median configurations, the number of triples producing each one, and the actual observed parent triples behind the result.

Consider a tabletop panel with four captive hinged tabs and an adjustable interference bar. The builder records arrangements with A+B closed, A+C closed and B+C closed, with D open throughout. Those words are three, five and six. Each of A, B and C is closed in two of the three arrangements, so their median is word seven: A+B+C closed. The notebook highlights seven if it has not been observed. This makes an experimental question concrete: can all three tabs rest closed together, or does the interference bar, mounting geometry or operating procedure prevent that arrangement? No display result establishes the answer without further observation.

The practical value is traceable investigation rather than automatic diagnosis. A list of sixteen words alone does not explain why a particular missing word is worth considering. Median Gap supplies observed parents that make the question meaningful. A workshop instructor can ask students to predict the result before changing a captive interference piece. A model builder can compare two low-energy mechanism revisions using separate exported sessions. A museum exhibit designer can inspect whether seemingly compatible examples lead to an untested compromise, without manually transcribing every switch state.

The median is not a majority vote among the four switches currently being read. Each switch has its own meaning, and the parents are historical whole configurations. It is also not a vote by people, an average mechanical displacement, a most-frequent configuration, or an instruction to move the mechanism. Support counts distinct unordered triples, not elapsed dwell, repeated visits, confidence, desirability or safety. A frequently repeated configuration does not receive additional weight. A missing result might reflect incomplete exploration, a hidden coordinate, a contact mounting error, friction or a genuine constraint; the device cannot distinguish those explanations.

## Originality and relationship to existing devices

The repository was pulled on its configured main branch before design work. Existing directory names and README purpose excerpts were inspected, and the closest related contracts were read. Bypass Map studies deletion bottlenecks in a one-bit adjacency graph. Symmetry Orbit studies exchanges of position labels. Mixing Gap splices two group projections across a bipartition. Quorum Comb compares three simultaneous redundant sensor indications with a reference contact. None of those reports distinct historical triple medians with parent attribution and per-result support.

Projection Depth is a particularly important related design, not something to hide: it reconstructs a relation from all projections at a selected order. For Boolean relations, closure under coordinate-wise majority is related to determination by binary projections. Median Gap therefore does not claim that its zero-gap condition is an unrelated new mathematical property. Its distinct workflow is direct, one-step triple production, the multiplicity of distinct parent triples, and their concrete explanations. It does not recursively introduce inferred words as new parents, compute a projection depth, or replace observations with a completed relation. This is a new integration and explanation workflow within the repository, using an intentionally shared sensing platform.

Majority operations and median closure are established mathematics. A bounded external search found “Solution-Graphs of Boolean Formulas and Isomorphism,” https://doi.org/10.3233/sat190113; its indexed material explicitly defines ternary majority and Boolean-relation closure. The CSP problem set at https://www.karlin.mff.cuni.cz/~barto/CSP/CSP2122Z_Set5.pdf discusses majority-compatible relations and binary projections. These are mathematical prior art, not proof that the proposed contact workbench is absent from the market. Worldwide novelty, patentability, freedom to operate and exclusive originality are unverified. A logic analyzer with analysis software can reproduce the computation, while paper notes may be better for a very short demonstration.

## Hardware specification and system boundary

The controller assembly is a separately purchased ST NUCLEO-F401RE, MB1136 family, containing an STM32F401RET6 Cortex-M4 MCU with 512 KiB flash and 96 KiB SRAM. Firmware restores the nominal internal 16 MHz HSI clock and samples GPIO on newly observed millisecond ticks. USART2 sends at 115200 baud, eight data bits, no parity and one stop bit. The development board's ST-LINK USB virtual COM connection carries those bytes to a Linux host. Firmware does not enable its UART receiver and provides no command parser, remote update interface or actuator output.

The custom board is an 80 by 70 mm passive carrier with two copper layers and nominal 1.6 mm FR-4 thickness. It connects through insulated harness wires; it is not a mechanically mating Arduino shield or a standalone MCU board. The processor, voltage regulator, reset circuitry, processor decoupling, debugger and USB bridge are on the mandatory purchased Nucleo assembly. Six through-hole headers and eight axial resistors are the fourteen components on the carrier. Its schematic includes actual numbered symbols and labelled nets, and its PCB includes assigned footprints, routed copper and a closed outline.

Each input has a 10 kilohm pull-up from the sense node to regulated 3.3 V and a 1 kilohm series resistor between that node and the external contact. Closing the contact connects its signal to shared ground. Four Omron D2F-01L low-level lever microswitches are candidate position witnesses; equivalent low-current reed switches are possible when mounted with captive magnets. Their wetting-current requirement, hysteresis, operating force, overtravel, reliability and geometry need physical evaluation. No procurement lot, stock availability, price or contact technology has been qualified by this design exercise.

There is no battery, charger, radio, cloud dependency, SD card, display panel, motor, relay or high-current load. The companion computer is the user interface. The device is intended for a dry indoor bench and small, hand-operated, detached demonstrators. It has no claimed ingress rating, temperature qualification, industrial isolation or regulatory certification. Contact position is a binary witness, not calibrated displacement or proof of a mechanically stable equilibrium.

## Architecture and block diagram

    Four detached position contacts A / B / C / D
        | voltage-free closure to common ground
        v
    J3 / J4 / J5 / J6 on passive carrier
        | 1k series + 10k pull-up per channel
        v
    J2 sense harness --> external NUCLEO-F401RE GPIO
        | whole-word qualification: 100 unchanged 1 ms intervals
        v
    Volatile set H of observed four-bit configurations
        | distinct unordered triples; bitwise majority
        v
    Missing-median mask / triple counts / first missing median
        | MD1 CRC-protected telemetry, USART2 TX
        v
    ST-LINK USB virtual COM --> Linux Tk desktop
        | median census / parent explanations / acquisition limits
        v
    Strict replay and private local CSV evidence export

The word value is A + 2*B + 4*C + 8*D. GPIO low means closed and becomes logical one in the board driver. Named display columns use A B C D order, not the usual most-significant-bit-first binary notation. Word five means A and C closed. A bit at index w in settings means the whole word w has qualified at least once. This sixteen-bit history is different from the four-bit current reading and is never automatically filled with inferred medians.

J1 pin one connects to Nucleo CN6 pin four, regulated 3V3. J1 pin two connects to CN6 pin six, ground. J2 pins one through four connect respectively to CN8 pins one through four: A0/PA0, A1/PA1, A2/PA4 and A3/PB0. The analog-labelled pins are configured as digital inputs. J3, J4, J5 and J6 carry POSITION_A, POSITION_B, POSITION_C and POSITION_D, respectively, with signal on pin one and ground on pin two. USART2 transmit uses PA2 alternate function AF7.

The connector reference is ST UM1724, Table 16 for NUCLEO-F401RE. Inspect the actual purchased MB1136 revision and virtual-COM solder bridges before connecting; the standard VCP path uses SB13/SB14 ON and SB62/SB63 OFF. Register addresses correspond to STM32F401 RM0368, and Cortex-M4 startup follows the memory and vector conventions described in PM0214. Manufacturer reference: https://www.st.com/resource/en/user_manual/um1724-stm32-nucleo64-boards-mb1136-stmicroelectronics.pdf. These documented mappings still require unpowered harness inspection and continuity testing on the actual assembly.

## Bill of materials, power and physical construction

R1, R3, R5 and R7 are 10 kilohm pull-ups. R2, R4, R6 and R8 are 1 kilohm series resistors. Use one-percent axial resistors compatible with DIN0207 footprints and 7.62 mm lead spacing. J1 and J3 through J6 are two-position 2.54 mm vertical headers; J2 is a four-position header. The machine-readable reference/value/footprint/pin manifest is kicad/connectivity.json. The complete system also needs the Nucleo, compatible USB cable, four external switches, insulated leads, strain relief and an insulating enclosure. None of these external items is silently included in the carrier BOM.

Nominal closed-channel current is 0.30 mA, computed as 3.3 V divided by 11 kilohms. Four closed channels consume 1.20 mA and 3.96 mW from that rail, and a closed sense node is approximately 0.30 V. These ideal calculations exclude tolerances, contact resistance and supply variation. Nucleo USB consumption dominates and must be measured on the assembled device; no total-power measurement or battery-life claim is supplied. The external development board provides rail regulation and its own decoupling. The carrier is deliberately a short-harness, low-frequency passive interface, not a separately powered remote sensor.

A practical mechanical arrangement uses four captive hinged tabs on an insulating base, each with a separate adjustable switch bracket. Position each lever so the designated closed resting position operates it with sufficient overtravel but without forcing the tab. Label the tabs A through D and photograph the convention. An optional removable interference bar can prevent the three-tab arrangement used in the example, but it must not store hazardous energy or require force to bypass. Start with independent switches on the bench before adding the mechanism so electrical polarity and channel identity can be checked separately from mechanics.

The carrier has no mounting holes: use insulating edge supports rather than drilling into reviewed copper. Keep strain relief independent of soldered joints and provide access to USB, reset and programming connections. The carrier dimensions are not enclosure dimensions. Final bracket, panel, support and enclosure dimensions depend on the chosen demonstrator and remain an explicit fabrication task. Avoid sharp edges, pinches, loose magnets and contact force large enough to alter the behavior being explored.

USB ground is common to every contact; there is no galvanic isolation. The series resistors are not certified overvoltage, reverse-polarity, ESD or surge protection. Never connect mains, vehicle wiring, powered outputs, unknown industrial contacts or operating safety circuits. Wire only with power removed. An open cable resembles an open contact and a shorted cable resembles a closed contact. Manual continuity tests and a photographed known-word check are necessary because firmware cannot identify these faults from binary input alone.

## Firmware organization and acquisition decisions

Firmware is freestanding C11 with main.c, startup vectors, linker.ld, board.h, registers.h and separate clock, GPIO and nonblocking serial drivers. It uses no heap, vendor SDK or operating system. engine.c qualifies observations and maintains consistency invariants. analysis.c enumerates triples and finds deterministic parent witnesses. wire.c serializes the bounded state with a CRC. The Makefile links a Cortex-M4 ELF and produces a target binary; host tests supplement rather than replace that target build.

The acquisition platform, serial transport, passive carrier generator and existing platform regression tests are explicitly reused from jayis1's Bypass Map at commit 90841adee56882d129eefc3c8d8fccb390b537c2. tools/import_platform.py records the exact source list and refuses overwrites. It is provenance tooling, not a normal build step. The triple analysis, MD1 summaries, median interface and device-specific tests are specialized here. Shared drivers contribute useful, tested behavior rather than duplicated lines written merely to satisfy a size threshold.

The first sample establishes an endpoint with no qualification credit. One hundred unchanged consecutive one-millisecond intervals qualify the complete four-bit word. At that endpoint, visits increases and the word enters H. Continued stable samples earn qualified duration but not more visits. Any raw change restarts qualification, even when the disturbance never qualifies. The qualification endpoint does not retroactively grant settled dwell to the preceding window. Stable intermediate positions are retained rather than guessed to be unintended.

A missing sample increments gap and missed-tick diagnostics, retains history and restarts the complete qualification window. No missed interval earns observed dwell. Multi-counter acquisition updates are transactional, so exhaustion cannot commit half a new visit. The first terminal fault cause is retained, acquisition evidence freezes, and only time and transmission-error diagnostics can continue. Codes are zero normal, one configuration error, two watchdog setup failure, three invalid input and four counter exhaustion. Counter saturation is not silent wraparound.

Clock waits are bounded before SysTick starts. Watchdog startup has bounded tick-based waits, and the watchdog is serviced only on a newly observed acquisition tick. Serial transmission never waits to send an entire frame; a pending frame is dropped at its timeout and the diagnostic counter advances. Analysis results are cached by retained history so unchanged evidence does not repeatedly trigger triple enumeration. A new history can still cause foreground delay. Actual sample jitter, cross-port GPIO read skew, worst-case analysis execution and oscillator tolerance require physical measurement; host tests do not establish continuous one-millisecond acquisition on an actual board.

Reset clears all volatile evidence. There is no flash journal, persistent boot identifier, authenticated updater or remote settings protocol. A watchdog or brownout recovery starts another MCU history. The application rejects detectable rollbacks, but not every reset can be distinguished from forward-looking telemetry. Reconnecting the app creates a new host session but does not reset MCU evidence. Start a physically new experiment with an explicit target reset and separately identified fixture notes.

## Mathematical contract

Let H be the set of observed words. For every a < b < c in H, compute m = (a AND b) OR (a AND c) OR (b AND c). The result is the unique word minimizing the sum of Hamming distances to the three parents. This distance is a count of differing contact bits, not physical distance or effort. The support of w is the number of distinct unordered triples with median w. Repeated parent words are excluded: a triple containing the same word twice has that word as its median and therefore cannot generate a missing median.

The holes field contains every supported median that is absent from H. The triples field is the sum of support over those absent words; it is not the number of missing words. max_support is the largest support among missing words, zero if none. first is the lowest-numbered missing median, or sentinel sixteen when none. It is not necessarily the most-supported gap. The census screen also shows support for observed words, so observation and derivation remain separate concepts.

Empty history, one word and two words produce no distinct triples. Their zero-gap summary is not evidence of comprehensive exploration; the UI labels the insufficient-history case. A full history has no missing medians even though many triples exist. Adding evidence can remove a hole by directly observing it, but can also create new triples and new holes elsewhere. Gap counts are not monotonic progress scores. The algorithm never recursively treats an absent median as an observed parent. Missing direct medians and a fully generated closure are different outputs, and only the former is implemented.

The parent inspector lists every distinct supporting triple for a selected word and shows the first triple's bit votes channel by channel. Parent order is ascending numeric order for reproducibility, not a chronological sequence. Visits, approach directions, forces and elapsed intervals are not attached to those parents. Consequently a plausible parent triple cannot establish a feasible transition between its members or existence of a physical compromise configuration. Keep the fixture photograph and experimental notes with any exported numerical result.

## Protocol and application interface

Each MD1 frame carries twenty unsigned decimal fields in order: now, samples, gaps, missed, tx_errors, raw, hold, credited, seeded, fault, visits, settings, coverage, qualified_ms, unknown_ms, suggestion, holes, triples, max_support, first. A comma separates the marker and each field. An asterisk, four uppercase hexadecimal CRC digits and newline terminate the frame. CRC-16/CCITT-FALSE uses polynomial 0x1021 and initial value 0xffff over every byte before the asterisk. coverage repeats settings as a consistency check. CRC is corruption detection, not authentication.

The generic suggestion names the absent word nearest the current raw word in Hamming distance, with numeric tie-breaking; sixteen means all words are retained. This is a separate exploration aid, not a ranking of median gaps. Every periodic frame includes the MD1 marker, permitting late attachment without a one-shot boot message. There are no host-to-device commands, pairing secrets or credentials. Local serial access and replay files remain trust boundaries; a hostile sender could construct a consistent fabricated history.

The companion is a Linux Python/Tk application using the standard library and POSIX termios. A desktop app is appropriate because this prototype uses a wired USB virtual COM link and local evidence files. Its Median census tab lists all sixteen words, observed membership, missing-median classification and support. Triple witnesses explains a selected result. Acquisition / limits displays raw counters and interpretation constraints. Connect, Disconnect, Replay and Export CSV are functional controls. The app does not infer a physical device identity from a serial path and offers no automatic safety action.

Parsing enforces bounded frame sizes, exact fields, unsigned ranges, CRC and recomputed median summaries. Session checks reject contradictory duplicate records, rollback, disappearing history, impossible adjacent qualification and changes to frozen evidence. Sparse checks are necessary bounds, not reconstruction of every unreported sample. Live framing can resynchronize at the next complete MD1 marker while counting corruption. Replay is strict, requires a regular file no larger than two MiB, rejects partial tails, and cannot replace an owned live port. The supplied demo is synthetic C-encoder output, not measured hardware data.

Two seconds without sample-count advancement ends a live link. A fixed one-second device/host elapsed-time discrepancy budget catches accumulated buffering or implausible clock jumps. Uncalibrated oscillator drift can conservatively end long sessions. Port failures preserve retained evidence, and serial close restores original terminal settings where the operating system still permits it. CSV export creates a new private file, refuses overwrite and includes author, provenance, connection state, warnings, parser diagnostics, total accepted rows and the latest two thousand snapshots. Export explicitly before resetting or closing an experiment; the application is not a durable journal.

## Build, verification and commissioning

Required tools are ARM bare-metal GCC, host GCC, Python with Tk, Xvfb for headless GUI testing, and KiCad 9 with Python bindings and footprint libraries. From the repository root run:

    make -C median-gap/firmware clean all test fixture
    xvfb-run -a /usr/bin/python3 -m unittest discover -s median-gap/tests -p test_app.py -v
    /usr/bin/python3 median-gap/tools/check_hardware.py

Launch the synthetic example with:

    /usr/bin/python3 median-gap/app/main.py --replay median-gap/firmware/build/demo.md1

The C analysis test checks every retained set against an independently computed Hamming-distance minimizer, including per-word support, summary fields and parent witnesses. Acquisition tests cover all ordered word pairs, qualification boundaries, raw glitches, missing ticks, timer wrap, overflow and terminal freezes. Clock and serial driver tests exercise register-backed failure paths. The Python suite compares summaries with the exhaustively tested C implementation and drives actual Tk controls and Linux pseudoterminals using real C-encoder fixtures. Synthetic transport exercises do not establish USB operation with a physical Nucleo.

The CAD checker runs native schematic ERC and board DRC, exports a fresh XML netlist and compares reference/pin/net, values and full footprint identities with actual PCB pads and the manifest. Passive-only ERC does not validate the external development board's regulator, the harness or a contact's electrical reliability. The schematic is also rendered for visual inspection. Build output, temporary CAD preferences and caches are ignored. To regenerate the carrier, use /usr/bin/python3 median-gap/tools/generate_hardware.py; normal verification does not require regeneration.

Before physical commissioning, inspect soldering, connector orientation, resistor values and unpowered continuity. Power the Nucleo alone and measure its regulated rail. Attach the checked carrier and measure every sense node open and closed. Program only after positively identifying the intended target; the optional Makefile flash rule uses OpenOCD and ST-LINK but has not been exercised on hardware. Check all sixteen known words, held inputs at boot, deliberate chatter, cable loss and USB disconnection. Measure acquisition latency during a new-set analysis. Finally reproduce the three/five/six example and add seven only if the real demonstrator permits it without force. Fabrication, flashing, electrical bring-up, mechanical calibration, environmental behavior, EMC and real user benefit remain unverified.
