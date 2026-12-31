# 経費申請の書類（見積書と領収書）と支払い

支払いがユーザーの立替で、所属先への経費申請がある場合の手順。支払いの単位ごとに、支払い前の見積書 PDF と支払い後の領収書 PDF が要る。
自分で作った内訳や画面の印刷を「見積書」と呼ばない（代用するときはその旨を書き込む）。

## 見積書

| 支払い | 見積書 | 取り方 |
|---|---|---|
| 基板・実装の注文 | Pro Forma Invoice（PI） | 「Review Before Payment」で送ったあと、注文履歴の「DOWNLOAD」 |
| Global Sourcing の部品 | JLCPCB 発行のものはない | カートと値段の画面を撮り、日付・URL・「JLCPCB 発行の見積書ではない」を書き込んだ PDF（ユーザーが「スクショでもいい」とした）。正式に要るなら JLCPCB に頼むか、国内の商社から所属先の手続きで買って Consign Parts で預ける |

- PI の金額と実際の請求は、送料の端数で ¥1 ほど違うことがある。請求は米ドルで、円は
  カード会社の換算なので、申請額との差をユーザーに伝える。
- 自分の在庫の部品（Global Sourcing、Consign）を使う注文の PI は、Grand Total に
  その部品の額が入り、「PrePaid Amount」で引かれる。**払う額は「Invoice Amount」**。
  経費申請の額は Invoice Amount で、Grand Total ではない。
- Global Sourcing は **1 回ごとの手数料**がある（2026-11 に ¥159）。画面の見積もりより少し高くなる。
  「Awaiting payment」は **1 時間で自動取り消し**なので、決裁が下りてから購入を始める。

## 支払い（ユーザーが行う）

- 保存したカードがあれば「Pay」を押すだけで決済が通る（セキュリティコードも本人認証も
  出なかった、2026-12）。Claude が押すのは、品目・額・支払い方法をユーザーに示して、
  はっきりした返事をもらってから。
- Pay の画面で方式を選ぶ。保存したカードは手数料なし。PayPal（+¥460 ほど）と Google Pay
  （+¥920 ほど）は手数料がかかった（2026-11、約 $580 の注文で）。
- 支払い後、注文は「In Production」、各基板は「Data Preparation」になる。

## 領収書

- 場所: Payments → **Billing** → バッチ番号を押す → 支払いの行の「Details」→
  「Receipt from JLCPCB」→「Download」。支払いごとに 1 枚。追加払い（Supplement、
  例: 面付けの分割費）は別の領収書になる。
- Chrome の拡張から Download を押すと、~/Downloads に `.com.google.Chrome.XXXXXX` という
  隠しファイルで落ちる（2026-12 に成功。中身は PDF。2026-11 は 3 回試して見つけられなかったが、
  隠しファイルを見ていなかった可能性がある）。押す前に目印のファイルを作り、
  `find -newer` で探す。見つからなければ、ダイアログを開いた状態でユーザーに押してもらう。
- 落ちてくる名前は `receipt_<中身>.pdf` など。PDF は画像で、テキストを抜けない。
  `sips -s format png <pdf> --out <png>` で画像にして、宛名（所属先の名前になっているか）、バッチ番号、日時、金額を目で確かめてから移す。
- 置き場所: プロジェクトの git の対象外のフォルダ（例: `docs/purchase/`）に
  `<日付>-jlcpcb-<中身>-receipt-<バッチ番号>.pdf`。引き継ぎ文書にファイル名を書く。
- ほかの書類: Billing の行の「Download」（Invoice）、注文の「Invoice」、
  Add-On Services → Stamped Documents（押印つきの Commercial Invoice / Packing List、出荷後）。

## 関税・消費税

UPS（CPT）では配達時に運送会社へ払う。書類は運送会社から来る。配達ごとに 1 回。
