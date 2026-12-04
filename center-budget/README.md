# Center Budget — observed-configuration staging workbench

Author and creator: jayis1

Copyright (c) 2026 jayis1. Original source code, documentation and locally authored symbols are MIT licensed; see LICENSE. Installed KiCad footprint material retains its upstream licensing. Revision A is an unbuilt engineering prototype, not a fabrication release or a safety instrument. Software builds, synthetic acquisition tests and electrical CAD checks establish properties of the delivered files. Fabrication, programming, electrical performance, mechanical usefulness and worldwide novelty remain unverified. See VALIDATION.md for executed checks.

## Purpose and practical value

Center Budget helps a workshop designer choose a neutral staging arrangement for a small, manually reconfigured fixture. Four voltage-free contacts witness four binary positions. After an operator demonstrates the arrangements actually used in an exercise, the instrument finds every candidate staging word that minimizes the worst-case number of differing contacts to those observed arrangements. It keeps observed configurations separate from mathematical candidates, identifies the observations responsible for each candidate's worst case, and previews how an additional demonstrated arrangement would change the budget.

Consider a tabletop assembly-training panel with four captive hinged locating tabs. Different practice pieces require different combinations of tabs. Between demonstrations, an instructor wants a repeatable starting arrangement that does not make one exercise disproportionately complicated. Counting the most frequently used arrangement answers a frequency question, not a worst-case question. Choosing a coordinate-wise majority minimizes a sum-of-differences objective, which is also different. Center Budget instead asks how small the largest difference can be, when every retained arrangement counts equally. It does not measure work, speed, force or productivity.

If only word zero has been observed, zero is the unique center and the budget is zero. If both zero and fifteen have been observed, every two-closed-contact word is a center with budget two. None of those centers was necessarily demonstrated. The interface explicitly shows which centers are observed, preventing an attractive numerical compromise from becoming a fictitious tested arrangement. The operator can inspect word three and see zero and fifteen as tied worst-case witnesses. If mechanical interference prevents word three, the correct response is to reject it operationally, not force the fixture or pretend the mathematical model includes that interference.

The primary audience is designers of detached teaching mechanisms, museum demonstrators, manual setup trainers and low-energy mock control panels. The instrument is a local observation aid, not a controller. It has no motor, relay, lock, network service or command channel. A paper checklist is often sufficient for a short lesson; a camera is preferable when geometry matters; a logic analyzer is preferable for fast transitions. The proposed benefit is reliable slow-contact capture with transparent worst-case explanations, without manual transcription of every settled setting. Physical user trials are needed to establish whether that benefit justifies the hardware.

## Distinction, mathematical prior art and provenance

The configured repository is jayis1/hardware-design-lab. Its remotely advertised default branch is main. The checkout was clean and pulled before selection. Existing top-level device directories and README titles were inventoried. Cover Radius and Median Gap were read in detail because they are the closest conceptual neighbors. No daily-ideas material is involved and this design does not introduce a unified hardware tree or command framework.

Cover Radius asks for words most distant from their nearest retained observation. Center Budget asks for words nearest in the worst case to all retained observations. There is an important exact relationship in binary Hamming space: complementing a candidate changes every distance d into four minus d. Consequently the minimum worst-case budget equals four minus the covering radius for nonempty histories, and the center mask is the complemented farthest-word mask. This device does not claim that these are unrelated mathematical discoveries. Its distinct intended workflow is staging selection, worst-case witness attribution, observed-versus-hypothetical center qualification, and diameter context rather than diversity-seeking exploration. The shared acquisition hardware is intentionally reused, not presented as a newly invented resistor topology.

Median Gap computes coordinate-wise majority for each distinct observed triple and counts missing medians. That sum-distance compromise is not this minimax objective over the complete retained set. The established closest-string problem explicitly minimizes maximum Hamming distance; a bounded search found its definition and nonunique centers in https://dl.acm.org/doi/pdf/10.1145/1570256.1570275. That prior art limits the originality claim. The proposed contribution is a specific physical observation workflow and implementation, not new distance mathematics, proven commercial uniqueness, patentability or freedom to operate.

The acquisition engine, startup, register definitions, serial driver, passive carrier generator, transport shell and platform regression tests reuse jayis1's Cover Radius at immutable commit 8b0af5d1d2fbbac49ab8bbec51d4886fdae7cbea. tools/import_platform.py records the source list and refuses destination overwrites. It records a one-time import, not a normal build procedure that recreates later specialization edits. This folder adds its own center analyzer, CZ1 protocol interpretation, center census, worst-case explanations and independent ball-intersection tests. Reused working code contributes to the firmware size and is not disguised as newly authored algorithmic complexity.

## Hardware specification

The mandatory controller assembly is ST NUCLEO-F401RE, MB1136 family, with an STM32F401RET6 Cortex-M4 MCU, 512 KiB flash and 96 KiB SRAM. Firmware establishes the nominal 16 MHz internal HSI clock and samples on newly observed one-millisecond SysTick values. USART2 sends at 115200 baud, eight data bits, no parity and one stop bit. ST-LINK provides programming and the USB virtual COM connection. The processor, power regulation, reset network, MCU decoupling and USB circuitry are on this separately purchased board, not the custom PCB.

The custom carrier is an 80 by 70 mm two-layer board, nominally 1.6 mm FR-4. It connects through a short insulated harness; it is not a mechanically mating Arduino shield. Four channels each have a 10 kilohm pull-up from their sense node to regulated 3.3 V and a 1 kilohm resistor between that node and a voltage-free contact. The other contact terminal goes to common ground. Closed reads electrical low and becomes logical one. Internal MCU pull resistors are disabled. The device has no battery, charger, radio, FPGA, local display, storage card or actuator.

The carrier BOM comprises fourteen components: R1/R3/R5/R7 are 10 kilohm resistors; R2/R4/R6/R8 are 1 kilohm resistors; J1/J3/J4/J5/J6 are two-position headers; J2 is a four-position header. Resistors use DIN0207 axial bodies with 7.62 mm lead spacing, preferably one-percent tolerance. Headers use 2.54 mm vertical through-hole footprints. kicad/connectivity.json gives exact references, values, library footprint identities and pin nets. The complete instrument also requires the Nucleo, its USB cable, four external position switches, insulated leads, strain relief and an insulating enclosure.

Omron D2F-01L low-level lever microswitches are candidate witnesses, subject to supplier ratings and physical commissioning. Reed contacts are possible with captive magnets, but their hysteresis and sensitivity need evaluation. No procurement lot, current stock, price or switch life has been qualified. The four contacts should sense four independent binary fixture positions, not four redundant votes about one position. All four have the same semantic role; there is no special trigger or authorization channel.

## Architecture and connector map

    Four captive positioning tabs, A / B / C / D
                    |
    J3..J6: pin 1 contact signal, pin 2 ground
                    |
       Four 1k series / 10k pull-up channels
                    |
       J2 harness to PA0 / PA1 / PA4 / PB0
                    |
       Whole-word 100 ms qualification
                    |
       Volatile observed-set bitmask H
                    |
       Minimize maximum Hamming distance
                    |
    Budget / tied centers / diameter / observed centers
                    |
       CZ1 + CRC via USART2 PA2 AF7
                    |
          ST-LINK USB virtual COM
                    |
    Linux Tk: census / witnesses / acquisition limits
                    |
          Strict replay and private CSV

J1 pin one connects to Nucleo CN6 pin four, regulated 3V3. J1 pin two connects to CN6 pin six, ground. J2 pins one through four connect to CN8 pins one through four: A0/PA0, A1/PA1, A2/PA4 and A3/PB0. J3 through J6 carry POSITION_A through POSITION_D, respectively. Their pin one is signal and pin two is ground. USART2 transmission uses PA2 alternate function AF7 to the ST-LINK VCP. Three inputs share one GPIOA read, followed by a GPIOB read; the inputs are not sampled simultaneously at high speed.

The external-board reference is ST UM1724: https://www.st.com/resource/en/user_manual/um1724-stm32-nucleo64-boards-mb1136-stmicroelectronics.pdf. Check the actual board revision, header orientation and solder bridges before wiring. The shared platform specifies SB13/SB14 ON and SB62/SB63 OFF for the normal VCP path. Register definitions follow STM32F401 RM0368; startup conventions follow Cortex-M4 PM0214. These references do not replace unpowered continuity checks on a real harness.

## Power, enclosure and safety boundary

Nominal closed-channel current is 3.3 V divided by 11 kilohms: 0.30 mA. The sense node is approximately 0.30 V when closed. Four closed channels consume 1.20 mA and 3.96 mW from the regulated rail. These ideal calculations exclude tolerances, contact resistance and supply variation. The Nucleo and its debugger dominate total USB power and must be measured on the assembled instrument. No battery-life or total-current measurement is claimed. Low excitation may be insufficient to wet oxidized contacts.

The carrier is intended only for disconnected, voltage-free switches on a dry indoor bench. USB ground is common to all contacts. There is no galvanic isolation, certified ESD protection, reverse-polarity protection or surge suppression. The series resistors do not make powered circuits safe. Never connect mains, vehicle wiring, powered logic outputs or switches still attached to operating machinery. Power down before rewiring. Open wires resemble open contacts; shorts resemble closures; software cannot distinguish those faults without independent checks.

Use insulating edge supports because the carrier has no mounting holes. Do not drill through reviewed copper. Provide strain relief independently of solder joints and leave access to USB and reset. Enclosure dimensions must accommodate the external Nucleo, connector heights and wire bends, not just the carrier outline. The teaching panel should have captive, hand-operated parts with no hazardous stored energy. Switch force must not materially alter the position being studied. Photograph the A/B/C/D conventions so exported binary words remain interpretable.

## Firmware organization and acquisition decisions

Firmware is freestanding C11 with main.c, startup.c, linker.ld, board.h, registers.h and separate clock, board and serial drivers. It uses no heap, vendor SDK or operating system. engine.c maintains observations and counter invariants. analysis.c computes the minimax summaries. wire.c serializes the bounded snapshot and CRC. The Makefile builds an actual Cortex-M4 executable and binary using GNU Arm tools. Host builds supplement that target build rather than standing in for it.

The first sample establishes a raw endpoint without stability credit. A whole word qualifies after one hundred consecutive unchanged acquired one-millisecond intervals. That endpoint adds a visit and retains the word. Continued stability earns qualified duration but not more visits. Any raw change restarts the entire window, including a disturbance too brief to qualify another word. The qualification endpoint does not retroactively label the preceding window as settled. Joint qualification avoids assembling a word from independently filtered channels that were never simultaneously stable.

A missing sample increments gap and missed-tick diagnostics, restarts qualification and preserves historical observations. Unknown intervals do not earn settled dwell. Counter updates are transactional, so exhaustion cannot publish half an observation admission. Fault codes are zero normal, one configuration error, two watchdog setup failure, three invalid input and four counter exhaustion. The first terminal cause wins; acquisition evidence freezes while timestamp and transmission-error diagnostics can continue. Reset or power loss erases volatile history.

Clock-start waits have bounded iteration budgets before SysTick exists. Watchdog setup uses bounded elapsed-time waits after ticks start. Clock failure stops before interface initialization rather than transmitting with an unknown clock. Serial transmission is nonblocking, rejects an additional pending frame and abandons a timed-out frame. Analysis is cached by retained history and requires at most sixteen candidate-by-sixteen-observation comparisons. Actual sample jitter, oscillator error and foreground execution time remain unmeasured. Missed ticks are reported, not silently counted as continuous observation.

## Exact center contract

The numeric word is A + 2*B + 4*C + 8*D. Display columns use A B C D order; word three is 1 1 0 0. History H is a sixteen-bit set: bit w means word w qualified. For nonempty H, the eccentricity of candidate c is the maximum population count of c XOR h over h in H. The budget is the minimum eccentricity across all sixteen candidates. The centers mask contains every minimizer, without a numeric tie break that would hide equally good alternatives.

The diameter is the maximum Hamming distance between any two observed words. It supplies context: the budget is at least half the diameter rounded upward and at most the diameter. It is not necessarily equal to either bound. The observed_centers mask is centers AND H. If that mask is empty, the unrestricted optimum has not been demonstrated. A demonstrated candidate can still be inspected and may have a larger worst distance; a blank observed-centers mask must never be displayed as evidence that no observed configurations exist.

Empty history returns budget five and three zero fields. Five is an undefined sentinel, not a five-bit distance. A singleton has budget zero, diameter zero and exactly its own word as the center. A complete history has budget four, diameter four, and all sixteen words in both center masks. A low budget therefore does not mean broad test coverage. It can mean the investigation has only one example. Conversely a high budget can result from more comprehensive evidence, not worsening hardware.

Adding observations cannot decrease the budget or diameter. If the budget stays fixed, the center set can only shrink. When the budget rises, new candidates may become tied centers, so center-mask containment is not generally monotonic. Repeated visits do not weight an observation more heavily. The inspector lists all farthest observed witnesses for a chosen candidate in ascending numeric order, then names differing channels. Those witnesses certify that candidate's worst distance, not its physical feasibility. No chronological route or order of bit changes is inferred.

The what-if preview adds the selected word only to a temporary mathematical set and shows the resulting budget and diameter. It never writes evidence or changes the MCU. The separate inherited suggestion field names the nearest unobserved word to the current raw reading, with numeric tie break. It is explicitly not a center recommendation. Hamming distance counts differing endpoints, not hand motions, elapsed time, reachable paths or mechanical effort. A route may require extra intermediate changes, so even the word “budget” is a model term, not a guaranteed operation count.

## Protocol and companion application

Records are ASCII CZ1 followed by twenty comma-separated unsigned decimal fields, an asterisk, four uppercase hexadecimal CRC digits and LF. CRC-16/CCITT-FALSE uses polynomial 0x1021 and initial value 0xFFFF over the body before the asterisk. Decimal fields have no sign or leading zeros except zero itself. CRC detects accidental corruption, not malicious fabrication. There is no authentication or encryption, and the firmware does not enable its UART receiver or accept commands.

Field order is now, samples, gaps, missed, tx_errors, raw, hold, credited, seeded, fault, visits, settings, coverage, qualified_ms, unknown_ms, suggestion, budget, centers, diameter, observed_centers. Cumulative counters use unsigned 32-bit quantities. Settings and masks fit sixteen bits. Budget is zero through four or sentinel five; diameter is zero through four. Coverage retains the six pairwise projection tables as an acquisition cross-check. Suggestion is zero through fifteen, or sixteen when all words have been observed. The app recomputes summaries rather than trusting a CRC-correct claim.

The Linux companion uses standard-library Tkinter and POSIX serial facilities. Center census shows sixteen candidates with observed membership, worst distance and center membership. Worst-case witnesses / what-if provides the target selector, tied observations, differing contacts and temporary preview. Acquisition / limits displays raw diagnostics and interpretation warnings. Connect, Disconnect, Replay and Export CSV are implemented actions. There are no third-party Python application dependencies; the operating system must supply Tk and Xvfb for headless GUI tests.

The decoder bounds individual frames to 1024 bytes and read chunks to 65536 bytes. It checks schema, ranges, checksums, qualification accounting, monotonic evidence and exact attribution for adjacent acquired snapshots. Sparse transition checks are necessary bounds, not reconstruction of hidden history. Live operation detects serial hangup, stale acquisition and device/host progress mismatch. Reconnect clears previous evidence only after a new port opens successfully; failed opens retain the previous session. Without persistent boot identity some resets remain indistinguishable, so distinct experiments require deliberate target reset and separately identified fixture notes.

Replay requires a regular file no larger than two MiB, at least one accepted snapshot and complete final framing. FIFOs, empty recordings, oversized inputs and truncated tails are rejected. Live parsing can discard and count initial fragments and resynchronize on a full CZ1 marker. The app retains the latest two thousand accepted snapshots and separately counts lifetime rows. CSV creates a new file exclusively with private permissions; existing files are not overwritten. Author, provenance, connection state, warnings, parser diagnostics and progress age accompany exported data.

## Reproduction and commissioning

From the repository root:

    make -C center-budget/firmware clean all test fixture
    xvfb-run -a /usr/bin/python3 -m unittest discover -s center-budget/tests -p test_app.py -v
    /usr/bin/python3 center-budget/tools/check_hardware.py
    /usr/bin/python3 center-budget/app/main.py --replay center-budget/firmware/build/demo.cz1

The C tests independently expand graph balls around each observation and intersect them, comparing every retained history with the production analyzer. Every single-word extension of each nonempty history checks monotonic budget and diameter, and fixed-budget center containment. Python tests compare all histories with C, independently count differing string positions for witness explanations and exercise real encoder records. GUI tests run a real Tk event loop with pseudo-terminal transport, not physical USB hardware. The fixture is synthetic and holds words zero, one, three, two, fifteen and eight independently.

KiCad sources include native schematic, PCB and project files, a local symbol library and a connectivity manifest. The generator uses installed KiCad Python bindings and footprint libraries. The checker runs native ERC and DRC, exports a fresh XML netlist and compares reference/pin/net mappings, values and full footprint identities with the PCB and manifest. Passive-only ERC does not validate the external regulator, solder bridges or actual harness. Build products and local editor preferences are ignored.

Before physical use, inspect soldering, resistor values, copper, connector numbering and harness continuity with power removed. Measure supply and open/closed sense voltages under current-limited conditions. Verify every A/B/C/D bit with independent switches before attaching a mechanism. Test chatter, cable removal, reconnect and explicit reset while keeping a handwritten record. Measure sample timing and telemetry behavior with suitable equipment. Only then attach the switches to a detached, low-energy demonstrator and compare repeated sessions with video or a manual checklist. No passing software test establishes contact placement, safe motion, calibrated timing or useful staging behavior.
