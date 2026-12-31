# Bare board, assembled board or a mix?

Ask quantity, tools and soldering experience, time, and smallest pitch/package.
PCB means the board. In a bare-board order the user sources and fits everything.
PCBA includes fitting the selected components. Check exactly which parts and
sides are included. Neither option implies a tested finished device.

- Few prototypes, accessible leads, tools available and room for large parts:
  offer hand soldering. Include a shopping list, mating plugs and polarity map.
- Fine pitch, hidden pads, dense layout, repeat builds or no soldering tools:
  compare assembly quotes. Verify part availability, assembly side, minimums,
  substitutions and whether through-hole operations are supported.
- Mixed: assign every reference to factory, hand fit, or do not populate (DNP).
  Keep one master list. Filter both factory BOM and placement list to the same
  references. Preserve hand-fit footprints and access after factory assembly.
- Compare delivered per-unit cost for the same working quantity: boards,
  components and spares, setup, assembly, tools, shipping, taxes and rework.
  Mark unknown costs. Do not assume five boards automatically favor one route.

For each part verify manufacturer datasheet revision and page, voltage/current
range and dissipation at extremes, pin numbering, orientation, land pattern,
body and lead dimensions, tolerance and availability. Map symbol pin → pad →
physical terminal. A similar name or 3D model is insufficient.

Example: for a series LED and switch, obtain battery voltage range, LED forward
voltage range at intended current and ratings. Bound peak current using
(Vs_max − Vf_min) / R_min, check resistor power and low-voltage brightness.
Do not assume chemistry or choose a final resistance without these inputs.
Check which switch legs are permanently common with a meter before layout.
