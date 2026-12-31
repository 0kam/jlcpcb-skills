# jlcpcb-skills

**[English guide](https://0kam.github.io/jlcpcb-skills/) · [日本語ガイド](https://0kam.github.io/jlcpcb-skills/ja.html)**

**[Download the local starter / 自動操作スターター](https://0kam.github.io/jlcpcb-skills/kicad-starter.zip)**

**ChatGPT デスクトップアプリ**で ZIP を展開した先の `START.md` があるフォルダを開きます。KiCad 10（ライブラリ込み）と Python 3.10 以上を用意し、「START.md に従って LED デモを実行して」と依頼してください。ローカルのコマンド実行が必要です。通常画面で利用できないときはアプリ内の Codex でフォルダを開いてください。Claude Code にも対応します。

Open the extracted folder containing `START.md` in **ChatGPT desktop** with local command access or in Claude Code. Ask “Follow START.md and run the LED demo.” Install KiCad 10 with libraries and Python 3.10+. If needed, use the local Codex view in the app. Availability depends on [account and workspace settings](https://help.openai.com/en/articles/20001275-agentic-tools-in-chatgpt). No Codex CLI installation is needed for desktop.

| Stage / 段階 | Skill ZIP | Chat attachment / 添付用 |
|---|---|---|
| Design / 設計相談・KiCad 操作 | [kicad-design](https://0kam.github.io/jlcpcb-skills/kicad-design.zip) | [TXT](https://0kam.github.io/jlcpcb-skills/kicad-design.txt) |
| Review / 検査・寸法・極性 | [kicad-review](https://0kam.github.io/jlcpcb-skills/kicad-review.zip) | [TXT](https://0kam.github.io/jlcpcb-skills/kicad-review.txt) |
| Order / 製造・発注 | [jlcpcb-order](https://0kam.github.io/jlcpcb-skills/jlcpcb-order.zip) | [TXT](https://0kam.github.io/jlcpcb-skills/jlcpcb-order.txt) |

For individual downloads, extract the selected folder into your project’s `.claude/skills/` or `.agents/skills/`. Start with `/kicad-design` in Claude Code or `$kicad-design` in Codex. In chat, attach the corresponding TXT and describe your idea.

まず設計相談から始め、図面ができたら検査、製造データを用意したら発注のスキルを使います。各スキルは単独でも使えます。

## KiCad 10 automation / 自動操作

Optional terminal commands for the starter folder. For Claude Code replace `.agents` with `.claude`.
In the source checkout use `skills/kicad-design/scripts/kicad.py`.

```sh
python3 -B .agents/skills/kicad-design/scripts/kicad.py doctor
python3 -B .agents/skills/kicad-design/scripts/kicad.py demo --out led-v1
python3 -B .agents/skills/kicad-design/scripts/kicad.py bar --out bar-v1
python3 -B .agents/skills/kicad-design/scripts/kicad.py sensor --out sensor-v1
python3 -B .agents/skills/kicad-design/scripts/kicad.py build plan.json --out revision-2 --fab
python3 -B .agents/skills/kicad-design/scripts/kicad.py review copy/name.kicad_pcb --out review-1
```

The agent specifies part locations and routes in JSON. The generator supports
rectangular two- and four-layer boards, standard SMD parts on both sides, rectangular copper pours, per-net widths and through vias. Sheet size scales with part count. No autorouter.
See the design skill's `references/automation.md` for constraints.
Inspect all outputs before use. The LED demo is untested in hardware.

AI が配置と配線経路を指定し、スクリプトが KiCad ファイルを作成します。矩形2層・4層、両面の標準 SMD 部品、矩形ベタ、ネット別配線幅、貫通ビアに対応し、部品数に応じて回路図用紙が広がります。汎用自動配線や発注は行いません。LED デモは実機未検証です。

### ATtiny202 temperature indicator / 温度表示基板

[English walkthrough](https://0kam.github.io/jlcpcb-skills/#sensor) · [日本語の手順](https://0kam.github.io/jlcpcb-skills/ja.html#sensor)

The sensor example generates a two-layer board with an NTC divider, UPDI,
GPIO header, rear LED and GND pour. It includes AVR C source. Assembly and
firmware flashing are separate steps. No hardware validation.

「START.md に従って sensor を実行して」と依頼すると、回路図、配線済み基板、両面の画像、配置表と sensor.c が生成されます。実装・書き込み・温度校正は未実施です。

### Verification / 検証範囲

On macOS with KiCad 10.0.5, the 33-part bar and a 101-part variant (50 repeated LED branches) passed ERC, DRC, unrouted and parity checks. A separate four-layer test checked both inner Gerbers for tracks. Ignored rules are listed in summary.json. These checks do not cover complex ICs, hardware operation or the desktop app UI.

macOS・KiCad 10.0.5 で33部品と101部品（LED 回路50組）の検査、別の4層基板で内層2枚の配線出力を確認しました。検査対象外のルールは summary.json を参照してください。複雑な IC、実機動作、ChatGPT デスクトップアプリの画面操作は未検証です。

## jlcpcb-order

It was distilled from real orders made in 2026 (two prototype projects, seven board designs each) and keeps
the pitfalls that were actually hit: rotation offsets that were wrong on most boards, remarks that sent an
order into a review it never came out of, panel tab remnants that kept a board out of its enclosure, and so on.

## What is in it

| File | Contents |
|---|---|
| `SKILL.md` | Rules, the flow in 11 steps, what to record for each order |
| `references/quote-in-chrome.md` | Quoting and submitting an order with browser or manual steps |
| `references/placement-check.md` | Checking part rotation before the order and on the factory's drawing |
| `references/independent-review.md` | Having a second model review the fabrication data, with a prompt template |
| `references/expense-documents.md` | Quote and receipt documents for expense claims, payment |
| `scripts/jlc_lookup.py` | Look up stock and price of parts in the JLCPCB assembly library |

## Notes

- This is not an official JLCPCB, KiCad, OpenAI or Anthropic product.
- Screens, fees and limits are described as they were between September and December 2026. They change.
  Check the current screen and deadlines.
- The skill leaves login, saving to the cart, submitting an order and paying to the user. Keep it that way.
- `jlc_lookup.py` calls the search endpoint that the JLCPCB web site uses. It is not a documented API.

スキルは製造・発注の確認用です。ログイン、カート保存、注文、支払い、製造承認はご自身で操作してください。

## Build the guide

With KiCad installed, run `python3 tests/test_kicad.py -v` for integration checks.

Install Python 3 and `Markdown==3.8.2`, then run `python3 docs/build.py` from the repository root.
Serve the generated files with `python3 -m http.server --directory _site`. GitHub Actions rebuilds both guides and downloads on pushes to main.

## License

MIT. See `LICENSE`.
