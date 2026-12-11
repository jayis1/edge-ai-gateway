# Probe Partition — adaptive inspection checklist workbench

Author and creator: jayis1

Copyright (c) 2026 jayis1. Original source, design and documentation are MIT licensed; see LICENSE. Purchased components and installed footprint geometry retain their upstream specifications and licenses. Revision A is an unbuilt engineering prototype. The custom PCB is a passive contact carrier for an external NUCLEO-F401RE, not a standalone processor board. Fabrication, flashing, electrical bring-up, mechanical integration and field usefulness are not established by software or CAD tests.

## Purpose and practical value

Probe Partition helps designers of small hand-operated mechanisms write shorter, explainable inspection checklists. Four voltage-free contacts record stable positions A, B, C and D while an operator explores a fixture. The device keeps a catalogue of the distinct observed configurations. For that catalogue, it computes the smallest worst-case number of sequential yes/no position checks needed to distinguish a configuration. It also computes every smallest fixed set of contacts that distinguishes the same catalogue without branching on earlier answers.

The distinction matters when inspecting one feature exposes which other feature is informative. A branching checklist can inspect A first, then inspect B for one answer and C for the other. A fixed checklist must include every needed feature in advance. Probe Partition makes that difference visible rather than merely showing a large truth table or declaring that some sensor is redundant. Each known configuration has a concrete path showing the question, answer and remaining candidates at each step. Alternative equally good first questions are retained rather than hidden behind one arbitrary winner.

A workshop might use the device while designing an educational linkage with several stable lever settings, a model assembly whose visible flags encode variants, or a low-energy puzzle mechanism with mechanically inaccessible viewing angles. The contacts gather the complete catalogue during development; the calculated checklist is a candidate for later manual inspection. This revision does not automatically administer an inspection of an unknown object. It explains paths for selected, previously recorded words and previews how an additional word would change the design. It does not remove sensors, identify physical parts or control the fixture.

The intended audience is mechanical-computing educators, exhibit developers, assembly-instruction designers and makers comparing inspection procedures. Practical value remains a hypothesis: a pilot should compare completion time, transcription mistakes and operator comprehension against a paper truth table. Reading fewer binary positions does not necessarily take less time. One difficult-to-see switch can cost more effort than several obvious ones; all questions have equal cost in this revision. Do not deploy the proposed checklist for safety, authentication, machine release, medical assessment or production acceptance.

## Originality and comparison

The repository was synchronized and device directories were listed before selecting the concept. Searches of existing README content for adaptive queries and decision trees found generic classifiers but no matching contact-catalogue checklist planner. The closest Mask Key measurement contract was read in detail. Mask Key asks which subset of three control contacts can explain a separate binary response, retaining counterexamples. Probe Partition has no privileged output channel: it distinguishes entire observed four-contact configurations and permits the next inspected coordinate to depend on a preceding answer. Its fixed-list result identifies whole words rather than predicting one response.

Center Budget uses the same acquisition platform but minimizes worst-case Hamming distance from a staging configuration to observed endpoints. Probe Partition minimizes the depth of a binary question tree. These objectives are different: no proposed staging word or movement route appears in the checklist. Label Veil compares human answers against concealed tactile classes, whereas this device plans questions from a fully observed catalogue and makes no measurement of human classification accuracy.

Decision-tree optimization, coordinate projections and test selection are established subjects. This project claims a differentiated repository workflow and integration, not new mathematics, worldwide product absence, patentability or freedom to operate. A logic analyzer with a script could implement equivalent analysis. The carrier, low-level drivers, qualification engine and serial infrastructure are explicitly reused from jayis1's Center Budget at commit d857d7092263993071cd00e08cc5c2bbf8d9f609. The import tool records that provenance. The new contributions are the adaptive-versus-fixed objective, exact analysis, inspection explanations, interface specialization and exhaustive checks.

## Hardware specification and assembly boundary

The processor assembly is ST NUCLEO-F401RE MB1136 with an STM32F401RET6 Cortex-M4, 512 KiB flash and 96 KiB SRAM. Firmware explicitly establishes the nominal internal 16 MHz HSI clock instead of relying on a previously configured clock tree. A nominal one-millisecond SysTick provides acquisition endpoints. USART2 sends telemetry at 115200 baud, eight data bits, no parity and one stop bit through the Nucleo ST-LINK USB virtual COM connection. The USART receiver is disabled. There is no radio, network service, battery, charger, actuator or remotely writable configuration.

The custom carrier is an 80 by 70 mm two-layer board, nominally 1.6 mm FR-4. It has six through-hole headers and eight axial resistors, real routed copper, a closed board outline and silkscreen identifiers. It connects through cables; it is not an Arduino shield and does not mechanically mate to all Nucleo headers. Each channel uses a 10 kΩ pull-up to regulated 3.3 V and a 1 kΩ series resistor between the sense node and an external dry contact. Closing that contact pulls the external signal to common ground.

Use low-current-rated maintained switches or reed contacts disconnected from every other circuit. Omron D2F-01L is a possible low-level lever-switch candidate, not an experimentally qualified part recommendation. Four contacts should describe four explicitly named fixture positions. Record their meaning beside the fixture and do not silently change the wiring or interpretation during a catalogue session. Contact force, hysteresis and mounting compliance can disturb a light mechanism; the device cannot infer that the fixture would behave identically without its witnesses.

The design includes no fabrication-ready universal mechanical bracket. Mount the carrier in an insulating enclosure with strain relief and USB access. There are no mounting holes: use insulating edge supports or make a reviewed layout revision before drilling. The complete tabletop assembly includes the external development board and an application-specific fixture, so the carrier dimensions are not an enclosure-size claim. Avoid loose metal parts, conductive dust, moisture, pinch points and exposed energized machinery.

## Architecture and pin map

    Four disconnected maintained contacts A / B / C / D
                             |
                       J3 / J4 / J5 / J6
                             |
                   10k pull-up + 1k series
                             |
                 J2 sense outputs, J1 3V3/GND
                             |
                    external NUCLEO-F401RE
                 PA0 / PA1 / PA4 / PB0 inputs
                             |
              whole-word 100 ms qualification
                             |
                 retained 16-word catalogue
                             |
          adaptive tree depth + fixed projection search
                             |
                  QP1 snapshots + CRC over TX
                             |
                 ST-LINK USB virtual serial
                             |
              Linux Tk catalogue / paths / export

J1 pin 1 connects to Nucleo CN6 pin 4, regulated 3V3. J1 pin 2 connects to CN6 pin 6, ground. J2 pins 1 through 4 connect respectively to CN8 pins 1 through 4: PA0/A0, PA1/A1, PA4/A2 and PB0/A3. Despite their analog header labels these pins are configured as digital inputs. J3 is POSITION_A, J4 POSITION_B, J5 POSITION_C and J6 POSITION_D. Every contact connector has signal on pin 1 and ground on pin 2. None is a powered sensor port.

The logical word is A + 2B + 4C + 8D, with one meaning closed. Electrical levels are active low; the board driver performs the inversion. Display order A B C D is named-coordinate order, not most-significant-bit-first binary notation. Word one means A closed and B, C, D open. A catalogue is a sixteen-bit bitmap: bit w means word w has qualified at least once. This bitmap is different from the four-bit word and different again from a coordinate-selection mask.

USART2 TX uses PA2 alternate function AF7. Inspect the purchased MB1136 revision and its virtual-COM solder bridges, especially SB13/SB14 and SB62/SB63, before wiring or programming. ST UM1724 specifies Nucleo connectors and bridges; RM0368 documents the MCU peripheral registers, and PM0214 documents Cortex-M4 exceptions and SysTick. The source inherits the existing platform mapping; automated validation does not constitute a fresh manufacturer-document audit or electrical measurement of a particular purchased board.

## BOM, power and electrical limits

R1, R3, R5 and R7 are 10 kΩ one-percent axial resistors. R2, R4, R6 and R8 are 1 kΩ one-percent axial resistors. All use DIN0207 footprints with 7.62 mm lead spacing. J1 and J3 through J6 are two-position 2.54 mm vertical headers; J2 is a four-position header of the same pitch. External items are the NUCLEO-F401RE, compatible USB cable, four disconnected contacts, insulated short leads and an insulating enclosure. The connectivity manifest describes the carrier components, not every mechanical item required for a finished fixture.

At nominal values, a closed channel draws 3.3 V divided by 11 kΩ, or 0.30 mA, and its sense voltage is approximately 0.30 V. Four closed channels draw approximately 1.20 mA and 3.96 mW from the regulated rail. These are resistor-network calculations, not measured system power. The development board and debugger dominate USB consumption. Verify assembled input levels against the actual MCU limits and measure supply current before use. Low excitation may fail to wet oxidized contacts designed for higher currents.

All grounds are shared with USB. The series resistors are not isolation, a safety barrier or sufficient external-voltage protection. The carrier has no reverse-polarity device, transient suppression or galvanic isolation. Never connect mains, powered outputs, battery-backed switch circuits, machine interlocks or contacts still attached to another controller. Assemble with power removed, check resistance between supply rails, verify pin-one orientation and power only from the Nucleo's regulated 3.3 V output. This is a dry indoor, low-energy bench instrument.

## Firmware evidence model

Firmware is freestanding C11 with real reset vectors, linker script, board initialization, GPIO acquisition, bounded UART transmission and watchdog handling. There is no vendor SDK, heap, filesystem, RTOS or dependency download. The linker maps the selected MCU's flash and SRAM and reserves stack headroom. The clock driver first returns to the expected HSI arrangement; a failed clock establishment stops execution rather than emitting misleadingly timed telemetry. Startup configuration or watchdog initialization failures enter a terminal diagnostic state.

The first acquired endpoint establishes the raw word without earning a visit. One hundred consecutive unchanged one-millisecond intervals qualify that word: an initial endpoint plus one hundred subsequent samples are required. The qualification endpoint records one visit and adds the word to the catalogue. Holding longer accumulates qualified interval time without repeated visits. Returning after a fresh qualification can add a visit but never duplicate a catalogue member. Even a brief raw disturbance that does not itself qualify restarts the entire window.

If acquisition misses ticks, the engine increments gap and missed-tick diagnostics, clears current qualification and requires a new complete window. Historical catalogue entries remain. Missing time is not interpolated into stable time. Every endpoint after initial seeding belongs to unknown time, qualified time or a gap endpoint. Multi-counter updates are transactional, so exhaustion cannot publish half an observation. A terminal fault preserves prior evidence; wall timestamps and transmission-error diagnostics can continue while acquisition-derived quantities remain frozen.

Stable means stable under this sampling and qualification convention, not physically settled or correctly assembled. Chatter on any coordinate prevents whole-word qualification. This is appropriate for a catalogue but not for independent switch timing measurements. Intermediate physical positions held long enough can enter the catalogue even if the operator did not intend them as usable configurations. They cannot be removed individually: export, reset and start a deliberately separate session when the fixture or experimental definition changes.

## Adaptive and fixed analysis

For a nonempty candidate set S, a singleton needs zero questions relative to that catalogue. Otherwise consider every coordinate that splits S into nonempty zero and one subsets. Its cost is one plus the larger optimal depth of those two subsets. The minimum cost is the adaptive depth. All coordinates attaining that minimum are reported as eligible first questions. Recursion terminates because each question fixes one previously varying coordinate, and neither branch can repeat that coordinate as an informative question. Maximum depth is four.

For fixed lists, enumerate all sixteen coordinate masks. Project every observed word onto the selected coordinates and reject a mask if any two observed words collide. Of the injective masks, retain every one with minimum population count. Adaptive depth cannot exceed fixed width, because a fixed list can also be asked sequentially. The empty history is explicitly undefined: depth is encoded as five and the other summary fields are zero. A singleton has depth zero, no first questions, fixed width zero and fixed-mask bitmap one, representing the empty coordinate list.

A concrete example is the catalogue {0, 1, 3, 4}. Ask A first. If A is zero, the remaining candidates are {0, 4}, so ask C. If A is one, the remaining candidates are {1, 3}, so ask B. Every path uses two questions. Any fixed list must include A to distinguish 0 from 1, B to distinguish 1 from 3, and C to distinguish 0 from 4, so fixed width is three. D is uninformative. This example demonstrates actual branching rather than merely changing the order of one fixed list.

Canonical displayed paths break optimal ties by the lowest coordinate index at each node. A known target is followed through the resulting tree, with the remaining candidate bitmap displayed after each answer. An unobserved target receives no assigned identification path. The preview may add that target to a hypothetical catalogue and recompute depths, but never changes acquired evidence. The nearest unobserved-word suggestion is separate exploration guidance using Hamming distance and numeric ties; it is not the next inspection question and never authorizes forcing a mechanism.

Uniqueness is only within the retained catalogue. A future configuration can share the same answers as an existing leaf, especially when a path stops before reading all coordinates. A singleton catalogue requiring zero questions is the clearest warning: it says nothing about whether an unknown object belongs to that catalogue. This revision does not prove catalogue completeness, prevent aliasing, model sensor faults, assign probabilities, optimize expected effort or certify physical identity.

## Protocol and companion application

Each QP1 record contains twenty unsigned decimal fields in this order: now, samples, gaps, missed, tx_errors, raw, hold, credited, seeded, fault, visits, settings, coverage, qualified_ms, unknown_ms, suggestion, depth, probes, fixed_width and fixed_masks. The prefix and comma-separated body end with an asterisk, four uppercase hexadecimal CRC digits and newline. CRC-16/CCITT-FALSE covers the body including QP1, with polynomial 0x1021 and initial value 65535. CRC detects accidental corruption, not authenticity.

The probes field uses bits zero through three for A through D. The fixed_masks field uses bit m for coordinate mask m; it is not a bitmap of observed words despite having the same width. Coverage is the inherited six-pair projection bitmap and is validated as an acquisition cross-check, not the optimization target. Suggestion sixteen means every word has been seen. Fault codes are zero none, one input configuration, two watchdog initialization, three invalid raw input and four counter exhaustion. Incompatible policies require a new protocol marker.

The appropriate companion is a Linux Python 3/Tk desktop application, avoiding mobile USB permissions and unnecessary network dependencies. Its catalogue screen shows every word, observed membership, canonical path length and check sequence. The inspector explains one target's successive candidate sets and a nonmutating additional-observation preview. Acquisition details show raw telemetry, minimum fixed masks and interpretation limits. Connection, disconnect, replay and private CSV export are implemented controls, not mock screens.

The parser verifies frame limits, marker, CRC, integer ranges, recomputed summaries, interval conservation and monotonic evidence. Sparse transition checks are necessary bounds, not reconstruction of every hidden sample. Contradictory duplicates, rollback or disappearing history latch an error. Repeated timestamps do not establish progress. Live acquisition must advance within two seconds; cumulative host/device timing disagreement beyond a fixed one-second allowance requires reconnecting. Internal oscillator drift can trigger conservative disconnection in long sessions. Without persistent boot identity some resets remain indistinguishable from plausible forward traffic.

Replay accepts bounded regular files, rejects FIFOs and devices, and rejects incomplete tails. It is explicitly historical rather than live. Only the latest two thousand accepted snapshots are retained in the app, while cumulative MCU fields still describe earlier observations. CSV export creates a new owner-only file and refuses overwriting an existing path. It includes author, provenance, connection status, warnings, parser diagnostics, freshness age and retained rows. Reconnecting clears the displayed session only after a new port opens successfully; disconnecting preserves existing evidence.

## Reproduction and validation

From the repository root, build and test with:

    make -C probe-partition/firmware clean all test fixture
    xvfb-run -a /usr/bin/python3 -m unittest discover -s probe-partition/tests -p test_app.py -v
    /usr/bin/python3 probe-partition/tools/check_hardware.py
    /usr/bin/python3 -m compileall -q probe-partition/app probe-partition/tests probe-partition/tools

Launch the desktop with:

    /usr/bin/python3 probe-partition/app/main.py

For a synthetic replay, use --replay probe-partition/firmware/build/demo.qp1. The fixture is generated by the actual C encoder from synthetic contact histories, not a physical recording. Target flashing is a separate deliberate action through the Makefile's flash target and OpenOCD; automated validation does not flash any connected hardware. Check the exact target identity before programming.

The source generator requires KiCad 9 Python bindings and the installed standard footprints. The delivered native schematic, board and project open without regeneration. The checker runs schematic ERC and PCB DRC with violation exit status, exports a fresh XML netlist, and compares every reference, pin, net, value and footprint against the PCB and manifest. Passive-carrier ERC does not validate the external Nucleo regulator, harness or switches. Do not describe a clean CAD check as proven electrical safety or manufacturability of an assembled product.

Before first use, inspect assembly, measure open and closed voltages, exercise each named channel, compare qualification against an independent timer and investigate every acquisition gap. Measure analyzer timing on target and confirm that telemetry generation does not cause unacceptable sample loss. Validate the example catalogue by hand, then introduce an unseen word and check that the inspection plan changes. Evaluate mechanical contact disturbance and user comprehension. VALIDATION.md separates executed software/CAD checks from these outstanding physical gates. All original files and repository publication credit jayis1.
