# Local KiCad 10 automation

Run from the intended workspace. Substitute the absolute path of this skill's
scripts/kicad.py for TOOL and quote paths. Use Python 3.10+ (python3 on macOS
or Linux, py -3 on Windows). Only the standard library is required.
Use a new output folder per run. No upload or GUI automation is involved.

```sh
python3 -B "TOOL" doctor
python3 -B "TOOL" demo --out led-v1
python3 -B "TOOL" bar --out bar-v1
python3 -B "TOOL" sensor --out sensor-v1
python3 -B "TOOL" build "my-plan.json" --out prototype-v1
python3 -B "TOOL" review "project-copy/name.kicad_pcb" --out checks-v1
```

- doctor locates kicad-cli and libraries. Use KICAD_CLI for an absolute
  executable override, KICAD10_SYMBOL_DIR, KICAD10_FOOTPRINT_DIR and
  KICAD10_3DMODEL_DIR for nonstandard installs. Resolve missing libraries.
- demo builds the supplied scripts/led.json. The 330 ohm value and generic
  footprints are examples. Verify exact parts and ratings before fabrication.
- bar generates a 33-part LED strip with rotated SMD parts and 16 vias.
  Use the resulting plan.json as an editable example. Check supply, total
  current, LED ratings and resistor values before using real parts.
- sensor generates an ATtiny202 temperature indicator with firmware source,
  bottom-side LED and resistor, a filled ground plane and placement.csv.
  Read [the circuit and bench notes](microcontroller.md). No flashing.
- build creates a new project. Start from a copy of led.json, never edit
  the installed example. For layout-only work use empty tracks and report
  expected open nets. For a routed board, design the actual paths yourself.
- review accepts a saved, same-stem project, schematic and PCB. Use a fresh
  project copy including libraries, rules and sub-sheets, since KiCad can
  create local settings. Review does not rewrite the layout or export Gerbers.
- Only if requested, append --fab to demo, bar, sensor or build. This repeats generation
  from the plan and exports a two- or four-layer bare-board ZIP including every copper layer. It does not incorporate
  manual edits made in the editor. For edited projects use the saved board
  in KiCad's Plot dialog after reviewing it. Never use demo data for an order.

## Plan format

Start with the required keys in led.json. All coordinates are mm from the top-left,
X right and Y down. size is [width,height]. Paper size and column count grow with the number of parts on one flat
sheet. Inspect the PDF for overlaps with large symbols or long labels.
Use non-derived single-unit symbols. Use standard KiCad 10 library IDs.
All positions are viewed from above. Each part's at is its footprint anchor.
Set `"side":"back"` for ordinary SMD parts. Default is front. For back parts
reflect local pad offsets (dx,dy) to (dx,−dy) before applying rotation.
Do not mirror the absolute anchor or track coordinates. Verify pin 1 from
the underside. Back-side support excludes through holes, custom/chamfered
pads, embedded zones, custom text justification and non-default 3D transforms. Optional rotation is 0, 90,
180 or 270 degrees counterclockwise. Rotate pad offsets about that anchor
before routing. For 90 degrees, (dx, dy) becomes (dy, -dx).
Read the actual .kicad_mod pad offsets. Map every numbered pin to a simple
alphanumeric/underscore net name. Include all pads with repeated numbers.
The generator attaches matching local labels on the schematic.

silk is a list of [text,x,y]. Include references and validated polarity marks.
Each tracks entry contains net, copper layer and an ordered list of [x,y]
vertices, starting and ending on the intended pads or copper. Optional plan keys:

- `layers`: 2 (F.Cu and B.Cu) or 4 (also In1.Cu and In2.Cu). Confirm
  the actual manufacturer stackup. Inner layers are signal layers, never
  implicitly filled planes.
- `widths`: per-net widths in mm, e.g. `{"VIN":0.5,"GND":0.5}`. Default 0.3.
- `vias`: list of plated through vias [net,x,y,diameter,drill], e.g.
  `[["GND",9,16.5,0.8,0.4]]`. Connect tracks on each required layer to
  the via centre. Check drill and annular ring limits against the vendor.

- `back_silk`: same format as silk. The generator mirrors text for reading
  from below. Validate it against the rendered underside.
- `power_inputs`: external net to source connector pin, e.g.
  `{"VCC":"J1.1","GND":"J1.3"}`. This adds ERC power flags. Use only
  for rails actually supplied at those pins. It does not add protection.
- `zones`: up to one rectangular solid copper pour per copper layer.
  Example: `[{"net":"GND","layer":"B.Cu","inset":0.6,"clearance":0.3}]`.
  Inset is measured from the board edge in mm. Minimum fill width is
  0.25 mm, pads connect directly. Check thermal and manufacturing constraints.
  New layouts are refilled and saved before review. Inspect the saved pour,
  return paths and Gerber regions. Review mode never saves an input board.

No automatic path search, mounting cutouts or custom stackups. For unsupported
features use KiCad Editor on a copy and review it. Do not omit requirements.

## Verify before presenting

Read summary.json, erc.json, drc.json, nets.xml and schematic.pdf. Inspect
top.png, bottom.png and angle.png for missing models, clipping, silkscreen
and orientation. The summary counts findings including exclusions, reports
ignored rules separately and compares exported pin/net tuples to the plan for
demo/bar/sensor/build. Findings block ZIP output. Correct the plan and rerun in a fresh
directory without weakening checks. An interrupted run can leave partial
files. Never claim success from their presence. Review board-fab.zip in
Gerber Viewer and obtain independent checks before ordering.
