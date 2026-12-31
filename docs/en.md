**Run KiCad locally with ChatGPT desktop or Claude Code.** Start with a push-button LED board. Generate an editable schematic, a routed board, check reports and 3D views in one run.

[Download kicad-starter.zip](kicad-starter.zip){: .download download="kicad-starter.zip"}　[Inspect the source](https://github.com/0kam/jlcpcb-skills/tree/main/skills)

<nav><a href="#setup">Setup</a><a href="#start">Run the demo</a><a href="#sensor">Sensor board</a><a href="#design">Your design</a><a href="#review">Preview & checks</a><a href="#export">Export</a><a href="#quote">Quote</a></nav>

## 01　Set up your computer {#setup}

1. Install [KiCad 10](https://www.kicad.org/download/) for your OS. Include symbols (circuit diagrams), footprints (physical mounting patterns) and 3D models. Accept the default library tables at first launch.
2. Install [Python 3.10 or newer](https://www.python.org/downloads/). No extra packages are required. Your assistant can check the version in the next step.
3. Install [ChatGPT desktop](https://chatgpt.com/download/) or [Claude Code](https://code.claude.com/docs/en/quickstart) on that computer and sign in.
4. Extract the starter ZIP. Locate the `my-pcb` folder containing `START.md` and `README.md`. Keep the whole folder together. The instructions (skills) and programs are in hidden subfolders.

## 02　Run the LED demo {#start}

### ChatGPT desktop

1. Use Open Folder to select `my-pcb`. Choose Work if you see separate Chat and Work tabs. Attaching files alone does not give access to local programs.
2. Paste the request below. Check the working folder and proposed commands before allowing file access and local execution. You can stay in the app.
3. If local folders or execution are unavailable, select **Codex** from the app menu. Open the same folder locally and repeat the request. No separate Codex CLI installation is required.

[Local access](https://help.openai.com/en/articles/20001275-agentic-tools-in-chatgpt) depends on your plan and workspace settings. On web or mobile you can plan with the text downloads at the end of this guide and continue on a computer.

### Claude Code

In Terminal or PowerShell type `cd` followed by a space, drag in `my-pcb` and press Enter. Run `claude` and prefix the prompt with `/kicad-design`.

### First request

```
Read START.md in this folder and check local Python and KiCad. If kicad-design doctor succeeds, run the small LED demo in led-v1. Explain the findings and ignored rules. Show the schematic and 3D images. No uploads or orders.
```

**What should I see?** Open `led-v1/board.kicad_pro` in KiCad to edit the schematic and board. Look for `schematic.pdf`, `top.png`, `bottom.png` and `angle.png`. In `summary.json` expect four nets, zero ERC, DRC, unconnected and parity findings, and false for plan mismatch.

**Troubleshooting** — If skills are missing, restart in the folder with the README and hidden directories. Set `KICAD_CLI` to the absolute executable path if discovery fails. Install any libraries missing from doctor. Each run requires a new folder such as `led-v2` to avoid overwriting existing work. Run one job at a time on the same computer.

### Try a 33-part LED bar

[![Sixteen LED and resistor pairs with a power connector](led-bar.png)](led-bar.png)

```
Follow START.md and run kicad-design bar in bar-v1. Explain the supply and return paths using both board views and the schematic. No uploads.
```

This 87 × 21 mm example uses 16 LEDs, 16 resistors and one power connector. Expect 18 nets, 16 through vias and an A3 schematic. Copy the generated `plan.json` to adapt it. Check supply, current and resistor values against actual parts.

## Build a temperature indicator {#sensor}

[![Front with ATtiny202, thermistor and programming header](sensor-top.png)](sensor-top.png)
[![Rear ground pour with R2 and the K mark for LED D1](sensor-bottom.png)](sensor-bottom.png)

**A 32 × 26 mm two-layer board.** The resistance of TH1 falls as it warms. The MCU reads the divider and switches the rear red LED on around 30 °C and off around 28 °C. The gap prevents flicker near the threshold.

```
Follow START.md and run kicad-design sensor in sensor-v1. Show the supply and programming header, signal path, rear GND pour and LED polarity. Provide firmware source only. Do not flash or order.
```

- **Front** — U1 is an [ATtiny202 in 8-pin SOIC](https://ww1.microchip.com/downloads/en/DeviceDoc/ATtiny202-402-AVR-MCU-with-Core-Independent-Peripherals_and-picoPower-40001969A.pdf#page=13). Pin 1 is upper left. R1 is 10 kΩ, TH1 is a 10 kΩ NTC at 25 °C (B3950) and C1 is 100 nF.
- **Headers** — From the top, J1 carries regulated 3.3 V, UPDI programming data and GND. No regulator or reverse polarity protection. Use only one supply. J2 exposes PA1, PA2 and PA3 from left to right. Use J1 for ground.
- **Back** — R2 is 1 kΩ. K marks the cathode of the red LED D1. A copper pour carries GND. Check that D1 and R2 are on the bottom in `placement.csv`. Check vendor rotation before assembly.
- **Bring-up** — Compile the generated `sensor.c` for AVR and use a compatible UPDI programmer. See [parts, wiring and build instructions](https://github.com/0kam/jlcpcb-skills/blob/main/skills/kicad-design/references/microcontroller.md). Temperatures are nominal estimates. This uncalibrated prototype has not been tested in hardware. Do not use it for protection.

## 03　Describe what you want {#design}

Tell the assistant what the board should do, where power comes from, how much space you have and who will solder it. Invite questions about the gaps.

```
Use kicad-design. I’m a beginner. I want one red LED that lights only while I press a button. Use an external holder for two AA cells, two layers and a board up to 30 × 20 mm. I’ll hand-solder through-hole parts. Ask about missing details like battery chemistry and connections first. Then show a circuit, resistor calculation, part numbers, dimensions and pin connections. Don’t change files or order anything yet.
```

### Bare PCB or PCBA?

- **Bare PCB** — Source and solder parts yourself. A good option for practicing with through-hole parts like these if you have the tools.
- **PCBA** — Consider factory assembly for tiny parts or if you lack tools. Check whether through-hole switches and headers are included.
- **Mixed** — Have the factory fit tiny parts and solder large connectors yourself. Assign every reference to factory, hand fitting or unpopulated.

```
I need five completed boards. Ask about tools, experience and budget. Compare hand assembly, PCBA and a mix, including parts, tools, setup and shipping. Flag unknown costs. Choose parts to suit the agreed method.
```

Check the battery voltage range, LED forward voltage and target current, switch terminal pairs and battery polarity against the actual parts and their datasheets. Once you’ve agreed on parts, continue.

```
Use kicad-design to write our agreed design to my-plan.json. Check actual library pins and drill sizes. Show a dimensioned placement proposal. After I confirm, specify track paths, run build into prototype-v1 and check the results. Identify unsupported requirements.
```

The agent specifies locations and track paths. The generator scales the schematic grid and paper with part count. It supports rectangular two- and four-layer boards, standard SMD parts on either side in 90° steps, one rectangular pour per copper layer, per-net widths and through vias. Use non-derived single-unit symbols. No general autorouting, multiple pours per layer or complex outlines. [Plan format and limitations](https://github.com/0kam/jlcpcb-skills/blob/main/skills/kicad-design/references/automation.md)

### Inspecting or editing in KiCad

1. **Schematic** (`.kicad_sch`). Trace the battery connector, switch, current-limiting resistor, LED and return path. Annotate the parts, assign footprints matching lead spacing and hole sizes, then run the Electrical Rules Checker (ERC).
2. **Board** (`.kicad_pcb`). In PCB Editor, use Tools → Update PCB from Schematic. Draw a closed outline on Edge.Cuts. Allow room for your finger and battery wires, place parts and route every connection. Mark LED and battery polarity on the silkscreen.
3. **Review**. Enter fabrication limits in Board Setup. Run Inspect → Design Rules Checker (DRC). Resolve unconnected items and errors, and understand each warning. Check orientation and fit in 3D and on a full-size printout. Passing these checks cannot guarantee a working circuit.

Follow the [illustrated KiCad tutorial](https://docs.kicad.org/master/en/getting_started_in_kicad/getting_started_in_kicad.html). If stuck, show the assistant the full error and the affected area.

## Check the size and appearance {#review}

Open View → 3D Viewer in PCB Editor. Look straight down for polarity and from an angle for height and finger access. Select an image to enlarge it.

[![Top view with battery header left, button center, LED right and resistor below](led-top.png)](led-top.png)
[![Angled view showing LED and header height](led-angle.png)](led-angle.png)

**30 × 20 mm placement study, viewed from above.** The proposed J1 battery header has + above −. D1 has K (cathode) on the left and A (anode) on the right. SW1 is the button and R1 limits current. Verify the actual parts against their pin diagrams.

> These are actual renders of the routed demo. The 330 Ω resistor and generic footprints are examples. Operation and fit have not been tested physically. Even an empty netlist can yield zero DRC findings, so verify the connections and net count too.

For an existing design, copy the whole project including matching `.kicad_pro`, `.kicad_sch` and `.kicad_pcb` files. Give the agent the copied board path and request review mode.

```
Use kicad-review without changing my design. Check schematic parity, ERC, DRC, unrouted connections and exclusions. Label supply +/−, LED K/A and IC pin 1 on 3D views with evidence. Mark unknowns with ?. Compare outline, holes, height and plug clearance with my requirements. If rendering is unavailable, tell me which screenshots to share.
```

Provide enclosure dimensions too. Measure in PCB Editor and verify the scale of any full-size print with a ruler.

## 04　Export manufacturing files {#export}

**Automatic export** — Only use this when the plan is current. Reported warnings, errors, exclusions and connection mismatches block the ZIP. Inspect ignored rules separately.

```
Use kicad-design to build my-plan.json with --fab in a fresh fab-v1 directory. Inspect board-fab.zip. No uploads.
```

**Edited the board in KiCad?** Regenerating from JSON omits manual edits. Check the latest saved revision and export it directly as follows.

1. In PCB Editor, choose File → Plot. Export Gerbers into an empty `fab` folder. Include every copper layer, both solder masks, used silkscreen layers and Edge.Cuts for the outline.
2. Choose Generate Drill Files (Excellon) with the same origin. Check plated and non-plated holes. Overlay the outputs in Gerber Viewer to inspect holes against pads, outlines and text. Zip just these new outputs as `board-fab.zip`.
3. **Only for factory assembly**, also export two separate CSVs. The schematic bill of materials (BOM) identifies parts by designator, value, footprint and supplier C number. The PCB placement list (CPL) gives designator, center X/Y, side and rotation. Exclude hand-fitted parts from both. Match [JLCPCB’s format](https://jlcpcb.com/help).

```
Use jlcpcb-order to review the manufacturing files read-only. Five bare two-layer boards, hand soldered. Check outline, drills and missing layers. Separate evidence, unknowns and fixes. No external uploads. Tell me which screenshots to provide if you can’t open something.
```

> **Check the ZIP name.** Send board-fab.zip to the factory. Keep the skill ZIP, entire project and purchase records out of it. Have someone else review the same revision. Export and check again after changes.

## 05　Stop at the quote {#quote}

1. Upload the manufacturing ZIP yourself on the [JLCPCB quote page](https://cart.jlcpcb.com/quote). Wait for detection to finish. Compare dimensions, layers, thickness, quantity and finish. For this example select five boards with PCB Assembly off. Check the total including shipping.
2. For assembly, turn on PCB Assembly and verify side and assembly quantity. Add BOM and CPL. Check stock, part numbers, pin 1 and polarity for each part in the preview. Pause if anything is unclear.

```
Compare this redacted quote screenshot with my requirements. List mismatches and anything you can’t verify. Don’t save to cart, submit or pay.
```

For a quote you’re done. To order, verify the address and amount, submit and pay yourself. If asked, compare the production files and placement drawing before the displayed deadline and approve them yourself. A reply by email and approval on the website are separate steps.

Unofficial guide. Screens and fees change. Store order numbers and receipts outside public folders. [Back to top](#top)

## Individual downloads

The starter includes all three. For discussion in ordinary chat attach a plain text version. It contains no scripts.

**Design, parts and KiCad help**<br>
[kicad-design.zip](kicad-design.zip){: .download download="kicad-design.zip"}　[Plain text](kicad-design.txt){: download="kicad-design.txt"}　[Source](https://github.com/0kam/jlcpcb-skills/tree/main/skills/kicad-design)

**Checks, dimensions and 3D views**<br>
[kicad-review.zip](kicad-review.zip){: .download download="kicad-review.zip"}　[Plain text](kicad-review.txt){: download="kicad-review.txt"}　[Source](https://github.com/0kam/jlcpcb-skills/tree/main/skills/kicad-review)

**Manufacturing files, quotes and orders**<br>
[jlcpcb-order.zip](jlcpcb-order.zip){: .download download="jlcpcb-order.zip"}　[Plain text](jlcpcb-order.txt){: download="jlcpcb-order.txt"}　[Source](https://github.com/0kam/jlcpcb-skills/tree/main/skills/jlcpcb-order)
