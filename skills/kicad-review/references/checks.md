# Checks on a project copy

In the schematic run Inspect → Electrical Rules Checker. In PCB Editor refill
zones and use Inspect → Design Rules Checker with schematic parity enabled.
Use the GUI if CLI access is missing. On macOS the executable may be inside
/Applications/KiCad/KiCad.app/Contents/MacOS/. Check version and subcommand
help first. Example for KiCad 10, from a copy with a new report directory:

```sh
kicad-cli version
mkdir review
kicad-cli sch erc --severity-all -o review/erc.txt board.kicad_sch
kicad-cli pcb drc --refill-zones --schematic-parity --severity-all -o review/drc.txt board.kicad_pcb
```

Use actual file names. Keep project settings and sibling schematic available.
If parity is unavailable run board DRC separately and report missing parity.
Read the reports even when the process succeeds. Distinguish errors, warnings,
exclusions, ignored rules, unconnected pads and parity issues. For each exclusion
seek a specific justification. Never replace missing evidence with zero.

Cross-check net names and populated reference counts against the schematic.
Check manufacturer limits, track/via sizes, hole plating, copper to edge,
plane continuity, text under components, solder access and assembly courtyards.
Compare exported Gerbers and drills against this same revision when available.
