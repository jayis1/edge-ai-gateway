# Replay Basis — observed-setting replay reduction fixture

Author and creator: jayis1

Copyright (c) 2026 jayis1. Original source code, documentation and locally authored electrical symbols are MIT licensed; see LICENSE. Installed KiCad footprint geometry retains its upstream licensing. Revision A is an unbuilt engineering prototype, not a fabrication release or safety instrument. Target linking, software tests and electrical CAD checks are documented in VALIDATION.md. No fabricated board, programmed MCU, measured acquisition timing or physical user study is claimed.

## Purpose and practical value

Replay Basis helps a workshop designer reduce a long list of physically observed switch settings to a small, inspectable replay checklist. Four voltage-free contacts witness binary positions A, B, C and D on a detached control-panel mock-up or low-energy mechanism. The instrument remembers every qualified whole setting. It then finds the smallest subset of those settings that preserves every pairwise value actually observed. The companion shows which settings to retain, which are indispensable because they alone witness a particular pair value, and the concrete retained witnesses for every pair cell.

Consider a museum technician developing a four-option interactive panel. During exploration the technician tries many combinations, including repeated visits and intermediate positions. Before repeating a manual inspection on a revised mock-up, they want a short checklist retaining the original two-option interactions. Handwritten simplification can accidentally remove the only example of one interaction. This fixture produces an exact, deterministic reduced list and explains its coverage. It does not record whether the exhibit behaved correctly; the technician must attach a separate result and acceptance criterion to each actual test.

The distinction matters: an observed configuration is evidence of contact positions, not a passed test. The reduced list preserves pair membership only. It discards higher-order configuration coverage, time spent, order, repeated exposure and transition history. A failure triggered by three options together may disappear from a pair-preserving checklist. Use the reduction only when pairwise coverage is the chosen experimental objective, never to justify omitting known failure cases, required regulatory tests or safety checks.

Target users include makerspace instructors, mechanical-computing educators, museum workshop technicians and designers of detached tactile control panels. Students can explore all settings, predict which are redundant and inspect why a selected minimum needs each member. Another useful experiment compares two panel layouts: collect a separate observed history for each, export both, and compare the retained pair obligations before comparing their reduced checklists. Practical time savings and usability remain hypotheses for physical evaluation, not measured benefits.

## Distinction, prior art and scope

The repository was pulled on its configured main branch, directories were listed, README titles were inventoried and the nearest measurement contracts were read before this concept was selected. Pair Cover records pairwise coverage and suggests an uncovered setting to explore next. Its greedy guidance does not solve a minimum replay subset of already observed words. Projection Depth asks which orders of projections reconstruct the full observed relation. Median Gap derives unobserved majority words from triples. Replay Basis instead compresses the observed history into an exact pair-preserving checklist, never adding an unobserved candidate to that checklist.

Set cover, covering arrays and test-suite minimization are established methods. A bounded external search located “Optimal Minimisation of Pairwise-covering Test Configurations Using Constraint Programming,” https://hal.science/hal-01352831, and “How Low Can We Go? Minimizing Interaction Samples for Configurable Systems,” https://arxiv.org/html/2501.06788. These are relevant prior art, not concepts invented here. The proposed contribution is the integrated slow-contact acquisition and explainable replay-reduction workflow. No worldwide novelty, patentability, freedom-to-operate or absence of similar products is established.

A spreadsheet or software-only planner is cheaper if settings can be entered reliably by hand. A logic analyzer is better for rapid electrical transitions. This design is justified where automatic observation of actual detached positions and an immediate reduced checklist are useful enough to warrant a fixture. The passive carrier and processor support are intentionally shared infrastructure, not claimed as a new semiconductor architecture. The device does not control the panel, actuate a mechanism, connect to operating machinery or make a pass/fail decision about the object under test.

## Hardware specifications

The mandatory controller assembly is a separately purchased ST NUCLEO-F401RE, MB1136 family, containing an STM32F401RET6 Cortex-M4 with 512 KiB flash and 96 KiB SRAM. Firmware uses the nominal internal 16 MHz HSI clock, a millisecond SysTick and USART2 transmit at 115200 baud, eight data bits, no parity and one stop bit. The development board provides the regulator, MCU decoupling, reset circuitry, ST-LINK programming interface and USB virtual COM bridge. Those components are not silently represented as part of the custom PCB.

The custom carrier is an 80 by 70 mm two-layer board, nominally 1.6 mm FR-4. It has six through-hole headers and eight axial resistors. Four input channels each use a 10 kilohm pull-up from regulated 3.3 V to the sense junction and a 1 kilohm series resistor from that junction to an external switch. The switch closes to common ground. All four GPIOs are digital inputs with internal pull resistors disabled. Logical one means a closed contact even though the measured pin level is low.

There is no FPGA, battery, charger, radio, cloud account, motor, relay, display or memory card. The host computer is the user interface. Suitable candidate position witnesses include Omron D2F-01L low-level lever microswitches operated by captive panel tabs. Equivalent dry-contact switches require evaluation of minimum load, hysteresis, operating force and lifetime in the actual fixture. Component stock, supplier pricing and a procurement lot have not been qualified. The design is for dry indoor, short-harness bench experiments; no ingress, environmental or EMC rating is asserted.

## Architecture and block diagram

    Four detached position contacts A / B / C / D
        | voltage-free closure to shared ground
        v
    J3 / J4 / J5 / J6: 1k series and 10k pull-up channels
        | J2 insulated sense harness; J1 regulated 3V3/GND
        v
    External NUCLEO-F401RE PA0 / PA1 / PA4 / PB0
        | whole-word qualification, 100 unchanged acquired intervals
        v
    Retained 16-bit set H of observed whole configurations
        | six binary pairs, 24-bit union of witnessed pair cells
        v
    Exact subset search: minimum cardinality, numeric-mask tie break
        | retained basis + essentials + omitted setting count
        v
    RB1 CRC-protected telemetry through USART2 TX and ST-LINK USB
        v
    Linux desktop: replay checklist / pair witnesses / diagnostics
        | strict recording replay and private local CSV export
        v
    Human-managed repeat experiment; no actuator or automatic test result

The whole word is A + 2*B + 4*C + 8*D. Displayed columns use A B C D order, so word nine appears as 1 0 0 1. The history mask has bit w set when whole word w has qualified. It is not the current four-bit contact vector. The pair map is a third object: six groups of four bits ordered AB, AC, AD, BC, BD and CD. Keep these representations separate when inspecting exported data.

Carrier J1 pin one connects to Nucleo CN6 pin four, regulated 3V3; J1 pin two connects to CN6 pin six, ground. Carrier J2 pins one through four connect respectively to Nucleo CN8 pins one through four: A0/PA0, A1/PA1, A2/PA4 and A3/PB0. J3 through J6 carry POSITION_A through POSITION_D, with signal on pin one and ground on pin two. USART2 TX is PA2 alternate function AF7. The firmware does not enable its UART receiver.

These connector assignments were checked against ST UM1724 Rev 17, Table 16, downloaded from https://www.st.com/resource/en/user_manual/um1724-stm32-nucleo64-boards-mb1136-stmicroelectronics.pdf. Its virtual-COM guidance specifies SB13/SB14 ON and SB62/SB63 OFF. Inspect the actual purchased board revision and bridges before wiring. Peripheral register definitions follow STM32F401 RM0368; startup and exception conventions follow Cortex-M4 PM0214. Document checks do not replace unpowered continuity inspection of the assembled harness.

## BOM, power and physical assembly

R1, R3, R5 and R7 are 10 kilohm resistors; R2, R4, R6 and R8 are 1 kilohm resistors. Use one-percent axial parts fitting the DIN0207 6.3 mm body footprint and 7.62 mm lead spacing. J2 is a four-position 2.54 mm vertical header; the remaining five headers have two positions. kicad/connectivity.json supplies exact reference, value, footprint and pin-net assignments. The complete system also needs the Nucleo, compatible USB cable, four external switches, insulated leads, strain relief and an insulating enclosure.

At nominal component values, each closed path draws 3.3 V / 11 kilohms = 0.30 mA, leaving the sense node at approximately 0.30 V. Four closed paths draw 1.20 mA and consume 3.96 mW from the regulated rail. These are ideal carrier calculations, not measured total USB demand. The Nucleo and debugger dominate system consumption. Verify real open/closed voltages, supply tolerance, USB consumption and contact reliability before relying on any observation. A low wetting current may not break through contaminated contacts.

Mount four captive hinged tabs or maintained switches on an insulating plate with clear A through D labels. Photograph the meaning of each state and any mechanical constraints. Adjust switch brackets to operate positively without excessive force or overtravel. Begin with independent switches before attaching them to a mechanism. Mechanical operating forces can change the behavior being studied. No bracket dimensions are universal; switch alignment, panel thickness and enclosure clearances must be resolved for the actual purchased parts.

The PCB is a wired carrier, not a mechanically mating Arduino shield. It has no mounting holes; use insulating edge supports rather than drilling into routed copper. Keep harness strain relief separate from solder joints and preserve access to reset, USB and programming connections. The 80 by 70 mm outline is not the size of the complete system enclosure. The Nucleo, harness bends, connector height and contact mechanisms require additional space and a separate fit check.

Only disconnected voltage-free contacts may be connected. Never attach powered outputs, vehicle wiring, mains, unknown industrial terminals or switches still wired into another appliance. USB ground is common to all channels; there is no galvanic isolation. Series resistors are not certified ESD, surge, reverse-polarity or overvoltage protection. Connect with power removed and inspect polarity before applying USB power. An open cable resembles an open switch; a short resembles a closure. Firmware cannot distinguish those faults without an independent physical check.

## Firmware organization and acquisition

The implementation is freestanding C11 with main.c, startup.c, linker.ld, board.h, registers.h and separate clock, GPIO and nonblocking serial drivers. It has no heap, vendor SDK or operating system. engine.c handles contact qualification and accounting; analysis.c performs exact replay minimization; wire.c formats telemetry and CRC. The Makefile links a Cortex-M4 ELF and produces a binary using GNU Arm tools. The linker declares the MCU flash and SRAM and reserves stack headroom. Interrupts only advance the millisecond tick; analysis runs in the foreground.

The acquisition and transport platform, startup code, register definitions, carrier generator and associated regression tests are reused from jayis1's Median Gap at commit c80b88c49d8a7cf73da3d7f056f571edd490c61d. tools/import_platform.py records the immutable source file list and refuses existing-file overwrites. It is provenance tooling, not a normal rebuild command. Replay analysis, pair projection, RB1 summary, explanation screens and design-specific tests are specialized here. Shared tested drivers are real firmware, not padding disguised as novel functionality.

The first sample establishes an endpoint without stability credit. A whole word qualifies after one hundred unchanged consecutive one-millisecond intervals. That endpoint adds one visit and retains the word. Continued stable observations earn qualified duration but not more visits. Every raw change restarts the entire window, including a brief disturbance that never qualifies as a new word. The qualification endpoint does not retroactively label the preceding window settled. This deliberately conservative bundle qualification prevents independent debounce filters from synthesizing a whole setting that was never jointly observed.

A missing sample increments gap and missed-tick counters, preserves historical words and restarts qualification. Missing time never becomes settled dwell. Counter updates are transactional: overflow latches an exhaustion fault without committing half an acquisition. The first terminal fault cause is retained. Codes are zero normal, one configuration error, two watchdog setup failure, three invalid input and four counter exhaustion. After a terminal fault, acquisition evidence freezes; timestamp and transmission-error diagnostics can continue.

Clock startup waits have iteration budgets before SysTick exists. Watchdog setup uses bounded tick-based waits and is serviced on newly observed sampling ticks. UART transmission drains nonblockingly, rejects a second pending frame and abandons a timed-out frame rather than blocking acquisition forever. Analysis results are cached by the observed history. Exact search can nevertheless delay foreground sampling when new evidence arrives; such delay is exposed as missed acquisition rather than invented continuity. Worst-case target execution time, cross-port read skew and oscillator error remain physical measurement gates. This is not a guaranteed continuous one-kilohertz recorder.

## Exact reduction contract

Let H be the set of observed words and C(w) the six pair cells contributed by word w. The goal is the union of C(w) over H. Choose B contained in H with the same union and smallest cardinality. Among equal-size choices select the smallest numeric sixteen-bit subset mask. This tie rule is not lexicographic order of sorted word lists and is not an optimized movement order. The selected words may require intervening settings to reach physically; neither their numeric order nor direct adjacency is a motion instruction.

For pair index p with earlier coordinate a and later coordinate b, the pair value is bit(a) + 2*bit(b), and its coverage bit is 4*p + value. The earlier coordinate is the low bit. Printed pair labels show earlier then later coordinate, so value one is printed 10. This differs from Pair Cover's protocol convention and is explicitly versioned as RB1; do not feed PC1 recordings to this application or copy masks between protocols without conversion.

The basis field contains B. size is its cardinality. essential contains each observed word whose removal from the full H loses at least one pair cell. Such a word must occur in every coverage-preserving subset, even a nonminimum one. A word selected in B need not be essential: another optimum may replace it. saved is the number of distinct observed words omitted from B, not the number of visits saved, elapsed time saved or guaranteed cost reduction. Repeated visits never add optimization weight.

For empty history, every summary field is zero; that means no evidence, not successful coverage. For singleton history, that word is selected and essential. When all sixteen words have been observed, the canonical basis contains words 0, 7, 9, 10 and 12; five settings preserve all twenty-four pair cells, with eleven omitted and no globally essential word. The tests independently establish that no four-setting subset covers the same obligations. A partial history can preserve fewer than twenty-four cells perfectly, so the display always reports the observed-cell denominator separately.

The embedded search uses fixed arrays and bounded recursion over at most sixteen words, pruning branches that cannot cover a required cell or cannot improve cardinality. It never uses missing configurations as candidates. The desktop independently builds a subset-lattice dynamic program for all histories before opening a live serial connection. Every reported embedded optimum is recomputed by the companion. Agreement detects implementation or data inconsistencies; it is not authenticated evidence or physical calibration.

## Protocol, companion and operating workflow

Every periodic record begins RB1 and carries twenty unsigned decimal fields in order: now, samples, gaps, missed, tx_errors, raw, hold, credited, seeded, fault, visits, settings, coverage, qualified_ms, unknown_ms, suggestion, basis, size, essential and saved. A star introduces four uppercase hexadecimal CRC digits, followed by newline. CRC-16/CCITT-FALSE covers the marker and comma-separated body with initial value 65535 and polynomial 0x1021. The standard check string 123456789 produces 0x29B1. There are no host commands or remote firmware-update messages.

The suggestion field is separate from the reduced checklist: it identifies a currently unobserved whole word with minimum Hamming distance from raw, breaking ties numerically. Sentinel sixteen means all whole words were observed. It does not optimize future coverage or promise physical reachability. Treat it as an optional exploration prompt only. The basis always contains previously observed words regardless of what the prompt proposes.

Run python3 replay-basis/app/main.py on Linux with Tk installed. Select the ST-LINK virtual serial device and press Connect. The Minimum replay checklist screen lists all sixteen whole words with observed, selected and essential flags. Pair witnesses accepts a cell index from zero through twenty-three and shows both selected and full-history witnesses, plus the complete reduced list. Acquisition / limits displays every protocol field and the interpretation limits. No network backend or downloaded application package is required.

After exploration, export a CSV to a new filename and record the fixture photograph and test purpose alongside it. Use the selected list for a separately managed repeat experiment. The application does not automatically clear MCU history, score replay completion or attach outcomes. Disconnect preserves host evidence; reconnect starts a new host session but does not reset the target. For a genuinely new experiment, explicitly reset the target and document that boundary. Volatile evidence disappears on MCU reset or power loss.

Replay accepts bounded regular RB1 files while disconnected, rejects empty files, partial trailing frames and files larger than two MiB, and labels provenance as replay. Export creates a new file with owner-only permissions and refuses overwrites. It includes author, provenance, connection state, warnings, parser errors and row counts before the telemetry. Only the latest two thousand accepted snapshots are retained; this is a bounded evidence viewer rather than an unlimited logging service.

The parser checks CRC, field format, limits, exact analysis, qualification accounting and monotonic histories. Sparse transitions receive necessary consistency checks, not a complete reconstruction of hidden operations. Live framing can recover from a truncated message using the complete marker. The GUI disconnects after stale acquisition, terminal faults, impossible transitions or excessive host/device progress discrepancy. A two-second freshness limit and fixed one-second discrepancy budget are conservative guards, not synchronized clocks. Oscillator drift can eventually require reconnection.

CRC is not authentication. A local process with serial or recording-file access can forge coherent evidence. There are no embedded credentials or network services; restrict device permissions and protect exported files using normal host access controls. Without a persistent boot identifier, some target resets cannot be distinguished from forward-looking telemetry. A new host connection alone does not establish a new MCU history. Do not combine independent experiments merely because their counters appear compatible.

## Reproduction and physical acceptance

From the repository root run make -C replay-basis/firmware clean all test fixture. It cross-links the target, runs sanitized host tests and generates an explicitly synthetic RB1 fixture. Run xvfb-run -a /usr/bin/python3 -m unittest discover -s replay-basis/tests -p test_app.py -v for independent analysis, actual Tk screens, serial pseudoterminal interactions, replay and export checks. The simulated fixture comes from the real C acquisition engine and wire encoder, not fabricated hardware measurements.

With KiCad 9 and its Python bindings installed, run /usr/bin/python3 replay-basis/tools/check_hardware.py. This performs native ERC and DRC, exports a fresh schematic netlist and compares every reference, pin net, value and footprint with the PCB and manifest. tools/generate_hardware.py regenerates authored CAD inputs when deliberately requested; ordinary validation does not rewrite them. The schematic has embedded numbered symbols and labelled connected nets, and the PCB has actual footprints and routed copper. See VALIDATION.md for executed results and limitations.

Before physical use, inspect the unpowered carrier and harness, verify the purchased Nucleo revision and solder bridges, measure input voltages and total USB demand, and program only an explicitly identified target through ST-LINK. Exercise every switch word against an independent checklist, induce brief chatter, unplug USB and examine watchdog and brownout recovery. Measure worst-case acquisition jitter while histories change and verify contact operating force does not distort the fixture. Compare a manual pair table with the exported basis before relying on reduction. Fabrication, programming, electrical bring-up, mechanical fit, regulatory compliance and real workshop benefit remain unverified acceptance gates.
