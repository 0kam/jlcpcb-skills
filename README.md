# jlcpcb-skills

A [Claude Code](https://claude.com/claude-code) skill for ordering PCBs and PCB assembly (PCBA) from JLCPCB.

`skills/jlcpcb-order/` walks through the whole flow: fabrication data, stock check, an independent review,
the quote in the browser, the placement preview, the pro forma invoice, payment, receipts, confirming the
factory's production files and placement drawing, and delivery. It is written in Japanese.

It was distilled from real orders made in 2026 (two prototype projects, seven board designs each) and keeps
the pitfalls that were actually hit: rotation offsets that were wrong on most boards, remarks that sent an
order into a review it never came out of, panel tab remnants that kept a board out of its enclosure, and so on.

## What is in it

| File | Contents |
|---|---|
| `SKILL.md` | Rules, the flow in 11 steps, what to record for each order |
| `references/quote-in-chrome.md` | Quoting and submitting an order with Claude in Chrome |
| `references/placement-check.md` | Checking part rotation before the order and on the factory's drawing |
| `references/independent-review.md` | Having a second model review the fabrication data, with a prompt template |
| `references/expense-documents.md` | Quote and receipt documents for expense claims, payment |
| `scripts/jlc_lookup.py` | Look up stock and price of parts in the JLCPCB assembly library |

## Install

    git clone https://github.com/0kam/jlcpcb-skills.git
    ln -s "$PWD/jlcpcb-skills/skills/jlcpcb-order" ~/.claude/skills/jlcpcb-order

Uploading files to JLCPCB needs the Claude in Chrome extension.

## Notes

- This is not an official JLCPCB or Anthropic product, and it is not affiliated with either.
- Screens, fees and limits are described as they were between September and December 2026. They change.
  Trust the screen in front of you and correct the skill.
- The skill leaves login, saving to the cart, submitting an order and paying to the user. Keep it that way.
- `jlc_lookup.py` calls the search endpoint that the JLCPCB web site uses. It is not a documented API.

## 日本語

JLCPCB への基板製造・実装の発注を、製造データの準備から、見積もり、配置の角度の確認、見積書（PI）、
支払い、領収書、製造中の配置図の確認、到着まで通して進めるための Claude Code のスキルです。
2026 年の実際の発注で踏んだ落とし穴を残してあります。画面や料金は当時のものです。

## License

MIT. See `LICENSE`.
