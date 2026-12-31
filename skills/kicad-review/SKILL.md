---
name: kicad-review
description: >
  Review KiCad schematics and PCB layouts, run ERC/DRC and parity checks,
  verify dimensions and explain 3D views with polarity labels.
  KiCad の設計検査、未配線、筐体干渉、極性・向き、寸法入り完成イメージの確認に使う。
---

# KiCad design review

Reply in the user's language. Review without editing the source unless asked.
For a preview alone, focus on the requested view and its limits. For a full
review identify the exact revision, variant, assembly plan and intended limits.
Ask for missing inputs only when needed. Keep usable partial findings.

When the sibling kicad-design skill is installed and local report generation is
requested, use its scripts/kicad.py review on a working copy as described in
its references/automation.md. Otherwise use the standalone checks below.
Skip writes when the user permits inspection only.

1. **Inspect primary files.** Match .kicad_pro, schematic hierarchy, PCB,
   custom rules and libraries. With attachments only, ask for reports,
   front/back layout and relevant datasheet pages. State what cannot be seen.
2. **Check electrical intent.** Trace supplies, returns and connectors.
   Compare worst-case voltage, current, dissipation and logic levels with
   ratings. Verify exact symbol pin → net → footprint pad → datasheet terminal,
   especially mirrored connectors, diode polarity and IC pin 1.
3. **Check CAD data** using [Checks](references/checks.md). Confirm nets
   actually exist and match the intended circuit. Empty netlists can pass DRC.
4. **Explain fit and orientation** using [Views](references/views.md).
   Distinguish mechanical estimates, CAD measurements and physical tests.
5. **Report** the revision and scope, then blocking findings first. For each
   give reference/location, evidence, consequence, correction and retest.
   Follow with verified items and unknowns. If a required check is missing,
   report the hold and the smallest evidence needed. Don't claim functionality,
   independent review of your own design or readiness from clean checks alone.
   After edits identify stale results and rerun affected checks.
