# Open points

日本語: [OPEN.md](OPEN.md)

## Unread groups (`[ ]`) and guessed groups (`{ }`)
Number in the table, then the table value. Context in `READING.en.md`.

- **No. 38**
  - [ ] 31 groups: 1047, 769, 133 circonstance, 3 correspondant, 845 refus, 30 di, 987 jusque, 74 e, 636 est, 87 du, 1152 res, 822 ho, 487 personne, 245 ses, 874 ition, 743 x, 579 quel, 240 e, 765 pro, 638 v, 80 ve, 765 pro, 107 cour, 685 se, 1136 les, 652 ten, 368 g?, 40 je, 436 nécessité, 804 fa, 240 e
  - { } 6 groups: 878 in ×3, 818 in ×2, 1167 M.
- **No. 39**
  - [ ] 18 groups: 1047, 769, 614 Madrid, 346 plu, 410 ma, 437 pi, 1188 ment, 553 he, 494 sans, 1152 res, 357 import, 320 délibre, 501 attention, 167 ble, 30 di, 484 ger, 79 sensible, 695 j'ay
  - { } 3 groups: 818 in ×2, 878 in
- **No. 40**
  - [ ] 8 groups: 1047, 20 rent, 463 op, 173 r, 1160 bien, 61 seur, 1185 tion, 705 ra
  - { } 1 group: 818 in
- **No. 41**
  - [ ] 39 groups: the first 8 groups (1040 ce, 73 Flandre, 88 Hollande, 143 M. le Cte de Modène, 97 ex, 1014 Venise, 37 satisfa, 886 difficil; no separating mark, so it is unclear whether they are a clear preamble or nulls), 213 manifeste, 418 précaution, 769, 963 qua, 256 Westph., 22 zi, 1026 M. le Cte de Broglie, 945 idée, 984 veu, 74 e, 26 tout, 859 com, 947 bas, 1132 vont, 585 quatre, 196 et, 38 nt, 64 il, 620 dans, 990 l ×2, 525 es ×2, 1006 Saison, 948 fort, 350 va, 134 asses, 11 general, 874 ition, 355 verité, 1164 sur
  - { } 18 groups: the spelling of Vrillière (301 975 150 987 263 74), 1048 b, 267 re, 263 er, 1167 M. ×2, 507 ae, 818 in, 704 peu ×2, boudez (163 bo 758 v? 50 des)
- **No. 42**
  - [ ] 3 groups: 841 Decembre (the last number of the table), 770 zé? (at "autorisé"), 812 r ("j'en ai [r] ouvert")
  - { } 1 group: 488 Louis (au p{lus} tôt)

## Table values still open
- 1047 (opening of 38–40): blank in the table. 769 (where a year stands): m in the table.
- 368: a flourished C or G on the image; the context (intercepté, suppose) wants p.
- 378: the context is quittant; neither the table value (p) nor the second reading (r) fits.
- 1167: est,es in the table; the writer seems to use it for M. (1166 is m). Treated as a guess.
- 488: Louis in the table, plus in context (no. 42). 770: not legible in the table (at "autorisé").
- Image 24 values where both independent readings differ and the image was not checked: 9, 683, 761, 1104. Values where only one reading differs are listed by `python3 src/compare_key.py image24 second/key_*/image24_col*.tsv`.

## Letter transcription
- Most differences between the Codex and Sonnet transcriptions in 39 and 40, and some in 41, were not checked on the image (`python3 src/compare_body.py second/body_codex/no39.txt second/body_sonnet/no39.txt -v`).
- No. 42, line 12 group 6 (783/785), not checked on the image.

## Sources not seen
- The DECODE database has records of F 474 (R5156–R5168); their content (whether they include transcriptions of the tables) was not seen.
- The French foreign-ministry files (Correspondance politique, Suède, 1768–71), with possible clear copies or code books, were not seen. A clear copy would allow a calibration.

## Inferences
- The writer of 38 and 41 (abbé du Prat), the year of 38 and 39 (1769), the date of 41 (spring 1771) and of 42 (before December 1770) are inferred from the content.
- The repeated "Ne pouvant" in no. 41 is taken as a catchword at a page break.
- "Barthélemy" is taken to be François Barthélemy, secretary at the French embassy in Stockholm in 1768–71.
