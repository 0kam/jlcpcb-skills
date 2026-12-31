# Show the builder what to expect

Use KiCad 3D Viewer or render the actual PCB. Example with KiCad 10 and an
existing empty review directory:

```sh
kicad-cli pcb render --side top -o review/top.png board.kicad_pcb
kicad-cli pcb render --side bottom -o review/bottom.png board.kicad_pcb
kicad-cli pcb render --rotate '-38,0,22' -o review/angle.png board.kicad_pcb
```

- Show a straight top view for orientation and an angled or side view for
  height. Label side, revision, units, fixed reference edge and missing or
  substitute models. Include the underside when populated. Verify against
  the assembly variant. Don't call an illustrative model a photograph.
- Keep the original. On a separate copy overlay leader lines to the verified
  pad locations. Confirm alignment against two known landmarks and check
  mirroring from the visible side. Use reference and terminal together,
  e.g. J1.1 BAT+, J1.2 BAT−, D1 K (cathode), D1 A (anode), U1 pin 1.
  Never assume pad 1 means positive. Don't infer polarity from model color.
  If hidden or ambiguous show a pad close-up and mark unknowns with ?.
  If annotation tools are unavailable give a keyed text legend beside the
  render. Do not modify production silkscreen for presentation.
- Derive dimensions from Edge.Cuts and pad/hole coordinates, never rendered
  pixels. Tabulate required, measured, tolerance, margin and status for X/Y,
  board thickness, tallest parts above/below, hole centers and diameters.
  Include case walls, standoffs, plug and cable sweep, panel tab remnants
  and tolerances. A missing enclosure dimension leaves fit unverified.
- Ask the builder to check switch reach, visible indicators and cable exit.
  Validate a 1:1 paper print with a known distance before using it for fit.
