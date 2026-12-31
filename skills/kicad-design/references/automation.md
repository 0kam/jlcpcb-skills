# Local KiCad 10 automation

Run from the intended workspace. Substitute the absolute path of this skill's
scripts/kicad.py for TOOL and quote paths. Use Python 3.10+ (python3 on macOS
or Linux, py -3 on Windows). Only the standard library is required.
Use a new output folder per run. No upload or GUI automation is involved.

```sh
python3 -B "TOOL" doctor
python3 -B "TOOL" demo --out led-v1
python3 -B "TOOL" build "my-plan.json" --out prototype-v1
python3 -B "TOOL" review "project-copy/name.kicad_pcb" --out checks-v1
```

- doctor locates kicad-cli and libraries. Use KICAD_CLI for an absolute
  executable override, KICAD10_SYMBOL_DIR, KICAD10_FOOTPRINT_DIR and
  KICAD10_3DMODEL_DIR for nonstandard installs. Resolve missing libraries.
- demo builds the supplied scripts/led.json. The 330 ohm value and generic
  footprints are examples. Verify exact parts and ratings before fabrication.
- build creates a new project. Start from a copy of led.json, never edit
  the installed example. For layout-only work use empty tracks and report
  expected open nets. For a routed board, design the actual paths yourself.
- review accepts a saved, same-stem project, schematic and PCB. Use a fresh
  project copy including libraries, rules and sub-sheets, since KiCad can
  create local settings. Review does not rewrite the layout or export Gerbers.
- Only if requested, append --fab to demo or build. This repeats generation
  from the plan and exports a two-layer bare-board ZIP. It does not incorporate
  manual edits made in the editor. For edited projects use the saved board
  in KiCad's Plot dialog after reviewing it. Never use demo data for an order.

## Plan format

Use exactly the keys in led.json. All coordinates are mm from the top-left,
X right and Y down. size is [width,height]. Up to 16 small, non-derived,
single-unit symbols in a flat sheet. Use standard KiCad 10 library IDs.
Each part's at is the unrotated front footprint anchor, not its center.
Read the actual .kicad_mod pad offsets. Map every numbered pin to a simple
alphanumeric/underscore net name. Include all pads with repeated numbers.
The generator attaches matching local labels on the schematic.

silk is a list of [text,x,y]. Include references and validated polarity marks.
Each tracks entry contains net, F.Cu or B.Cu and an ordered list of [x,y]
vertices, starting and ending on the intended pads or copper. Width is 0.3 mm.
Change layers only at connected plated through holes. No automatic path search,
vias, zones, rotation, mounting cutouts or custom stackups. For unsupported
features use KiCad Editor on a copy and review it. Do not omit requirements.

## Verify before presenting

Read summary.json, erc.json, drc.json, nets.xml and schematic.pdf. Inspect
top.png, bottom.png and angle.png for missing models, clipping, silkscreen
and orientation. The summary counts findings including exclusions, reports
ignored rules separately and compares exported pin/net tuples to the plan for
demo/build. Findings block ZIP output. Correct the plan and rerun in a fresh
directory without weakening checks. An interrupted run can leave partial
files. Never claim success from their presence. Review board-fab.zip in
Gerber Viewer and obtain independent checks before ordering.
