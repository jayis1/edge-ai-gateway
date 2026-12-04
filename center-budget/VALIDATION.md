# Center Budget validation record

Author: jayis1

## Scope and review limits

Executed in degraded standalone-owner mode. Supplied peer reports were advisory; no completed independent collective review is claimed. The configured destination is jayis1/hardware-design-lab, not the alternative repository suggested by one report. Remote HEAD advertises main. Initial worktree was clean, and git pull --ff-only origin main returned already up to date at 8b0af5d1d2fbbac49ab8bbec51d4886fdae7cbea. Device directories and README titles were inventoried, and the closest Cover Radius and Median Gap measurement contracts were read. No daily-ideas files or unrelated device files were changed.

This is a new staging-oriented observation workflow on an explicitly reused passive carrier and acquisition platform. It is not a new mathematical objective: binary closest-string minimax centers are complement-dual to covering-radius farthest words. That relationship is disclosed in README.md, along with the distinction from triple medians. Worldwide novelty and commercial absence are not established. The design is an unbuilt prototype rather than a fabricated or physically validated product.

## Executed builds and tests

The initial test invocation failed because the new analysis.c did not yet exist. After implementation and specialization, the following commands passed, including a complete rerun after protocol-collision correction:

    make -C center-budget/firmware clean all test fixture
    xvfb-run -a /usr/bin/python3 -m unittest discover -s center-budget/tests -p test_app.py -v
    /usr/bin/python3 center-budget/tools/check_hardware.py
    /usr/bin/python3 -m compileall -q center-budget/app center-budget/tests center-budget/tools

GNU Arm compiler 14.2.1 (20241119) linked the freestanding Cortex-M4 target with warnings as errors, real startup vectors and linker script. ELF section sizes are text 2600 bytes, data zero, BSS 1056 bytes. Stack and local variables require additional RAM; no physical stack high-water measurement was performed.

Five C test executables passed with AddressSanitizer and UndefinedBehaviorSanitizer. The new analyzer was checked against an independent graph-ball intersection oracle for every one of 65536 retained histories. Every single-word extension of each nonempty history checked nondecreasing budget/diameter and fixed-budget center-set containment. Explicit boundaries cover empty history, singleton, opposite endpoints with unobserved centers, and complete history. Platform tests cover 256 ordered input pairs, qualification, chatter, sample gaps, timestamp wrap, CRC, terminal faults, transactional exhaustion, cache invalidation, clock masks and bounded UART recovery.

Eleven Python tests passed under system Python 3.13.5. C and Python summaries agree for all histories; independent bit-string mismatch counting verifies witness attribution for representative histories. The real C encoder produced 48 sparse snapshots and 960 dense endpoints with matching final evidence. Every ordered pair of sparse snapshots passed transition validation. These are synthetic inputs, not physical measurements.

Real Tk event-loop tests exercised the census, witness inspector, nonmutating preview, private CSV export, overwrite refusal, pseudo-terminal live reception, stale disconnect, hangup, failed connection preservation and permission denial. Serial attributes were restored after ordinary close and an injected setup failure. Parser tests rejected valid-CRC false summaries, incompatible markers, empty recordings, oversized files, FIFO input and truncated tails. Live truncated-frame resynchronization was tested separately.

A repository scan found that the initially considered CT1 marker already belongs to Coupon Transit. The delivered protocol uses CZ1, which was absent from the existing tracked firmware/application sources. The incompatible-marker regression explicitly rejects CT1. The source import script records immutable provenance and still requires specialization; it is not a supported regeneration command for the final application.

## Electrical CAD and visual inspection

System KiCad 9.0.2 and its Python bindings generated and checked the native files. The carrier contains fourteen actual component footprints, thirty electrical pins and ten nets. Native schematic ERC reported zero violations. PCB DRC reported zero violations and zero unconnected items. A freshly exported schematic XML netlist agrees with PCB pads and the connectivity manifest on every reference/pin/net, component value and full footprint-library identity.

The schematic was exported to SVG, rendered with rsvg-convert and visually inspected. The supply and sense headers, four repeated resistor channels, signal/ground labels and jayis1 title-block credit are legible with no obvious label collisions. The resistor symbols include numbered passive electrical pins, not decorative graphics. These checks cover only the passive carrier, not the purchased Nucleo regulator, actual solder bridges, harness or switches.

## Content, attribution and scope

README.md contains 3046 whitespace-delimited words. Production .c files contain 550 nonblank comment-stripped lines, with an additional 95 in headers. Tests and build products are excluded. Shared platform code is counted transparently rather than claimed as newly invented logic. Every deliverable contains jayis1 attribution through format-valid comments, metadata, library descriptions or title-block properties. Build products, Python caches and KiCad local preferences are ignored.

Owner self-review checked the complete new-source scope, formulas, protocol order, firmware pin map, app labels, CAD pin mapping, attribution and unsafe claim boundaries. Existing platform licensing was preserved. Repository publication is restricted to this device directory on main; no task branch is needed. The final publication commit and remote verification are reported separately because a commit cannot contain its own final hash.

## Remaining physical gates

No board has been fabricated or flashed. No real contact fixture, USB session, switch wetting current, oscillator accuracy, sample jitter, contact-force disturbance, mechanical reachability, total power, ESD, EMC or user benefit was measured. Confirm the purchased Nucleo revision and harness against ST documentation; inspect continuity and component values; measure open/closed voltages and supply current; verify every channel; compare actual observations against independent notes or video. A mathematical center may be physically unreachable. Endpoint Hamming distance is not a guaranteed number of motions or a measure of effort, and no part of this design is a protective interlock.
