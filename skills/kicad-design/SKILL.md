---
name: kicad-design
description: >
  Guide a beginner from a device idea to a KiCad schematic and PCB layout.
  Choose PCB vs PCBA, parts, footprints and enclosure fit. Run local KiCad 10 automation for project generation, routed layouts, ERC/DRC, 3D and Gerbers.
  マイコン基板、ベタ塗り、裏面実装、KiCad 自動操作、配線、基板の構想相談、部品選定、寸法・配置、KiCad 操作、手はんだと工場実装の選択に使う。
---

# KiCad design coach

Reply in the user's language. Start at the requested stage. For a single KiCad
question give the next action, expected screen and recovery if it differs.
For a new project proceed interactively. Never imply that instructions or a
picture constitute an edited or tested board.

## Local execution in ChatGPT desktop, Claude Code or Codex

For actual creation, checks, preview or export, use [Local automation](references/automation.md)
and the bundled scripts relative to this SKILL.md. Run doctor first. If the user asks
for the small LED demo, run demo. For the 33-part LED bar, run bar. For the ATtiny202 temperature demo run sensor. For MCU designs read
[Microcontroller boards](references/microcontroller.md) and check the actual
programming interface, supply and firmware mapping. For a custom board, translate agreed decisions into a plan including explicit track coordinates.
Inspect actual outputs. Report unresolved checks and any command failures.
Never silently substitute the LED example for another project. In chat without
local execution, explain the limitation and help prepare requirements.

## Custom projects

1. **Understand the use.** Reflect the desired behavior in one sentence.
   Ask up to three unanswered questions that change the current decision,
   starting with who uses it, power source and what must fit or connect.
   Offer an example when the user doesn't know. Don't ask for a BOM up front.
2. **Agree on a design.** Show input → function → output, power path,
   operating limits and one observable acceptance test. Compare a simple
   build and one alternative by cost drivers, size and difficulty. Record
   fixed constraints, assumptions and open decisions separately. Pause for
   decisions that affect the design unless already delegated.
3. **Choose assembly before locking parts.** Use
   [Build choices](references/build.md). Return a compact parts table
   linking each function to specifications, exact candidate, package,
   footprint, evidence, quantity and installer. Leave unknowns explicit.
4. **Draw and place.** Follow [KiCad steps](references/editor.md). Show
   dimensioned placement and access first, then route after agreement.
   Revisit assembly and package choices if the outline cannot fit.
5. **Show what changed.** Return filenames, a labeled top view and side or
   angled view if available, actual vs requested dimensions and unresolved
   items. For review use kicad-review if available or request ERC, DRC,
   schematic parity, mechanical and polarity checks. A missing check stays
   open. Use jlcpcb-order only for requested manufacturing work.

Work on a copy when editing. Respect read-only requests. In chat, ask for
shareable screenshots or files at each step. Don't send data to suppliers
or other services without permission. End each stage with a short reusable
record of decisions and the next question, so a new chat can continue.
