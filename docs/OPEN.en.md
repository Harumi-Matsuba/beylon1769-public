# Open points

日本語: [OPEN.md](OPEN.md)

## Unread groups (`[ ]`) and guessed groups (`{ }`)
Number in the table, then the table value. Context in `READING.en.md`.

- **No. 38**
  - [ ] 25 groups: 1047, 769, 3 correspondant, 30 di, 987 jusque, 74 e, 87 du, 822 ho, 487 personne, 245 ses, 874 ition, 743 x, 579 quel, 240 e, 765 pro, 638 v, 80 ve, 765 pro, 107 cour, 685 se, 1136 les, 652 ten, 40 je, 804 fa, 240 e
  - { } 6 groups: 878 in ×3, 818 in ×2, 1167 M.
- **No. 39**
  - [ ] 9 groups: 1047, 769, 614 Madrid, 346 plu, 410 ma, 494 sans, 1152 res, 79 sensible, 695 j'ay
  - { } 3 groups: 818 in ×2, 878 in
- **No. 40**
  - [ ] 6 groups: 1047, 20 rent, 463 op, 173 r, 1160 bien, 1185 tion
  - { } 1 group: 818 in
- **No. 41**
  - [ ] 38 groups: the first 8 groups (1040 ce, 73 Flandre, 88 Hollande, 143 M. le Cte de Modène, 97 ex, 1014 Venise, 37 satisfa, 886 difficil; no separating mark, so it is unclear whether they are a clear preamble or nulls), 213 manifeste, 418 précaution, 769, 963 qua, 256 Westph., 22 zi, 1026 M. le Cte de Broglie, 945 idée, 984 veu, 74 e, 26 tout, 859 com, 947 bas, 1132 vont, 585 quatre, 196 et, 38 nt, 64 il, 990 l ×2, 525 es ×2, 1006 Saison, 948 fort, 350 va, 134 asses, 11 general, 874 ition, 355 verité, 1164 sur
  - { } 18 groups: the spelling of Vrillière (301 975 150 987 263 74), 1048 b, 267 re, 263 er, 1167 M. ×2, 507 ae, 818 in, 704 peu ×2, boudez (163 bo 758 v 50 des)
- **No. 42**
  - [ ] 3 groups: 841 Decembre (the last number of the table), 770 zé? (at "autorisé"), 812 r ("j'en ai [r] ouvert")
  - { } 1 group: 488 Louis (au p{lus} tôt)

## Table values still open
- 1047 (opening of 38–40): blank in the table. 769 (where a year stands): m in the table.
- 378: the context is quittant; neither the table value (p) nor the second reading (r) fits.
- 1167: est,es in the table; the writer seems to use it for M. (1166 is m). Treated as a guess.
- 488: Louis in the table, plus in context (no. 42). 770: not legible in the table (at "autorisé").
- Image 24 values: 9, 683, 761, 1104 and the values that were marked ? at 261, 291, 301, 364, 368, 557, 642, 758, 813 and 1016 were checked on 7 December 2026 against the alphabetical key, image 22 (README, "Check after publication"). Values where only one independent reading differs are listed by `python3 src/compare_key.py image24 second/key_*/image24_col*.tsv`.
- 1044: quoi on image 24 and on the quoi line of image 22, but image 22 also has 1044 in the P box. In the letters it reads as quoi.

## Letter transcription
- The 25 places not changed in the check of 7 December 2026 (position = running group number; readings in the order: our transcription / Dudout / Beling / Claude on the cut-out / Codex on the cut-out):
  - 10 proposed changes that Claude and Codex did not both confirm: 38-182 "3" (Dudout and Beling take it as writing on the sheet beneath; Claude also saw it beyond the edge of the leaf; Codex read 3 and did not comment on its position), 38-1016 804/814/8?4/814/804, 39-398 695/699/697/697/695, 41-60 418/818/818/818/418, 41-223 945/985/985/985/945, 41-393 267/287/287/287/247, 41-431 1158/1188/1188/1188/1144, 41-545 525/825/825/825/425, 41-674 525/825/825/825/425, 41-773 874/878/[8?]78/[8/0]78/[8/?]74. The writer of no. 41 makes a looped 8, which Codex reads as 4 on the cut-outs (its first, whole-page reading had 985, 1188 and 825).
  - 9 places where Beling supported our value: 38-384 713, 38-501 173, 38-634 773, 38-744 579, 38-1058 133, 39-191 1189, 40-37 173 (Codex 177), 40-182 463, 41-551 315 (Dudout 815). Of these, Claude could not decide 38-501, 38-1058, 39-191, 40-37 and 41-551 on the image.
  - 5 places Beling also left unsure: 38-450 87/81, 38-654 487/481, 40-2 20/2, 40-278 346/946 (Codex 246), 41-81 263/283.
  - No. 41, groups 727–731, "910 1143 1007 638 604", stand twice, at the foot of image 182 and the head of image 183 (page-turn repetition). The transcription keeps both; the reading counts them once.
- Most differences between the Codex and Sonnet transcriptions in 39 and 40, and some in 41, were not checked on the image (`python3 src/compare_body.py second/body_codex/no39.txt second/body_sonnet/no39.txt -v`).
- No. 42, line 12 group 6 (783/785), not checked on the image.

## Sources not seen
- The DECODE database has records of F 474 (R5156–R5168); their content (whether they include transcriptions of the tables) was not seen.
- The French foreign-ministry files (Correspondance politique, Suède, 1768–71), with possible clear copies or code books, were not seen. A clear copy would allow a calibration.

## Inferences
- The writer of 38 and 41 (abbé du Prat), the year of 38 and 39 (1769), the date of 41 (spring 1771) and of 42 (before December 1770) are inferred from the content.
- The repeated "Ne pouvant" in no. 41 is taken as a catchword at a page break.
- "Barthélemy" is taken to be François Barthélemy, secretary at the French embassy in Stockholm in 1768–71.
