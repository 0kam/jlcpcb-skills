# KiCad starter / はじめに

Open this **folder** in ChatGPT desktop with local command access or in Claude Code.
ChatGPT デスクトップアプリでローカル作業ができる場合、または Claude Code で、このファイルがあるフォルダを開きます。

[日本語ガイド](https://0kam.github.io/jlcpcb-skills/ja.html) · [English guide](https://0kam.github.io/jlcpcb-skills/)

> このフォルダの START.md に従い、KiCad の環境を確認してから小さな LED デモを作って。検査結果と図を見せて。外部送信や発注はしないで。

> Follow START.md in this folder. Check the local KiCad setup, run the small LED demo and show the results and images. No uploads or orders.

## Instructions for the local assistant

Use the user's language. Work in this starter folder. If you cannot list local
files and run programs on the user's machine, say so and suggest opening this
folder in the desktop app's local Codex view. Don't simulate the results.

Read `.agents/skills/kicad-design/SKILL.md` and its `references/automation.md`
(or the equivalent under `.claude/skills` for Claude Code). Use the matching
`scripts/kicad.py` with local Python 3.10+. Verify Python and run doctor.
Report missing dependencies before attempting generation.

Choose the requested task only. The small LED example uses demo. The 33-part
LED bar uses bar. The ATtiny202 temperature demo uses sensor. Read the
microcontroller notes and explain both board sides. Do not flash hardware. For the user's own design, agree on the circuit and layout
before build. For existing files use review on a copy. Choose a fresh output
folder. Don't use --fab unless asked. Inspect the reports and images. State
what remains unverified. Do not upload files, order or pay.
