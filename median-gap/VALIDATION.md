# Median Gap verification record

Author: jayis1

Revision A is an unbuilt prototype. All results below are actual source/build/CAD checks, not measurements from a physical device. This run used standalone-owner execution; advisory review did not implement or publish the design.

## Repository and scope

The checkout remote was verified as https://github.com/jayis1/hardware-design-lab.git. Remote HEAD designated main. The starting working tree was clean at 90841adee56882d129eefc3c8d8fccb390b537c2, and `git pull --ff-only origin main` returned already up to date before implementation. Device directories and purpose excerpts were inventoried before selecting the concept. Only median-gap/ and the root README index are intended publication changes. No task branch was created and daily-ideas was not accessed or changed.

## Firmware

Executed from the repository root:

    make -C median-gap/firmware clean all test fixture
    arm-none-eabi-readelf -h median-gap/firmware/build/median-gap.elf
    arm-none-eabi-nm -u median-gap/firmware/build/median-gap.elf

Toolchain: arm-none-eabi-gcc 14.2.1 (20241119), host GCC 14.2.0. The target linked successfully as ELF32 ARM, executable, EABI5, with entry point 0x080006c7. The linker reported 2700 bytes text, zero initialized data and 1056 bytes BSS. Undefined-symbol inspection returned no symbols. The linker script reserves stack headroom within the STM32F401RE's declared memory map. These results establish target linking, not successful target programming or execution.

All five C test executables passed with AddressSanitizer and UndefinedBehaviorSanitizer:

- Analysis: all 65,536 retained sets. An independent oracle minimizes summed Hamming distances by trying every possible word. Every target's support, missing mask, gap-producing triple sum, maximum missing support, lowest missing word and returned parent witness are checked. Empty, insufficient and full histories are included. Invalid witness arguments are rejected.
- Acquisition: all 256 ordered input-word pairs, exact qualification boundary, raw disturbance, missing ticks, timer wrap, first-fault preservation, exhaustion, retained history, CRC reference vector and output buffer bounds.
- Analysis cache: repeated unchanged history avoids recomputation; new evidence and reset invalidate the retained result.
- Clock/configuration: bounded register-backed waits, masks and rejected peripheral/input configurations.
- Serial: production driver bounds, busy rejection, nonblocking drain, timer wrap and timeout recovery.

The new analysis test first failed compilation against the imported platform's absent median API before implementation. Its successful result is not an unchanged inherited test. The synthetic fixture uses words 3, 5, 6, 7, 9 and 10; it is generated through the production acquisition engine and wire encoder. It is not physical measurement data.

## Application

Executed:

    xvfb-run -a /usr/bin/python3 -m unittest discover -s median-gap/tests -p test_app.py -v

Python 3.13.5, standard-library Tk/POSIX transport, no downloaded application dependencies. Result: 11 tests passed. The test runner printed `OK`; exit status alone is not used as the evidence because the local Xvfb wrapper also returned zero during the earlier deliberately failing GUI test run.

Coverage includes all 65,536 summaries compared to the independently verified C implementation; witness attribution and insufficient-history cases; 48 sparse and 960 dense real-encoder records; all ordered sparse prefix/end pairs in the supplied fixture; CRC-valid false summaries; truncated-frame resynchronization; partial tails; bounded replay including FIFO rejection; terminal-setting restoration after open failure; actual Tk census, parent inspector and CSV export; live serial pseudoterminal reads; second-open rejection; reconnect clearing; stale acquisition; hangup; and failed-open preservation of prior evidence. CSV tests verify private permissions, author metadata and overwrite refusal. The GUI tests initially failed because the inherited screen still imported graph functions; specialized median screens then passed.

No physical USB device, real contact acquisition or human usability study was available. Serial pseudoterminals and replay explicitly model transport. Sparse checks enforce necessary consistency bounds, not complete hidden-history reconstruction or authenticated provenance.

## Electrical CAD

Executed with KiCad 9.0.2 and its installed footprint libraries:

    /usr/bin/python3 median-gap/tools/generate_hardware.py
    /usr/bin/python3 median-gap/tools/check_hardware.py
    kicad-cli sch export svg -o /root/.hermes/cache/scratch/median-gap-render median-gap/kicad/device.kicad_sch

Generator: fourteen components and ten nets. Native schematic ERC: zero violations. PCB DRC: zero violations and zero unconnected items. Fresh XML schematic netlist, actual PCB pads and authored manifest agree exactly on fourteen references, thirty pins and ten nets, including values and full footprint identities. The board contains placed through-hole footprints, routed two-layer copper, one ground via and a closed 80 by 70 mm outline.

The exported schematic was converted using rsvg-convert and visually inspected. All four 10k pull-up / 1k series channels, input/power connectors, net labels and jayis1 title attribution are present and readable. CairoSVG was unavailable; rsvg-convert supplied the actual successful render conversion. Temporary images and check reports are scratch artifacts, not tracked design inputs.

The carrier is passive and depends on a separate NUCLEO-F401RE. ERC does not validate the external regulator or harness. DRC does not establish assembly quality, electrical thresholds under tolerance, wetting-current reliability, EMC, ESD, mechanical fit or manufacturing readiness. No intentional ERC/DRC exceptions are needed.

## Size, attribution and review

The device README has 3,456 whitespace-delimited words. Production .c sources have 650 physical lines, including 587 nonblank/noncomment lines. Including production headers gives 684 nonblank/noncomment lines; tests and generated CAD are excluded. Shared platform code is explicitly attributed to its immutable source commit rather than represented as newly invented drivers.

All new publication-candidate files were checked for jayis1 attribution. KiCad uses valid title fields, symbol properties, project text variables and library descriptions; JSON uses valid author metadata. Source comments, documentation and the license credit jayis1. Third-party KiCad footprint licensing is retained rather than falsely reassigned. Build products, caches and local KiCad preferences are ignored.

An additional read-only advisory review found no correctness/runtime blockers and noted the then-missing validation report; this document resolves that finding. The owner remains responsible for all implementation, verification and publication. There is no claim of full collective review.

## Remaining physical gates

Before using an assembled prototype: inspect continuity and orientation, verify Nucleo revision and VCP bridges, measure open/closed node voltages and total USB consumption, program an explicitly identified target, verify every input word, test chatter/cable/USB loss, measure worst-case acquisition jitter during analysis and inspect bracket force/overtravel. Reproduce the documented three-parent example on a low-energy mechanism without forcing a missing configuration. Fabrication, flashing, electrical bring-up, actual watchdog/brownout recovery, calibration, environmental behavior, regulatory compliance, market novelty and practical user benefit remain unverified.
