# Probe Partition revision A validation

Author: jayis1

Validation date: 2026-12-10 UTC. This is a source-design validation, not a physical prototype report. The initial untracked directory was recovered from an interrupted execution of the same device-design task. Its provenance was checked before editing; no unrelated files were adopted. The repository was pulled from origin/main before recovery. Existing device purposes were compared, including Mask Key, Center Budget and Label Veil. No claim of worldwide novelty is established by this inspection.

## Executed checks

Run from the repository root:

    make -C probe-partition/firmware clean all test fixture
    xvfb-run -a /usr/bin/python3 -m unittest discover -s probe-partition/tests -p test_app.py -v
    /usr/bin/python3 -m compileall -q probe-partition/app probe-partition/tests probe-partition/tools
    /usr/bin/python3 probe-partition/tools/check_hardware.py

All four commands completed successfully on the recovered and corrected source. Tools were GNU Arm Embedded GCC 14.2.1, host GCC 14.2.0, Python 3.13.5 and KiCad 9.0.2. Python/Tk and POSIX serial facilities are system dependencies; there are no downloaded application packages or vendor SDK sources in this device folder. The host tests use GCC AddressSanitizer and UndefinedBehaviorSanitizer with warnings treated as errors.

The target firmware linked successfully for Cortex-M4 with 2,780 bytes of text, zero initialized-data bytes and 1,056 bytes of BSS. BSS is not total RAM demand: local buffers, call frames and recursion require stack. The linker reserves at least 4 KiB beyond static storage, while the actual board has 96 KiB SRAM. This is compile/link evidence, not a measured stack watermark or execution-time result.

The five host C executables passed:

- Analysis cache: retained-set reuse, new-evidence invalidation and reset handling.
- Analyzer: every one of the 65,536 possible catalogues compared with an independently constructed depth-feasibility table and a pair-separation oracle for fixed lists. The test identified 18,184 catalogues where adaptive depth is strictly smaller than fixed width.
- Acquisition and framing: all 256 ordered input-word pairs, exact qualification boundary, raw disturbances, gaps, modular timestamp wrap, CRC check value, short output buffers, final legal counter increment, transactional exhaustion and startup-fault semantics.
- Clock/input configuration: masks and bounded clock-failure paths.
- Serial driver: input bounds, busy rejection, nonblocking draining, timestamp wrap and timeout recovery.

The thirteen Python tests passed, including actual Tk widgets under Xvfb and Linux pseudo-terminal transport. They compare Python and C analysis over all catalogues; independently replay selected explanation paths; verify the documented branching example; feed both 48-row sparse and 960-row dense recordings from the real C encoder; check sparse transition pairs, CRC-valid false summaries, qualification loss, malformed framing, rollback, strict replay limits, FIFO rejection, terminal restoration, disconnect, stale acquisition, failed connections and evidence preservation. GUI checks exercise the catalogue, inspector, diagnostic view, nonmutating preview and CSV export, including exclusive creation and owner-only permissions. All fixture data are synthetic, not device measurements.

Recovery review found that both validators accepted an impossible configuration/watchdog startup fault after acquisition had begun. New C and Python regressions failed before the correction and passed afterward. Both validators now require these two initialization causes to precede acquisition; valid empty startup-fault records remain encodable and decodable. An advisory read-only review also identified that the C validator permitted nonzero acquisition counters in an unseeded state, although the app rejected them. New malformed-state regressions reproduced this discrepancy before the C checks were aligned with the app. A final clean rebuild and all tests passed after both corrections. These checks do not turn sparse snapshot bounds into a complete proof that every accepted endpoint history is physically realizable.

## Electrical CAD and integration

The hardware checker ran KiCad schematic ERC and board DRC with violation exit status enabled. Results were zero ERC violations, zero DRC violations and zero unconnected items. A freshly exported schematic XML netlist matched actual PCB pads and the connectivity manifest exactly: 14 components, 30 pins and 10 nets. Component values and full footprint-library identifiers were also compared.

Native schematic and PCB exports were rendered and visually inspected. The schematic has readable reference/value/net labels; the four repeated pull-up/series channels and six headers agree with the pin map. The layout has a closed outline, routed front/back copper, through-hole components and supply/input silkscreen. These checks do not certify manufacturing yield, connector orientation after hand assembly or suitability of installed third-party footprints for a particular purchased part.

The firmware maps active-low PA0, PA1, PA4 and PB0 to named contacts A, B, C and D. The carrier J2 sense outputs, README cable map, board header and GPIO driver agree. Telemetry and application use the same QP1 marker, twenty fields, CRC convention, word encoding and adaptive/fixed summary semantics. Nominal resistor-network calculations were checked: 0.30 mA per closed channel, 0.30 V sense level and 3.96 mW for four closed channels. Total Nucleo/USB power was not measured.

The README has 2,974 whitespace-delimited words. Production firmware has 582 nonblank C-source lines after removing comments, excluding headers, tests and build outputs. Reused acquisition/platform code is intentionally credited and its pinned import provenance is documented; these counts do not claim that every line is a new algorithm. Original deliverable files contain jayis1 attribution in source headers, title blocks or format-valid metadata. Build outputs, Python caches and KiCad local preferences are ignored.

## Publication revalidation — 2026-12-11 UTC

Author: jayis1

The standalone owner recovered this still-unpublished design instead of creating another partial directory. The originating interrupted task transcript establishes that it belongs to this same authorized device-design job. The live destination is jayis1/hardware-design-lab, with main advertised as the remote default branch; conflicting advisory repository suggestions were not followed. Git pull --ff-only returned already up to date at d857d7092263993071cd00e08cc5c2bbf8d9f609. No daily-ideas files were touched.

All four commands above were executed again successfully from a clean firmware build. The target section sizes, five sanitized C test results, exhaustive catalogue results, thirteen application tests, and zero-violation ERC/DRC with exact 14-component/30-pin/10-net agreement reproduced. The schematic was freshly exported, rendered and visually inspected. The 2,974-word README and 582 nonblank comment-stripped production C lines were recounted; all 37 device deliverables contain jayis1 attribution. Generated build products and local preferences remain excluded.

A read-only pre-publication review found no correctness blocker and identified one inherited fixture comment using staging-center terminology. That comment was corrected to describe zero-question singleton identification; no executable behavior changed. This review is advisory, not full collective approval. Physical limitations below remain unchanged. Publication is on main without a temporary task branch; the final commit identifier and remote read-back are reported separately.

## Remaining physical gates and limitations

No board was fabricated, no target was flashed, and no contact fixture was assembled in this run. Before experimental use, verify the purchased Nucleo revision and solder bridges against its manufacturer documentation, inspect harness polarity, measure input voltages and supply current, confirm every channel independently, measure qualification timing and analyzer latency, and test reset/watchdog recovery on the actual MCU. Characterize cable noise, electrostatic exposure, contact wetting and mechanical disturbance. User trials must establish whether branching checklists improve inspection effort or error rates.

The carrier is limited to disconnected voltage-free contacts on a dry low-energy bench. It lacks isolation, reverse-polarity and external-voltage protection. The result is a catalogue-relative explanation, not authenticated identity, complete catalogue discovery, causality, safe motion guidance or a production acceptance criterion. No enclosure certification, environmental qualification, regulatory review or patent/FTO investigation was performed. Do not equate passing software and CAD checks with fabrication release or physical validation.
