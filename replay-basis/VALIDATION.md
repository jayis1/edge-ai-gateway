# Replay Basis verification record

Author: jayis1

Revision A is an unbuilt engineering prototype. The results here are executed source, build, synthetic interaction and CAD checks, not measurements from a physical device. This was standalone-owner execution with advisory review, not full collective review.

## Repository and concept

The remote was verified as https://github.com/jayis1/hardware-design-lab.git and remote HEAD identified main. The starting working tree was clean at c80b88c49d8a7cf73da3d7f056f571edd490c61d. `git pull --ff-only` returned already up to date before implementation. A repository-local run lock was acquired and `git push --dry-run origin main` succeeded through the existing Git credential helper; the separate gh CLI was not authenticated and was not needed for Git publication.

Directories and README titles were inventoried, purpose excerpts reviewed, and the complete relevant Pair Cover measurement/protocol contract read. Repository searches for replay reduction and minimum-cover concepts did not find the same function. Pair Cover is explicitly recognized as related rather than obscured: it guides additional exploration, while Replay Basis exactly reduces an already observed candidate set. External search found established pairwise-test minimization work; worldwide novelty and patentability are unverified. Only replay-basis/ and the root README index are publication changes. No task branch was created and daily-ideas was not accessed or changed.

## Target and host firmware

Executed from the repository root:

    make -C replay-basis/firmware clean all test fixture
    arm-none-eabi-readelf -h replay-basis/firmware/build/replay-basis.elf
    arm-none-eabi-nm -u replay-basis/firmware/build/replay-basis.elf

GNU Arm GCC 14.2.1 (20241119) successfully linked an ELF32 ARM executable with EABI5 and entry 0x08000733. Linker size output was 2808 bytes text, zero initialized data and 1056 bytes BSS. Undefined-symbol inspection returned no symbols. The generated binary is a target artifact, but no MCU was programmed or executed.

All five host C executables passed with AddressSanitizer and UndefinedBehaviorSanitizer:

- Analysis: every one of the 65,536 retained histories compared against an independent host-only subset-lattice dynamic program. Checks cover exact minimum cardinality, smallest numeric mask among ties, coverage equality, subset containment, globally essential words, omitted count and the coverage lost when any selected word is removed. Full history selects five words; empty history selects none. The MCU uses bounded depth-first search rather than the test's whole-lattice allocation.
- Acquisition: all 256 ordered input-word pairs, exact qualification boundary, raw glitch, missing ticks, timer wrap, first-fault preservation, CRC reference vector, null and small output buffers. Exhaustion now starts from a valid near-limit state, exercises the final legal sample and then failure, checks transactional preservation and requires the halted state to remain valid and serializable.
- Cache: unchanged history avoids recomputation; new evidence and reset trigger analysis.
- Clock/configuration: bounded register-backed waits, masks and rejected input/peripheral states.
- Serial: production driver bounds, busy rejection, nonblocking draining, timer wrap and timeout recovery.

The new analysis test initially failed against the missing implementation. The fixture is generated through the production C engine and encoder from synthetic words 3, 5, 6, 7, 9 and 10. Its final history mask is 1768, pair map 8388606, selected basis 1640, size five, essential mask 1640 and omitted count one. These are synthetic software outcomes, not physical measurements.

## Companion application

Executed using Python 3.13.5, standard-library Tk and POSIX serial:

    xvfb-run -a /usr/bin/python3 -m unittest discover -s replay-basis/tests -p test_app.py -v

Final result: eleven tests passed, with the runner explicitly reporting OK. The initial new application test failed because the imported model lacked the replay-specific interface; implementation then passed. A later negative regression reproduced a sparse acquisition-gap validation defect before its fix.

Checks cover every one of the 65,536 summaries against the exhaustively verified C implementation; selected pair witnesses; empty history; invalid arguments; forty-eight sparse and 960 dense real-encoder records; every ordered sparse prefix/end pair in that fixture; CRC-valid false summaries; truncated-frame resynchronization and partial tails; replay size/FIFO rejection; serial attribute restoration after failure; actual Tk checklist and inspector screens; owner-only CSV export and overwrite refusal; live pseudoterminal reads; second-open rejection; reconnect clearing; stale acquisition; hangup; and failed-open preservation of retained evidence.

Read-only advisory review found two actionable weaknesses. The sparse validator allowed retained qualification after a gap with multiple acquired endpoints, and the inherited overflow test began from an internally inconsistent state. The owner reproduced the gap defect with CRC-valid snapshots, added the necessary bound that final hold cannot exceed acquired non-gap endpoints, confirmed the negative test failed before the change, and reran the suite successfully. The overflow fixture was replaced with a valid boundary-state test as described above. No reviewer wrote repository files.

The application validates necessary sparse-history bounds, not a complete reconstruction of all hidden contact actions. No real USB device, actual contact fixture or human usability study was available. Pseudoterminals model serial transport only. Physical oscillator error, target analysis delay, watchdog behavior and live acquisition rate remain unverified.

## Electrical CAD and pin mapping

Executed with KiCad 9.0.2 and installed footprint libraries:

    /usr/bin/python3 replay-basis/tools/generate_hardware.py
    /usr/bin/python3 replay-basis/tools/check_hardware.py
    kicad-cli sch export svg -o /root/.hermes/cache/scratch/replay-basis-render replay-basis/kicad/device.kicad_sch
    rsvg-convert -w 1600 -o /root/.hermes/cache/scratch/replay-basis-render/device.png /root/.hermes/cache/scratch/replay-basis-render/device.svg

Generation produced fourteen components and ten nets. Native ERC found zero violations. PCB DRC found zero violations and zero unconnected items. A freshly exported schematic XML netlist matched actual PCB pads and the authored manifest on fourteen references, thirty pins and ten nets, including values and full footprint identities. The routed carrier has a closed 80 by 70 mm outline, two copper layers, through-hole components and one ground via. No intentional ERC/DRC waivers were required.

The rendered schematic was visually inspected: four 10k pull-up and 1k series channels, the input and power connectors, labelled nets, references and jayis1 title attribution were present and legible. ST UM1724 Rev 17 was downloaded directly after the configured extraction service could not extract it. Table 16 confirmed CN6.4 as 3V3, CN6.6 as ground, and CN8.1 through CN8.4 as PA0, PA1, PA4 and PB0. Its virtual-COM text confirmed SB13/SB14 ON and SB62/SB63 OFF. Those checks support the documented harness contract, not actual assembly continuity.

The board is passive and requires the external NUCLEO-F401RE. ERC cannot verify that external supply or harness, and DRC does not establish manufacturing readiness, contact wetting reliability, logic thresholds under tolerance, ESD, EMC, enclosure fit or mechanical usefulness.

## Size, provenance and remaining gates

The device README contains 3,256 whitespace-delimited words. Production .c files contain 656 physical lines and 588 nonblank/noncomment lines; tests and headers are excluded from those counts. The platform reuse manifest records its immutable source commit. All publication-candidate device files have format-valid jayis1 attribution: comments, copyright text, symbol properties, title fields, JSON metadata or library descriptions as appropriate. Build products, Python caches and KiCad local preferences are ignored rather than attributed by corrupting binaries.

Before assembled use: inspect continuity and connector orientation, measure open/closed voltages and USB current, verify actual board revision and bridges, program the identified target, exercise all switch words, measure sampling gaps during worst-case analysis, test chatter/cable/USB loss and watchdog/brownout recovery, and compare the reduced list against a manual pair table. Physical fabrication, flashing, electrical bring-up, mechanical assembly, calibration, environmental qualification, regulatory compliance, market novelty and practical user benefit remain unverified.
