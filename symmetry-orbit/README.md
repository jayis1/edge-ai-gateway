# Symmetry Orbit — empirical label-exchange workbench

Author and creator: jayis1

Copyright (c) 2026 jayis1. Original source code, documentation and authored electrical symbols are MIT licensed; see LICENSE. Installed KiCad footprint geometry retains its upstream licensing. Revision A is an unbuilt engineering prototype, not a fabrication release or safety instrument. Target builds, synthetic software tests and electrical CAD checks are documented in VALIDATION.md. Physical construction, programming, timing and experimental usefulness remain unverified.

## Purpose and practical value

Symmetry Orbit helps a maker investigate a specific question about a small mechanical demonstrator: which exchanges of four position labels preserve the complete set of configurations actually observed? Four independent voltage-free contacts witness positions A, B, C and D. The recorder retains every whole word that survives a stable qualification window. It tests all twenty-four permutations of the position labels, shows which preserve that retained set, and supplies concrete observed-to-missing counterpart witnesses for the others.

This is useful when visually similar parts appear interchangeable but a mechanism's recorded behavior treats them differently. A puzzle designer may put four sliding tabs around a frame and expect exchanging two tab labels to leave the resting configurations unchanged. Instead of trusting the apparent geometric symmetry, the builder can explore the freely reachable states and inspect the evidence. A failed exchange gives a specific observed word whose renamed counterpart has not been recorded. That is a useful next question for a bench experiment, not an instruction to force the mechanism into that position.

The proposed product combines direct physical acquisition, a bounded mathematical model, and a local explanation interface. A conventional binary display tells the operator what is closed now. This workbench explains how the accumulated observations behave under relabeling, without silently treating unobserved states as impossible. Photographs and notes remain necessary: four switch values cannot describe friction, approach direction, hidden latches, forces or the identity of a removable part.

Target users include mechanical-computing educators, puzzle prototype builders, museum workshop designers and makers comparing interchangeable-looking linkage elements. A classroom can demonstrate that symmetry of an observation set is different from symmetry of a drawing. A workshop can compare two independently recorded revisions after changing a constraint. Neither use is validated by a software test alone; usability and repeatability must be evaluated on an assembled fixture.

## Originality and comparison with existing devices

The configured repository was pulled on its main branch, existing directories and README titles were inventoried, and nearby measurement contracts were inspected. An interrupted, unpublished Symmetry Orbit implementation was recovered rather than introducing a duplicate directory. Projection Depth asks how many positions must be considered together for local pattern tables to reproduce a retained relation. Code Margin measures minimum word separation and single-contact ambiguity. Step Islands constructs one-bit adjacency and candidate paths. Symmetry Orbit instead studies equality of the whole retained set under label permutations, and explains missing exchange counterparts. It neither evaluates error correction nor claims to observe motion along graph edges.

Permutation symmetry is established mathematics and established electronic-design practice. A bounded prior-art search found “Symmetry Detection for Large Boolean Functions using Circuit Representation, Simulation, and Satisfiability,” available at https://people.eecs.berkeley.edu/~alanmi/publications/2006/dac06_sym.pdf, and “A universal symmetry detection algorithm,” https://link.springer.com/article/10.1186/s40064-015-1156-7. The contribution proposed here is the contact-acquisition workflow and evidence-preserving explanation instrument, not discovery of symmetry detection. Worldwide novelty, patentability, freedom to operate and absence of comparable products have not been established.

A worksheet can do the same analysis for a short predetermined list. A logic analyzer with a script is more suitable for fast electrical signals. A camera captures far more physical context. The case for this particular device is transparent, slow, four-position exploration with immediate explanations and no cloud service. The resistor carrier and MCU platform are deliberately reused; they are not presented as a novel circuit topology.

## Hardware specifications

The controller is a separately purchased ST NUCLEO-F401RE, MB1136 family, containing an STM32F401RET6 Cortex-M4, 512 KiB flash and 96 KiB SRAM. Firmware establishes the nominal internal 16 MHz HSI clock and observes newly available millisecond ticks. USART2 sends 115200-baud, eight-bit, no-parity, one-stop-bit telemetry through the board's ST-LINK USB virtual COM bridge. There is no radio, network server, battery, charger, actuator, command receiver or persistent experiment storage.

The supplied custom PCB is an 80 by 70 mm passive carrier with two copper layers and nominal 1.6 mm FR-4 thickness. It connects through insulated wires rather than mechanically mating as a shield. Six through-hole headers and eight axial resistors create four independent contact channels. Each channel has a 10 kilohm pull-up from its sense node to regulated 3.3 V and a 1 kilohm resistor between that sense node and its external contact. The contact closes to shared ground. All regulation, processor decoupling, reset, programming/debug access and USB bridging reside on the required purchased Nucleo assembly.

Suitable sensors are low-level lever switches or reed contacts rated for the actual excitation current. Their mechanical actuation force, hysteresis, repeatability, overtravel and minimum wetting current must be checked for the chosen fixture. A power switch is not necessarily reliable at low current. These are binary position witnesses, not calibrated displacement or force transducers. An unplugged contact can look open; the circuit does not detect every broken wire or distinguish wiring failure from mechanism state.

## Architecture and shared wiring contract

    Detached low-energy hand-operated mechanism
        | four independent voltage-free position contacts
        v
    J3 A / J4 B / J5 C / J6 D: signal and ground
        | one 1k series resistor and 10k pull-up per channel
        v
    J2 four sense nodes --> NUCLEO-F401RE GPIO inputs
        | stable whole-word qualification and acquisition diagnostics
        v
    Retained sixteen-word set H in volatile RAM
        | all 24 source-to-destination label permutations
        v
    Preserving permutations + missing counterparts + witnesses
        | SY1 / CRC-16 / USART2 TX / ST-LINK USB
        v
    Linux desktop app: symmetry table, exchange inspector, limits
        | strict replay and private CSV export
        v
    Operator's experimental notebook

The following mapping is the same in board.h, the GPIO driver, the carrier net manifest and the application interpretation:

| Carrier connection | Nucleo connection | Electrical meaning |
| --- | --- | --- |
| J1 pin 1, VCC | CN6 pin 4, 3V3 | Regulated supply from Nucleo only |
| J1 pin 2, GND | CN6 pin 6, GND | Shared USB-referenced ground |
| J2 pin 1, SENSE0 | CN8 pin 1, A0, PA0 | Position A |
| J2 pin 2, SENSE1 | CN8 pin 2, A1, PA1 | Position B |
| J2 pin 3, SENSE2 | CN8 pin 3, A2, PA4 | Position C |
| J2 pin 4, SENSE3 | CN8 pin 4, A3, PB0 | Position D |
| J3 through J6 pin 1 | Corresponding detached switch | POSITION_A through POSITION_D |
| J3 through J6 pin 2 | Other terminal of that switch | GND |

Closed contact means low voltage, inverted by the driver to logical one. The numeric word is A + 2*B + 4*C + 8*D. The app displays named coordinates in A B C D order; do not confuse that with a conventional most-significant-bit-first binary string. USART2 transmit is PA2 alternate function AF7. The receiver is disabled in firmware, even though the development board has an RX bridge path.

ST UM1724 Rev 17, Table 16, confirms CN6 and CN8 mappings; section 7.10 describes virtual COM routing with SB13 and SB14 ON and SB62 and SB63 OFF. The manufacturer manual was retrieved and inspected during verification: https://www.st.com/resource/en/user_manual/um1724-stm32-nucleo64-boards-mb1136-stmicroelectronics.pdf. Check the actual purchased board revision and solder bridges rather than assuming it is unmodified. Register definitions refer to ST RM0368; startup conventions refer to PM0214. This is a reset-started firmware image, not a general bootloader handoff implementation.

## Parts, power and construction constraints

R1, R3, R5 and R7 are 10 kilohm pull-ups. R2, R4, R6 and R8 are 1 kilohm series resistors. Use one-percent axial resistors compatible with DIN0207 footprints and 7.62 mm lead spacing. J1 and J3 through J6 use two-position 2.54 mm vertical headers; J2 uses four positions. The machine-readable BOM and connectivity contract is kicad/connectivity.json, including every reference, value, footprint and pin net. The full assembly additionally requires the Nucleo, a USB cable, four suitable contacts, insulated wiring, strain relief and an insulating enclosure. Current stock, exact supplier SKUs and delivered cost have not been verified.

Nominal closed-channel current is 0.30 mA, computed from 3.3 V across 11 kilohms. Four closed channels consume 1.20 mA and 3.96 mW from the regulated rail. The closed sense node is nominally 0.30 V. These are ideal resistor calculations, not measured operating values; tolerances, contact resistance and supply error require consideration. Total USB consumption is dominated by the development board and must be measured. There is no sleep mode or battery-life claim. No additional bypass capacitor is claimed on this passive board; supply quality depends on the external assembly and wiring.

Mount each contact on an independently adjustable insulated bracket, with labels and a photograph fixing the experimental meaning of A through D. Keep leads short and away from moving parts. Contact spring force should not appreciably change the mechanism being studied. The carrier has no mounting holes; use insulating edge supports rather than drilling into routed copper. No universal mechanical bracket or enclosure CAD is supplied because the geometry belongs to the selected demonstrator. An assembled mechanical fixture remains a required bring-up activity.

Only disconnected voltage-free contacts may be connected. The carrier has no galvanic isolation, qualified external-voltage protection or reverse-polarity protection; series resistors are not safety barriers. Never attach mains, powered logic outputs, vehicle wiring, powered machine interlocks or battery-backed sensors. Wire with all power removed and verify pin-one orientation and continuity. This instrument observes low-energy experiments and must not control or certify machinery.

## Firmware organization and qualification semantics

The firmware is freestanding C11 with main.c, startup vectors, a linker script, board.h, registers.h and real clock, GPIO and nonblocking serial drivers. engine.c maintains acquisition and retained evidence. analysis.c implements label permutation and whole-set comparison. wire.c formats bounded telemetry and CRC. The platform originated from jayis1's Projection Depth at commit e587989d6dd523b4be7610b2b58e115e6e3b810f; the import utility refuses existing destinations and is not part of the normal build. Device-specific analysis, protocol and application specialization are already present.

The first acquired endpoint earns no qualification credit. A whole four-bit word qualifies after one hundred unchanged consecutive one-millisecond intervals. At that endpoint, a visit is added and the corresponding retained-set bit is set. Continued stable samples earn qualified duration but not more visits. The qualification endpoint does not retroactively grant settled duration to its preceding interval. Any raw disturbance restarts qualification, including a brief disturbance that never qualifies as a retained word. A stable intermediate position is deliberately retained rather than guessed to be unintended.

A missed acquisition tick clears current qualification, increments gap and missed-tick diagnostics, and preserves earlier retained words. A new complete window is required after the gap. Every acquired endpoint after seeding is classified as an unknown interval, a qualified interval or a gap endpoint. No time inside a missed interval is invented as observed dwell. Multi-counter updates are transactional, so overflow cannot leave half a visit committed. Terminal faults preserve historical acquisition while allowing the status clock and transmit-error diagnostic to advance. Fault values are exclusive first causes: configuration 1, watchdog initialization 2, invalid input 3 and counter exhaustion 4.

The independent watchdog is fed only on new acquisition ticks. Clock initialization uses bounded iteration waits before SysTick exists; watchdog setup uses bounded millisecond waits. Serial service never busy-waits for a whole frame and abandons a pending transmission after its timeout. Those mechanisms do not establish hard real-time performance. All GPIO samples occur in the foreground, GPIOA and GPIOB are read separately, and the mathematical analysis runs during telemetry generation. Hardware measurements must determine actual sampling jitter and cross-port skew; detected missed ticks remain visible instead of earning false qualification.

Reset clears volatile evidence. There is no flash journal, boot counter, signed firmware update path or recovery of an interrupted experimental session. A brownout or watchdog restart therefore requires an operator-controlled new session. Some resets cannot be distinguished from apparently forward receive-only telemetry. This limitation is explicit in the companion and must not be hidden by calling reconnect an authenticated continuity check.

## Meaning of symmetry and exchange witnesses

Let H be the set of retained four-bit words. Each permutation p assigns a destination coordinate to each source coordinate. The image p(H) contains every retained word with its closed positions moved to those destinations; it never complements a bit. The permutation preserves the retained set exactly when p(H) equals H. Because each permutation is bijective, finding no image outside H is sufficient to establish equality for this finite model.

Permutation IDs are lexicographic tuples of destinations for A, B, C and D. Identity is zero. For example, ID 6 maps A to B, B to A, C to C and D to D. These are changes of labels in an analysis, not a physical wiring instruction. The inspector lists each observed source word, its image and whether that image was also observed. A missing image means missing evidence. It does not prove a forbidden position, a broken component, unequal forces or noninterchangeable manufactured parts.

The empty set is algebraically invariant under every permutation, but the instrument deliberately reports zero empirical symmetries and an undefined best ID of 24 when no word has qualified. A retained singleton containing word 1 permits six preserving permutations: A must stay fixed while B, C and D exchange. The set containing only words 0 and 15 permits all twenty-four permutations because both words are individually unchanged by every relabeling. A complete sixteen-word history also permits all twenty-four, for a very different reason. A high count therefore does not imply good experimental coverage.

The exchange_holes field is the union of missing images across all twenty-four permutations, not only the preserving subgroup. The best field selects the nonidentity permutation with the fewest missing images, breaking ties by ID. It may already preserve the set and does not necessarily exchange the particular parts the operator cares about. The general suggestion field chooses an unobserved word with minimum bit changes from the current raw word, breaking ties numerically; sentinel 16 means all words are recorded. It does not optimize reduction of symmetry uncertainty. Neither suggestion nor missing image is a motion command.

Adding observations can remove or restore apparent symmetry. Repeated visits do not change H, and unequal visitation frequencies do not enter the calculation. This is a set-based empirical analysis, not a probability test, causality inference or proof of geometric symmetry. Preserve contact placement, exploration procedure and operator notes alongside exported observations so differences between sessions can be interpreted honestly.

## Protocol and companion application

Each line starts with SY1 followed by twenty unsigned decimal fields in this order: now, samples, gaps, missed, tx_errors, raw, hold, credited, seeded, fault, visits, settings, coverage, qualified_ms, unknown_ms, suggestion, symmetries, symmetry_count, exchange_holes, best. A star, four uppercase hexadecimal CRC digits and newline end the frame. CRC-16 uses polynomial 0x1021 and initial value 0xffff over all bytes before the star. coverage duplicates settings for a consistency check. symmetries is a twenty-four-bit mask; exchange_holes is a sixteen-bit word-membership mask. Each periodic frame identifies its version, permitting late attachment without a one-shot boot packet.

The appropriate companion is a Linux desktop application using Python's standard-library Tk interface and POSIX serial facilities. It has functioning Label symmetries, Exchange witnesses and Acquisition / limits screens. The first lists all permutation mappings, preservation status, missing-image counts and words. The second explains a selected permutation. The third exposes raw telemetry and interpretation limits. Connection, disconnection, replay and export controls operate locally without network services or package installation hooks.

The parser verifies frame size, CRC, exact schema, decimal ranges, acquisition invariants and recomputed symmetry results. Session checks reject counter rollback, disappearing retained words, contradictory duplicates, impossible adjacent qualification and changing frozen evidence. Sparse checks are necessary bounds, not proofs of every unreported transition. CRC protects accidental integrity, not origin authentication; a malicious peer can fabricate plausible measurements. There is no actuator or remote command surface, but local files and serial peers still require distrust.

Live acquisition goes stale after two seconds without sample-count advancement. A fixed one-second device-versus-host elapsed-progress budget detects growing backlog or implausible clock progress. Oscillator error over long sessions can conservatively require reconnection. Duplicate rows do not refresh progress. Serial hangup and errors close the stream while preserving accepted evidence. Failed replacement opens also preserve the old session; successful reconnect starts a new companion session and flushes queued input, but does not reset MCU history.

Replay requires a regular file no larger than two MiB and rejects partial final frames, empty input and malformed evidence. Replay cannot replace an owned live port. CSV export creates a new file with private permissions and refuses overwriting an existing path. It records jayis1 authorship, provenance, connection state, warnings, parser diagnostics, accepted-row count and progress age. Only the latest two thousand accepted rows remain in memory; the total count makes truncation visible. Exports are bounded snapshots of history, not a guaranteed complete raw acquisition archive.

## Reproducible build and verification

Install ARM bare-metal GCC, host GCC, Python with Tk, Xvfb for headless GUI tests, and KiCad CLI plus its Python bindings. From the repository root run:

    make -C symmetry-orbit/firmware clean all test fixture
    xvfb-run -a /usr/bin/python3 -m unittest discover -s symmetry-orbit/tests -p 'test_app.py' -v
    /usr/bin/python3 symmetry-orbit/tools/check_hardware.py

The first command links a real STM32 ELF and binary, runs sanitizer-backed C tests and generates a synthetic SY1 fixture. The second exercises the mathematical model, framing, replay, serial pseudoterminals and actual Tk screens and export behavior. The final command runs ERC and DRC and compares every schematic netlist pin with the PCB pads and connectivity manifest. Passive-only ERC does not validate the external Nucleo power tree. See VALIDATION.md for actual results rather than assuming that file presence means a check passed.

To inspect generated test evidence interactively, run:

    /usr/bin/python3 symmetry-orbit/app/main.py --replay symmetry-orbit/firmware/build/demo.sy1

This file contains synthetic events produced by the real C encoder, not measurements from a fabricated board. The Makefile flash target invokes OpenOCD and ST-LINK; use it only after positively identifying the intended connected target. No physical target was programmed during this design run.

## Physical bring-up and remaining work

Inspect resistor values, soldering, pin orientation and unpowered continuity before connection. Power the Nucleo alone from USB and measure its regulated rail. Connect only the verified carrier, then measure every sense node open and closed against MCU input limits. Exercise individual and combined contact words, deliberately introduce chatter, unplug a lead and disconnect USB. Compare expected evidence, diagnostics and stale handling with the app. Measure sample timing and telemetry overhead with a suitable reference instrument before assigning physical meaning to millisecond counts.

For an initial mechanical experiment, document the four contact meanings and start with a freely movable detached demonstrator. Record a small manually checked set, compare all displayed exchange witnesses against that list, and repeat after remounting the contacts. This checks whether fixture repeatability supports the intended workflow. Do not equate exact mathematical results on an incorrect contact map with correct mechanical conclusions.

The supplied artifacts are a build-tested prototype design. Fabrication, physical programming, electrical operation, enclosure suitability, ESD, EMC, contact longevity and useful experimental repeatability remain unverified. Missing counterparts may reflect incomplete exploration, mounting mistakes, hidden state or a real mechanical constraint. The instrument cannot decide which explanation is correct. Its value is making the question precise while preserving what was actually observed.
