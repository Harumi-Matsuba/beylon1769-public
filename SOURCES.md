# 資料

English: [SOURCES.en.md](SOURCES.en.md)

## 原本（Uppsala universitetsbibliotek）
- Gustavianska samlingen F 525「Brev till Jean François Beylon」。Alvin：https://www.alvin-portal.org/alvin/view.jsf?pid=alvin-record:270080
  - nos. 38〜42：画像 167〜186（手紙ごとの画像は `docs/METHOD.md` §1）
  - 159：表紙「36–42 Lettres du Duc de Choiseul」。160（no. 36）・164（no. 37、Paris le 20 avril 1770、署名 le Duc de Choiseul）は平文
  - 100：暗号名の一覧（Le Roy de France＝Benoit など）。数字の表ではない
- Gustavianska samlingen F 474「Grön portfölj med chiffre-klaver」。Alvin：https://www.alvin-portal.org/alvin/view.jsf?pid=alvin-record:164482
  - 画像 24：数→平文の表 1〜1200（nos. 38〜41 の鍵）
  - 画像 18：平文→数の表 210〜841（no. 42 の鍵）
  - 合わなかった表：画像 3・11・16・17・20・26

画像は 2026年12月6日に Alvin で見た。このリポジトリには入れていない。

## 先行の記録
- Daniel Bourdeau, Cyphersolver（https://github.com/dbourdeau/cyphersolver）。手がかり 3997（`research/leads.json`、`research/dudout_leads_2026-11-25b/`、`research/vetting_2026-12-05_nordic_german/`）。2026-12-06 06:33 UTC の版（ccb1c7b）を見た。
- 同じ台帳の `research/scandinavia/README.md` は、F 474 を DECODE の記録 R5156〜R5168 として挙げている。

## 2026年12月6日に先行の読みを探した先
- 上の台帳の全体（所蔵記号・人名で検索）と、issue・プルリクエスト
- Cryptiana の未解読一覧（https://cryptiana.web.fc2.com/code/unsolved.htm、Last-Modified 2026-11-28）
- Cryptoole（https://cryptoole.satoru.net/）の全3196件
- GitHub のリポジトリ検索とコード検索（Beylon、Gustavianska、暗号文の群「1047 410 89 1121」など）
- ウェブ検索

## 対照に使った仏語のテキスト
Project Gutenberg の3冊（Candide #4650、Le comte de Monte-Cristo 第1巻 #17989、George Sand, Correspondance 第3巻 #13838）。リポジトリには入れていない。`src/get_corpus.sh` で取れる。
