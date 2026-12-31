# 見積もりと注文の送信（Claude in Chrome）

## 道具

- Chrome の拡張のツールは ToolSearch で 1 回にまとめて読み込む:
  `select:mcp__claude-in-chrome__tabs_context_mcp,mcp__claude-in-chrome__navigate,mcp__claude-in-chrome__computer,mcp__claude-in-chrome__read_page,mcp__claude-in-chrome__tabs_create_mcp,mcp__claude-in-chrome__file_upload,mcp__claude-in-chrome__javascript_tool,mcp__claude-in-chrome__form_input,mcp__claude-in-chrome__find,mcp__claude-in-chrome__get_page_text,mcp__claude-in-chrome__read_network_requests`
- 拡張がつながらない（`list_connected_browsers` が空）ときは、ユーザーに Chrome の Claude の
  サイドパネルを開いてもらう。作業の途中で切れることもあるが、JLCPCB は途中の状態を
  保存しているので、つなぎ直せば続きから進められる。
- ログインが切れていたら、ユーザーにログインしてもらう（パスワードは扱わない）。
- ボタンは `javascript_tool` で文字から探して押すと往復が減る（「ENIG」「0.8mm」
  「LeadFree HASL」「Standard」「Top Side」、PCB Assembly のスイッチは `class*=switch`、
  NEXT は `/^\s*next\s*$/i`）。

## 手順（基板 1 枚につきタブ 1 枚）

1. `https://cart.jlcpcb.com/quote` → ガーバーの zip を `file_upload` で上げる。
2. **「Detected N layer board」が出るまで待つ。** 解析の前に条件を触ると、解析後に元へ戻る。
   解析は 30 秒以上かかることがあり、アップロード表示が 96% で止まって見える。通信の記録で
   `analysisGerber` が繰り返し呼ばれていれば解析中。
3. 条件（層数、板厚、表面処理、枚数、面付けなら Panel by Customer と Different Design の数）。
4. PCB Assembly を入れる → PCBA Type（Economic / Standard）、Assembly Side、PCBA Qty。
   Standard の 2〜4 枚は「Custom Qty」欄。クリックと入力で入らないことがあるので
   `form_input` で入れ、JS で値を確かめる。
5. NEXT → **「PCBA Type / Assembly Side / PCBA Qty」の要約を必ず読む。** 何もない所の
   クリックが「Assemble bottom side」に当たり、裏面実装になったことがある。
6. NEXT → BOM と CPL を上げる。
7. 部品表の画面: 選択が外れている行を調べる。
   - 在庫切れ（shortfall）→ 互換品に替えて BOM を直す。
   - 「実装が難しい部品」→ 手で印を付ければ選べる（審査が増えることがある）。
   - 面付けで「multiple types of parts」→ 同じ部品なら手で印を付ける（数量 0 になっている）。
   - 「Standard Only」の表示 → Economic では実装できない。
8. 配置プレビュー → `references/placement-check.md`。直したら Bill of Materials のタブの
   「Upload BOM/CPL」で配置表だけ上げ直せる。
9. 「Confirm Parts Placement」を Yes にする。出るダイアログで「Do not confirm automatically」に
   印を付ける（工場の配置図を自分で確かめるため）。製造ファイルの確認（Confirm Production file）も
   Yes にしておくと、工場のガーバーと照合できる。
10. Quote & Order の手前で金額を記録する。カートへの保存はユーザーの指示があってから。

## カートから送信まで（ユーザーの指示があってから）

- 「Product Description」の選択が要る。研究用の試作は
  「Reserch\Education\DIY\Entertainment / Development Board - HS Code 847330」を選んできた。
- 備考は「Remark」の鉛筆（Assembly Remark と PCB Remark）。**基本は空のまま。**
- 届け先: 既定の住所が意図した届け先と違うことがあるので、毎回見直す。
- 配送: UPS（Worldwide Express Saver）が安い（2.3 kg で ¥1,562、DHL は ¥5,649 だった）。
  UPS は「Company Name (Abbreviation)」（35 文字まで）が必須。
- 支払いの方式: 経費申請に PI が要るなら「**Review Before Payment**」で送る。
  （Pay Directly は PI が出る前に支払いへ進む。）
- 送ったら注文履歴から PI の「DOWNLOAD」。ダウンロードに時間がかかる（押してすぐには
  ~/Downloads に出ない）。ファイル名は invoice_JLCPCB.pdf。置き場所に名前を付けて移す。
  Chrome の拡張から押すと、~/Downloads に `.com.google.Chrome.XXXXXX` という隠しファイルの
  まま止まることがある（2026-12）。しばらくすると `invoice (N).pdf` の名前に変わる。
  押す前に目印のファイルを作り、`find -newer` で新しいものを探す。`file` で PDF と確かめ、写して使う。ロゴの画像だけ
  読み込めず、ロゴなしの PDF になることもある（コンソールに「Error loading image」）。
  ロゴ入りが要るなら、ユーザーに「PRINT」から PDF に保存してもらう。
- **基板の最少は 5 枚。実装の枚数を減らすと、基板のみの板が余り、PI に「基板のみ」の行が出る。**
  全部に実装しても差は小さいことがある（ある基板で 3 枚 → 5 枚が 約 ¥2,500）。
  送る前に、全数実装の見積もりも並べてユーザーに見せる。送ったあとで枚数を変えると、
  取り消し（理由「Wrong specifications」）→ 送り直し → PI の取り直しになる。
- **「見積書を出して」は PI のこと。** 画面の見積もり額を報告して終わりにしない。PI は
  送信のあとにしか出ないので、「見積書」と言われたら送信まで進める依頼かを最初に確かめる。
- チェックアウトの既定は、配送が DHL になっていることがある。毎回見直す。
- Global Sourcing で取り寄せた自分の在庫の部品は、部品表に C 番号を書けば
  「My Parts / Global Sourcing Parts」から自動で割り当てられる（費用 0）。ただし
  **形（フットプリントとモデル）は支払いのあとに JLCPCB が作る**ので、配置プレビューには
  仮の印しか出ず、向きは確かめられない（実装が 1 日延びる）。向きは支払い後の配置図で見る。

## その他

- LCSC のデータシートの URL（lcsc.com/datasheet/...）は HTML が返る。中にある
  `datasheet.lcsc.com/datasheet/pdf/<hash>.pdf` を curl で取る。
- 部品の検索 API は `scripts/jlc_lookup.py`（POST
  `https://jlcpcb.com/api/overseas-pcb-order/v1/shoppingCart/smtGood/selectSmtComponentList`）。
- 予備の発注先: NextPCB（DigiKey の価格を自動で引く）、国内なら P板.com。
