# jlcpcb-skills

**[English guide](https://0kam.github.io/jlcpcb-skills/) · [日本語ガイド](https://0kam.github.io/jlcpcb-skills/ja.html)**

Build a small LED board with KiCad, Claude or ChatGPT. Follow the guide from your first design prompt to a five-board JLCPCB quote. The guide includes a chat-only route and local setup for Claude Code and Codex.

KiCad の導入から、作りたいものの伝え方、設計の確認、製造データの出力、見積もりまでを LED 基板で試せます。普段のチャットだけでも始められます。

| Stage / 段階 | Skill ZIP | Chat attachment / 添付用 |
|---|---|---|
| Design / 設計相談・KiCad 操作 | [kicad-design](https://0kam.github.io/jlcpcb-skills/kicad-design.zip) | [TXT](https://0kam.github.io/jlcpcb-skills/kicad-design.txt) |
| Review / 検査・寸法・極性 | [kicad-review](https://0kam.github.io/jlcpcb-skills/kicad-review.zip) | [TXT](https://0kam.github.io/jlcpcb-skills/kicad-review.txt) |
| Order / 製造・発注 | [jlcpcb-order](https://0kam.github.io/jlcpcb-skills/jlcpcb-order.zip) | [TXT](https://0kam.github.io/jlcpcb-skills/jlcpcb-order.txt) |

Extract the selected folder into your project’s `.claude/skills/` or `.agents/skills/`. Start with `/kicad-design` in Claude Code or `$kicad-design` in Codex. In chat, attach the corresponding TXT and describe your idea.

まず設計相談から始め、図面ができたら検査、製造データを用意したら発注のスキルを使います。各スキルは単独でも使えます。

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

Install Python 3 and `Markdown==3.8.2`, then run `python3 docs/build.py` from the repository root.
Serve the generated files with `python3 -m http.server --directory _site`. GitHub Actions rebuilds both guides and downloads on pushes to main.

## License

MIT. See `LICENSE`.
