# Projection Depth — local-pattern sufficiency notebook

Author and creator: jayis1

Copyright (c) 2026 jayis1. Original source code, design documents and authored electrical symbols are MIT licensed; see LICENSE. Installed KiCad footprint geometry retains its upstream licensing. Revision A is an unbuilt engineering prototype. Compilation, synthetic tests and electrical-design checks are not physical validation or certification.

## Purpose and overview

Projection Depth helps a mechanical demonstrator designer answer a precise question: how many positions must be considered together before locally observed patterns describe exactly the whole configurations actually recorded? Four voltage-free contacts observe positions A, B, C and D on a detached, low-energy, hand-operated mechanism. The instrument retains qualified whole words, computes their one-position, two-position and three-position projection joins, and shows configurations that those local tables permit even though the complete configuration was never observed.

The practical problem is misleading local coverage. A designer can test every pair of positions yet miss a restriction involving three or four positions together. A spreadsheet can calculate this, but manually recording changing switch combinations is tedious and prone to transcription mistakes. This fixture combines direct contact acquisition with an inspectable explanation: for each hypothetical configuration it identifies the retained full word supporting each local projection, or identifies a local projection with no witness. Different projections may have different supporting words. That distinction is the point of the device.

Imagine observing only all-open and all-closed configurations. Each individual position has been seen both ways, so individual tables admit every full word. Pair tables already require matching values, however, and reproduce the two recorded configurations. The empirical depth is two. A different demonstrator visiting every odd-parity configuration admits every three-position pattern; its triple tables cannot exclude the unobserved even-parity words. Its empirical depth is four. These examples demonstrate information loss when observations are reduced to local tables, not forces or causal interactions inside a mechanism.

Target users include mechanical-computing educators, puzzle designers, museum workshop builders and makers comparing variants of a linkage. A useful workflow records one fixture revision, exports its evidence, changes one mechanical constraint, and records another independent session. Compare retained words and explicit witness explanations rather than only the reported depth. Depth can change when additional evidence arrives, and a low value from a tiny history is not proof of good coverage. Never force a mechanism to reach a suggested configuration.

## Distinction from nearby projects

The repository was synchronized and its device directories inspected before recovery of this interrupted design. The existing Pair Cover project asks whether local binary pairs have been visited. Mixing Gap tests Cartesian recombination across bipartitions of position groups. Closure Basis searches positive implications. Step Islands studies one-bit adjacency between retained configurations. Code Margin measures separation and single-contact ambiguity among empirical codewords. Projection Depth instead compares simultaneous joins of every projection of a fixed size, reports the smallest size reproducing the complete retained relation, and explains individual admitted-but-unobserved words.

Relational projection and join are established mathematical operations, not inventions claimed here. The original proposal is this bounded contact-acquisition instrument and its local-pattern explanation workflow. No worldwide novelty, patentability, freedom-to-operate or absence of comparable products has been established. A camera provides richer mechanical context; a logic analyzer is better for rapid electrical signals; a worksheet is cheaper for a very short experiment. This device is useful only where direct slow position observations and immediately inspectable local coverage justify the fixture effort.

## Hardware specification

The processor is the STM32F401RET6 on a separately purchased ST NUCLEO-F401RE MB1136 assembly. That assembly supplies regulation, processor decoupling, reset, programming/debug access and the ST-LINK USB virtual COM connection. Its MCU has 512 KiB flash and 96 KiB SRAM. Firmware establishes the nominal internal 16 MHz HSI clock, samples digital inputs at newly observed millisecond ticks, and emits receive-only telemetry through USART2 at 115200 baud, eight data bits, no parity and one stop bit. There is no radio, cloud dependency, battery, charger, motor driver or relay.

The custom carrier is an 80 by 70 mm two-copper-layer passive board intended for nominal 1.6 mm FR-4. It connects by insulated wires; it is not an Arduino shield and does not contain the MCU. Six through-hole headers and eight axial resistors form four channels. Each channel has a 10 kilohm pull-up to regulated 3.3 V and a 1 kilohm series resistor between the sense node and its external contact. The contact connects signal to shared ground when closed. The custom schematic therefore deliberately does not duplicate the purchased processor assembly's power circuitry.

A low-level lever switch or reed contact can serve as the position witness. Switch selection depends on the fixture: actuation force, overtravel, repeatability, mounting and minimum wetting current require evaluation. Do not assume a switch intended for power loads will reliably operate at this small current. No sensor is a calibrated displacement, force or angle transducer. Position names describe the operator's mounting convention, not a physical coordinate system established by the electronics.

## Architecture and wiring contract

    Detached low-energy mechanism
       | four voltage-free witnesses A B C D
       v
    J3..J6: signal / shared ground
       | 1k series + 10k pull-up on each channel
       v
    J2: four digital sense nodes
       v
    External NUCLEO-F401RE / STM32F401
       | whole-word stable qualification
       v
    Retained sixteen-word relation
       | projection joins at orders one through four
       v
    Depth + admitted unobserved words + diagnostics
       | PD1 / CRC / USART2 TX / ST-LINK USB
       v
    Linux desktop app: coverage, witnesses, acquisition
       | replay and private CSV export
       v
    Operator's experimental notebook

J1 pin 1 connects to Nucleo CN6 pin 4, regulated 3V3. J1 pin 2 connects to CN6 pin 6, ground. J2 pins 1, 2, 3 and 4 connect respectively to CN8 pins 1, 2, 3 and 4: PA0, PA1, PA4 and PB0. Although the connector positions are labelled A0 through A3, they are used as digital inputs. J3 observes A, J4 observes B, J5 observes C and J6 observes D. Every contact connector has signal on pin 1 and ground on pin 2. Closed means electrical low, inverted by the GPIO driver into logical one.

The word is A + 2*B + 4*C + 8*D. The app displays named coordinates in A B C D order, not a conventional most-significant-bit-first binary string. USART2 transmit uses PA2 alternate function AF7 and the board's virtual COM bridge. Check the actual MB1136 revision and its solder bridge configuration before using the mapping. Manufacturer references are ST UM1724 for the assembly, RM0368 for peripheral registers and PM0214 for Cortex-M4 startup and exceptions. UM1724 is available at https://www.st.com/resource/en/user_manual/um1724-stm32-nucleo64-boards-mb1136-stmicroelectronics.pdf. The inherited mapping still requires physical confirmation on the purchased board.

## Power, parts and mechanical construction

R1, R3, R5 and R7 are 10 kilohm pull-ups. R2, R4, R6 and R8 are 1 kilohm series resistors. Use suitable one-percent axial parts fitting DIN0207 footprints with 7.62 mm lead spacing. J1 and J3 through J6 use two-position 2.54 mm vertical headers; J2 uses four positions. The connectivity manifest records each reference, value, footprint and pin net. The full assembly additionally needs the Nucleo board, USB cable, four contacts, insulated wiring, strain relief and an insulating enclosure. Costs and current stock have not been verified; obtain quotations before treating this as a procurement-ready BOM.

Nominal closed-channel current is 0.30 mA, calculated from 3.3 V across 11 kilohms. Four closed channels consume 1.20 mA and 3.96 mW from the regulated rail. The closed sense node is nominally 0.30 V. These calculations are not measurements. Total USB consumption is dominated by the development board and must be measured after assembly. There is no sleep mode; firmware continually services the acquisition clock and nonblocking serial queue.

Mount contacts on independently adjustable insulated brackets. Photograph and label the arrangement so another session uses the same position meanings. Ensure the witness spring does not significantly alter the mechanism under study. The carrier has no mounting holes; use insulating edge supports rather than drilling into routed copper. No universal mechanical bracket is supplied because the supported demonstrator geometry is application-specific. This limits immediate reproducibility of mechanical results even though the electronics and data interpretation are specified.

Only disconnected voltage-free contacts are allowed. The carrier shares USB ground and has no galvanic isolation, reverse-polarity protection or qualified external-voltage protection. The resistors are not a safety barrier. Never connect mains, powered logic outputs, vehicle wiring, live interlocks or battery-backed sensors. Wire with all power removed and verify continuity and connector orientation before energizing from the Nucleo's regulated supply. This instrument neither controls machinery nor certifies a mechanism safe.

## Firmware design and evidence semantics

Firmware is freestanding C11 with real reset startup, linker memory layout, register definitions and board, clock and serial drivers. main.c establishes the clock, initializes pins, checks configuration, starts the watchdog, samples input and schedules periodic frames. engine.c owns acquisition and history; analysis.c calculates joins and depth; wire.c formats bounded CRC-protected records. The platform originated in jayis1's Code Margin at commit 65659bf40043051a20fb0bcc6126d088447d1a3c. The import tool refuses existing destinations and is not required for normal builds; device-specific analysis and application changes are already present.

The first acquired sample establishes an endpoint and earns no credit. A whole four-bit word qualifies after one hundred unchanged consecutive one-millisecond intervals. Thus a fresh word requires an initial endpoint followed by one hundred later samples. At qualification a visit is added and the word's history bit is set. The qualification endpoint does not retroactively label the preceding interval settled. Continued stable samples earn qualified intervals but not repeated visits. Any raw disturbance restarts qualification, even when it is too brief to become a retained configuration.

Skipped ticks are unknown acquisition, not evidence that contacts remained unchanged. A gap clears current qualification while preserving retained history and increments gap and missed-tick diagnostics. A new complete window is required. Each acquired endpoint after the initial seed belongs to an unknown interval, a qualified interval or a gap endpoint. Counter updates are transactional: exhaustion cannot publish half of a visit. Terminal faults freeze acquisition evidence; the status timestamp and transmission-error count may still progress. Reset erases volatile history. There is no persistent boot identifier or flash journal.

For retained set H and scope S, the local table contains each observed value word AND S. At order k, every scope containing exactly k positions is considered. A candidate full word belongs to the order-k join only if its projection appears in every such local table. The firmware precomputes compact projection-membership tables, then tests all candidate words. It does not interpret frequencies as probabilities and does not require the same full observation to support different scopes.

Every retained word belongs to every join. Increasing projection size can only shrink the join, and the order-four join is exactly H. Empirical depth is the first order whose join equals H. Empty evidence uses sentinel zero, displayed as undefined; it is not an order-one result. A singleton and the complete sixteen-word set both have depth one for very different reasons. Neither implies a one-part mechanism. Depth is not necessarily monotonic as observations accumulate, so comparing only a before/after scalar discards important context.

A phantom at order k is a word admitted by that join but absent from H. The witnesses screen lists the smallest retained full word supporting each projection, or unsupported when none exists. Excluded means unsupported by local evidence, not physically impossible. Phantom means locally compatible but never observed as a whole, not a sensor error. The generic suggestion selects an unobserved word with the fewest changed bits from the current raw word, breaking ties numerically. Sentinel sixteen means every word has been observed. It does not optimize reduction in depth and is never a movement instruction.

## Protocol and companion application

Each line begins with PD1, followed by unsigned decimal fields in this order: now, samples, gaps, missed, tx_errors, raw, hold, credited, seeded, fault, visits, settings, coverage, qualified_ms, unknown_ms, suggestion, depth, join1, join2, join3. A star, four hexadecimal CRC digits and newline terminate the line. CRC uses polynomial 0x1021 and initial value 0xffff over all bytes preceding the star. The coverage field duplicates the retained relation for cross-checking. The order-four join need not be transmitted because it equals settings. Every periodic line identifies the protocol; late attachment does not depend on receiving a single boot announcement.

The Linux companion uses Python's standard-library Tk interface and POSIX serial facilities. Launch app/main.py, select the local serial device, and connect. The first screen lists all sixteen words, observed status, allowed projection orders and phantom orders. The witness screen accepts a hypothetical word and an order and explains each supporting local pattern. Acquisition details expose qualification, gaps, counters and interpretive limitations. This is a desktop application, not an unimplemented mobile shell; no package download or network service is needed for normal use.

Replay is explicitly historical and cannot run while a serial connection is owned. Replacing a session clears previous summaries and freshness state. Failed port opens preserve prior evidence. CSV export creates a new private file and refuses overwriting an existing path; metadata includes author, provenance, connection status, warnings, parser diagnostics, accepted-row count and progress age. Only the most recent two thousand accepted rows are retained, so exports are bounded histories rather than guaranteed complete raw captures.

The parser verifies CRC, schema, value bounds and recomputed joins. Session validation checks monotonic counters, qualification budgets, retained-word persistence, exact adjacent-sample attribution and frozen terminal evidence. Sparse checks are necessary bounds, not reconstruction of every unreported contact transition. Identical duplicate records do not establish progress. Timestamp rollback or contradictory evidence stops acceptance. Without a persistent boot identifier, some resets remain indistinguishable from apparently forward traffic; reconnect and independently reset the experimental history when continuity is uncertain.

Live acquisition becomes stale after two seconds without sample-count advancement. A fixed device/host progress budget detects increasing backlog or implausible clock progress. Oscillator error over a long session can conservatively demand reconnection; receipt of bytes alone is not proof of fresh acquisition. CRC detects accidental corruption, not malicious fabrication. There is no pairing or authenticated transport, because this prototype receives a locally connected observer stream and controls no actuator. Treat imported files and local serial peers as untrusted evidence, not certified observations.

## Building, testing and bring-up

Install an ARM bare-metal GCC toolchain, host GCC, Python with Tk, Xvfb for headless GUI testing, and KiCad CLI plus its Python bindings for CAD validation. From the repository root run make -C projection-depth/firmware clean all test fixture. This compiles and links the actual target binary, executes sanitizer-backed host suites, and generates a synthetic PD1 recording. Run xvfb-run -a python3 -m unittest discover -s projection-depth/tests -p 'test_app.py' -v for parser, mathematical, serial and real GUI tests. Run /usr/bin/python3 projection-depth/tools/check_hardware.py for ERC, DRC and exact net connectivity checks.

To inspect the synthetic recording interactively, run python3 projection-depth/app/main.py --replay projection-depth/firmware/build/demo.pd1. This is generated test evidence, not a physical measurement. The firmware flash target uses OpenOCD and ST-LINK and must only be invoked after identifying the intended connected target. No target was programmed during this design run. Do not infer functional USB wiring or accurate millisecond timing from a successful ELF build.

Before physical use, inspect resistor values, shorts, polarity, connector labels and continuity with power removed. Power the development board alone, measure its regulated rail, then connect the verified carrier. Measure each open and closed sense level against MCU input limits. Exercise individual and combined contacts, deliberately introduce chatter, disconnect the serial link and confirm visible stale handling. Measure actual sample timing under telemetry load. Compare a photographed manually recorded relation against the displayed joins before collecting useful experiments.

## Verification and remaining limitations

VALIDATION.md records the checks executed on this source revision. Exhaustive mathematical tests cover every possible retained four-bit relation at all projection orders. Acquisition tests cover ordered raw-word pairs, qualification, gaps, wrapping clocks and faults. The real C encoder supplies synthetic fixtures consumed by the application; GUI tests exercise screens, witness explanations, serial PTYs, replay and private export. CAD checks compare actual schematic netlist pins with PCB pads and the connectivity manifest, rather than accepting decorative component placement as a netlist.

These checks establish bounded software behavior and internal design consistency only. The board has not been fabricated, the firmware has not been run on physical hardware, the switch fixture has not been assembled, and EMC, ESD, durability and useful experimental repeatability remain unverified. Missing configurations may arise from incomplete exploration, mounting mistakes, hidden state, friction or real constraints. The notebook cannot distinguish those causes. Retain photographs and operator notes alongside exported evidence, and describe findings as properties of the recorded relation rather than laws of the mechanism.
