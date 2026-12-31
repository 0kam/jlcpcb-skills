Start with “I want a little light that runs on batteries” and finish with a quote for five boards. You’ll use Claude or ChatGPT and KiCad, a free circuit and board design program. You can start in your usual chat.

<nav><a href="#start">Choose a tool</a><a href="#setup">Install KiCad</a><a href="#design">Design</a><a href="#export">Export</a><a href="#quote">Get a quote</a></nav>

## 01　Give your AI the checklist {#start}

A **skill** is a set of instructions your assistant can consult. Inside the folder, `SKILL.md` points to detailed notes and a parts lookup script. Use regular chat to design the circuit. Bring in `jlcpcb-order` when you’re ready to check manufacturing files and order. The detailed notes are in Japanese. The skill asks the assistant to answer in your language.

[Download jlcpcb-order.zip](jlcpcb-order.zip){: .download download="jlcpcb-order.zip"}　[Plain text](jlcpcb-order.txt){: download="jlcpcb-order.txt"}　[Inspect the files](https://github.com/0kam/jlcpcb-skills/tree/main/skills/jlcpcb-order)

### A　Stay in chat

Pick one option. You can skip Git and Python.

- **Easiest** — Attach the plain text file to a conversation. If it opens in your browser, save it or paste its contents. Attach it again in a new chat. Check stock manually.
- **[ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)** — Try Plugins → Skills → Add → Upload from your computer and select the ZIP. Access depends on your workspace plan and settings. If the option is missing or the format is rejected, use plain text.
- **[Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude)** — Enable code execution and file creation in settings. Go to Plugins → Add → Upload plugin and select the ZIP. In older layouts use Customize → Skills → + → Create skill → Upload a skill. Check that it’s enabled.

### B　Work directly on your computer

Claude Code and Codex can read files in a project, make edits and run commands with your permission. You’ll need an eligible account. Create the project in the next section first and back it up.

1. Follow the official instructions for [Claude Code](https://code.claude.com/docs/en/quickstart) or [Codex](https://github.com/openai/codex#installing-and-running-codex-cli) to install the CLI, a program you control by typing in a terminal.
2. Unzip the download. Copy the entire `jlcpcb-order` folder containing `SKILL.md` into the project. Create the parent folders until you have one of these paths. Mac Finder shortcuts are ⌘⇧G to go to a folder and ⌘⇧. to show hidden files.
    - [Claude Code](https://code.claude.com/docs/en/skills) — `.claude/skills/jlcpcb-order/SKILL.md`
    - [Codex](https://developers.openai.com/codex/skills/) — `.agents/skills/jlcpcb-order/SKILL.md`
3. Open Terminal or Windows PowerShell. Type `cd` with a trailing space, drag in your project folder and press Enter. Run `claude` or `codex` and sign in with your Claude or ChatGPT account. Only trust your own project folder.
4. Prefix the prompt below with `/jlcpcb-order` in Claude Code or `$jlcpcb-order` in Codex. If it’s missing from suggestions, check for nested duplicate folders and restart the tool.

**Try this in either route.**

```
Use jlcpcb-order. Which files do I need for a JLCPCB quote for five bare boards? Name the references you used. Don’t send anything externally.
```

Expect one ZIP with Gerbers and drill files. You can skip the parts and placement lists. Check the skill indicator or references too, since a correct answer alone can’t confirm loading.

## 02　Set up KiCad {#setup}

1. Choose Windows, macOS or Linux on the [KiCad download page](https://www.kicad.org/download/). Install the stable release using the Windows installer, Mac disk image instructions or Linux distribution packages. Include symbol libraries for circuit diagrams and footprint libraries for physical mounting patterns.
2. Launch KiCad and accept the default library tables when prompted. Use File → New Project to save `led-demo` in its own folder. For an existing design, open a working copy of the `.kicad_pro` project.
3. In Schematic Editor, press A and search for `Device:LED`. If nothing appears, check the library installation and settings. Press Esc to return.

Already have a checked layout? [Skip to export](#export). In ordinary chat, attach only drawings or screenshots you can share. Chat can’t automatically see your project folder.

## 03　Describe what you want {#design}

Tell the assistant what the board should do, where power comes from, how much space you have and who will solder it. Invite questions about the gaps.

```
I’m a beginner. I want one red LED that lights only while I press a button. Use an external holder for two AA cells, two layers and a board up to 30 × 20 mm. I’ll hand-solder through-hole parts. Ask about missing details like battery chemistry and connections first. Then show a circuit, resistor calculation, part numbers, dimensions and pin connections. Don’t change files or order anything yet.
```

Check the battery voltage range, LED forward voltage and target current, switch terminal pairs and battery polarity against the actual parts and their datasheets. Once you’ve agreed on parts, continue.

```
Help me make a KiCad schematic and layout with these parts. Start with the schematic only. In chat, walk me through the symbols, pin numbers and wiring one step at a time. If you can edit locally, work on the copy and list changed files and how to check them. Wait for me after each stage.
```

1. **Schematic** (`.kicad_sch`). Trace the battery connector, switch, current-limiting resistor, LED and return path. Annotate the parts, assign footprints matching lead spacing and hole sizes, then run the Electrical Rules Checker (ERC).
2. **Board** (`.kicad_pcb`). In PCB Editor, use Tools → Update PCB from Schematic. Draw a closed outline on Edge.Cuts. Allow room for your finger and battery wires, place parts and route every connection. Mark LED and battery polarity on the silkscreen.
3. **Review**. Enter fabrication limits in Board Setup. Run Inspect → Design Rules Checker (DRC). Resolve unconnected items and errors, and understand each warning. Check orientation and fit in 3D and on a full-size printout. Passing these checks cannot guarantee a working circuit.

Follow the [illustrated KiCad tutorial](https://docs.kicad.org/master/en/getting_started_in_kicad/getting_started_in_kicad.html). If stuck, show the assistant the full error and the affected area.

## 04　Export manufacturing files {#export}

1. In PCB Editor, choose File → Plot. Export Gerbers into an empty `fab` folder. Include every copper layer, both solder masks, used silkscreen layers and Edge.Cuts for the outline.
2. Choose Generate Drill Files (Excellon) with the same origin. Check plated and non-plated holes. Overlay the outputs in Gerber Viewer to inspect holes against pads, outlines and text. Zip just these new outputs as `led-fab.zip`.
3. **Only for factory assembly**, also export two separate CSVs. The schematic bill of materials (BOM) identifies parts by designator, value, footprint and supplier C number. The PCB placement list (CPL) gives designator, center X/Y, side and rotation. Exclude hand-fitted parts from both. Match [JLCPCB’s format](https://jlcpcb.com/help).

```
Use jlcpcb-order to review the manufacturing files read-only. Five bare two-layer boards, hand soldered. Check outline, drills and missing layers. Separate evidence, unknowns and fixes. No external uploads. Tell me which screenshots to provide if you can’t open something.
```

> **Check the ZIP name.** Send led-fab.zip to the factory. Keep the skill ZIP, entire project and purchase records out of it. Have someone else review the same revision. Export and check again after changes.

## 05　Stop at the quote {#quote}

1. Upload the manufacturing ZIP yourself on the [JLCPCB quote page](https://cart.jlcpcb.com/quote). Wait for detection to finish. Compare dimensions, layers, thickness, quantity and finish. For this example select five boards with PCB Assembly off. Check the total including shipping.
2. For assembly, turn on PCB Assembly and verify side and assembly quantity. Add BOM and CPL. Check stock, part numbers, pin 1 and polarity for each part in the preview. Pause if anything is unclear.

```
Compare this redacted quote screenshot with my requirements. List mismatches and anything you can’t verify. Don’t save to cart, submit or pay.
```

For a quote you’re done. To order, verify the address and amount, submit and pay yourself. If asked, compare the production files and placement drawing before the displayed deadline and approve them yourself. A reply by email and approval on the website are separate steps.

Unofficial guide. Screens and fees change. Store order numbers and receipts outside public folders. [Back to top](#top)
