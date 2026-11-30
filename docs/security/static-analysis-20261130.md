# 機械検査 — 2026-11-30

点検した commit: `7c6b703`。

| 道具 | 対象 | 結果 | 判定 |
|---|---|---|---|
| shellcheck（`-S style`） | `.githooks/commit-msg` | 0 件 | — |
| semgrep（`--metrics=off`、p/default・p/secrets） | git の追跡ファイル 18 本 | 0 件 | — |
| 正規表現（鍵の形: AWS・GitHub・Slack・Google・OpenAI・秘密鍵、`password`/`token`/`api key`、内部パス `/Users/`・`~/Developer`・iCloud、IP アドレス、メールアドレス） | `git log --all -p --text`（全 17 commit・全 tag） | 秘密情報 0 件。内部パス 0 件。メールアドレスは公開している連絡先と、commit の作者欄のアドレス（→ audit L1） | `password` の当たりはポリシー本文の説明（「PBKDF2 で hash」など）で誤検知 |
| 書庫の一覧（lsar・bsdtar） | 履歴にあるサンプル書庫の全版（7 blob） | エントリは PNG だけ（`__MACOSX`・`.DS_Store` 無し）。tar と tzst のエントリにローカルのアカウント名・グループ名（→ audit L2） | — |
| PNG のチャンク | 上の書庫の PNG 全部 | eXIf はピクセル寸法だけ。tEXt・iTXt・tIME 無し | 安全 |
| pdfinfo・strings | `Skopeion-Sample.pdf` | Producer（macOS の版）と作成日時だけ。Author・Title・XMP 無し | 低すぎて指摘にしない |
| `git log --format=%B` | 全 commit メッセージ | 内部パス無し。tag `skopeion-sample-files` の commit に Claude の co-author トレーラが 1 件（秘密ではない。履歴の書き換えが要るので扱いは持ち主） | 指摘にしない |
