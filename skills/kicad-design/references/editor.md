# KiCad walkthrough

Match the installed version and UI language. Give beginners one operation at a
time. Identify the active editor before naming a menu or shortcut.

1. Project Manager → File → New Project. Use a dedicated folder. Keep the
   project, schematic, board and local libraries together. In Schematic Editor,
   A opens symbol search. If empty check the symbol library table.
2. Place symbols, wire pins (W), mark intentional unused pins, label supplies
   and returns, annotate and assign footprints. Inspect footprint pad numbers
   and hole sizes. Run Inspect → Electrical Rules Checker. Investigate missing
   drivers before adding any power flag. Don't suppress errors for a clean report.
3. PCB Editor → Tools → Update PCB from Schematic (F8). Inspect proposed
   changes, especially deletions. Enter approved stackup and manufacturer
   limits in Board Setup. Draw a closed Edge.Cuts contour and intended cutouts.
4. State mm, origin, axes and viewing side. Draw keepouts and mounting holes.
   Place fixed connectors, switches, indicators and other case interfaces first.
   Include plug insertion, wire bend, fingers, fasteners and lid. Then group
   functional blocks, decoupling and return paths. Use M to move, R to rotate.
   Show a placement table with reference, center or anchor, X/Y, angle, side,
   height and nearest clearance. If no size was supplied propose a measured
   envelope with margin. If constrained, show shortfalls before moving fixed parts.
5. Route (X), refill zones (B), run Inspect → Design Rules Checker, open
   View → 3D Viewer (Alt+3). Check the underside too. Confirm model assignment
   in footprint properties if parts disappear. Never infer connections from 3D.
