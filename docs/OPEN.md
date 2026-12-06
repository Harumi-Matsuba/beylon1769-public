# 未解決

English: [OPEN.en.md](OPEN.en.md)

## 読めなかった群（`[ ]`）と推定の群（`{ }`）
数は表の番号、その後が表の値。前後の文は `READING.md`。

- **no. 38**
  - [ ] 31群：1047、769、133 circonstance、3 correspondant、845 refus、30 di、987 jusque、74 e、636 est、87 du、1152 res、822 ho、487 personne、245 ses、874 ition、743 x、579 quel、240 e、765 pro、638 v、80 ve、765 pro、107 cour、685 se、1136 les、652 ten、368 g?、40 je、436 nécessité、804 fa、240 e
  - { } 6群：878 in ×3、818 in ×2、1167 M.
- **no. 39**
  - [ ] 18群：1047、769、614 Madrid、346 plu、410 ma、437 pi、1188 ment、553 he、494 sans、1152 res、357 import、320 délibre、501 attention、167 ble、30 di、484 ger、79 sensible、695 j'ay
  - { } 3群：818 in ×2、878 in
- **no. 40**
  - [ ] 8群：1047、20 rent、463 op、173 r、1160 bien、61 seur、1185 tion、705 ra
  - { } 1群：818 in
- **no. 41**
  - [ ] 39群：冒頭の8群（1040 ce、73 Flandre、88 Hollande、143 M. le Cte de Modène、97 ex、1014 Venise、37 satisfa、886 difficil。区切りの印がなく、平文の前置きか空字か分からない）、213 manifeste、418 précaution、769、963 qua、256 Westph.、22 zi、1026 M. le Cte de Broglie、945 idée、984 veu、74 e、26 tout、859 com、947 bas、1132 vont、585 quatre、196 et、38 nt、64 il、620 dans、990 l ×2、525 es ×2、1006 Saison、948 fort、350 va、134 asses、11 general、874 ition、355 verité、1164 sur
  - { } 18群：Vrillière の綴り（301 975 150 987 263 74）、1048 b、267 re、263 er、1167 M. ×2、507 ae、818 in、704 peu ×2、boudez（163 bo 758 v? 50 des）
- **no. 42**
  - [ ] 3群：841 Decembre（表の最後の番号）、770 zé?（autorisé の所）、812 r（「j'en ai [r] ouvert」）
  - { } 1群：488 Louis（au p{lus} tôt）

## 表の値で残っていること
- 1047（38〜40 の書き出し）：表では空欄。769（年の数字の所）：表では m。
- 368：画像は飾りのある C か G。文脈（intercepté・suppose）は p を求める。
- 378：文脈は quittant で、表の値（p）も2つ目の読み（r）も合わない。
- 1167：表では est,es。書き手は M. に使っているとみる（1166 が m）。推定として扱う。
- 488：表では Louis、文脈は plus（no. 42）。770：表で読めない（autorisé の所）。
- 画像 24 の表の値のうち、2つの独立の読みと割れて画像を見ていないもの：9・683・761・1104。ほかに、片方の読みとだけ割れたもの（`python3 src/compare_key.py image24 second/key_*/image24_col*.tsv` で一覧が出る）。

## 本文の書き起こしで残っていること
- Codex と Sonnet の書き起こしが割れた所のうち、39・40 の大半と 41 の一部は、画像で見ていない（`python3 src/compare_body.py second/body_codex/no39.txt second/body_sonnet/no39.txt -v`）。
- no. 42 の 12行目6群目（783/785）は画像で見ていない。

## 資料で見ていないもの
- DECODE データベースには F 474 の記録がある（R5156〜R5168）。中身（表の書き起こしの有無）は見ていない。
- パリの外務省文書館（Correspondance politique Suède、1768〜71）の控え・符号表は見ていない。平文の控えがあれば、較正に使える。

## 推定
- 38・41 の差出人（abbé du Prat）、38・39 の年（1769）、41 の時期（1771年の春）、42 の時期（1770年12月より前）は、中身からの推定。
- no. 41 の「Ne pouvant」の繰り返しは、ページの境の見出し語（catchword）とみる。
- 「Barthélemy」は、1768〜71年にストックホルムの仏大使館にいた書記官 François Barthélemy とみる。
