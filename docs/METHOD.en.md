# Method and figures

日本語: [METHOD.md](METHOD.md)

## 1. Images
- Letters: F 525 (Alvin alvin-record:270080), images 167–186. Rendered by Alvin's image server (IIPImage) at 3000 px width and captured in a browser zoom in top/bottom and left/right parts (1092×1092 px each).
- Not captured:
  - 171 and 177: not captured.
  - 172 right, 174 bottom, 176 right, 184 right: blank or address; captured to confirm there are no numbers.
  - The fold-out at the bottom of 170: the same paper and hand as the last four lines of the left page of 169, so not used.
- Keys: F 474 (Alvin alvin-record:164482), images 24 and 18, captured the same way: image 24 in 36 parts (882×882 px), image 18 in 24 parts (1092×1092 px).
- The captures are not included in this repository.

| Letter | Images | Heading |
|---|---|---|
| 38 | 167, 168, 169 | — |
| 39 | 172, 173, 174 top | "39." |
| 40 | 175, 176 left | "40." |
| 41 | 178–183, 184 top | "41.", page numbers 1–3 in the corner |
| 42 | 185, 186 left | "42." |

## 2. Transcription of the letters
### Nos. 38–41
- Two readers. Neither saw the other's reading or the key.
  - OpenAI Codex: 5 runs. Prompt in `second/prompts/codex_body.txt`. Images were passed one by one with `-i`, from an empty folder, read-only. The run logs contain no command execution.
  - Claude Sonnet: 3 runs (38 with 39, 40, 41). Same rules, written in Japanese (`second/prompts/sonnet_body.md`).
- The per-image readings were joined page by page with the overlaps removed (`second/body_codex/`, `second/body_sonnet/`).

| Letter | Codex | Sonnet | Groups matched | Agreement |
|---|---|---|---|---|
| 38 | 1076 | 1073 | 1018 | 94.6% |
| 39 | 485 | 481 | 454 | 93.6% |
| 40 | 333 | 332 | 318 | 95.5% |
| 41 | 916 | 915 | 878 | 95.9% |

Agreement = matched groups ÷ the longer reading (`src/compare_body.py`).

- Differences were decided on the image. About 30 were checked on images 167 (top, bottom) and 169 (left top), and about 20 on 178–182.
  - In nearly all of them Sonnet was right; Codex often confused 7/1/9 and 5/7.
  - So the Sonnet reading became the text, with two changes. On image 180 (left, bottom), the marginal "169 607" is an addition that a # sign places after 801, so it was put there (the Codex position). "3?2" was read as 362.
- Most differences in 39 and 40, and some in 41, were not checked on the image (`OPEN.en.md`).

### No. 42
- First transcription by Claude; second by Codex (prompt `second/prompts/codex_body_no42.txt`, no answers given).
- Agreement 197/201 groups (98.0%). Of the four differences, three were checked on the image: line 2 group 4 is 513 (the Codex reading), line 5 group 6 is 416, line 16 group 1 is 676. Line 12 group 6 (783/785) was not checked; the first reading, 783, is kept.

## 3. Finding the keys
- All 600 images of F 525 were looked through as thumbnails; there is no number table.
- In F 474, "Grön portfölj med chiffre-klaver" (38 images, 1767–1770), in the same collection, two tables fit:
  - Image 24: a number → plaintext table 1–1200, heading read as "A Déchiffrer. 1770".
  - Image 18: a plaintext → number table 210–841, heading read as "Chiffre à Chiffrer. Entre S.E. et Moy 1767". Its entries include l'Abbé Duprat = 214, Baron de Breteuil = 239, Beylon = 251.
- Tables looked at that did not fit: image 3 (Clavis Positiva, Swedish syllables), 11 (Clavis Resolutiva, to 739), 16 and 17 (one-part, 785 to the 1000s), 20 and 26 (1er–3e Tableau, to 490).

## 4. Transcribing and checking the key tables
- First reading by Claude from the enlarged captures (`data/key/`).
- During the reading, eight values were corrected after checking the image (before the independent readings):
  - 99 vous → pour, 638 → v, 919 → le, 61 → seur,e,té,ment (old spelling of sûr), 970 → r (the period form of r)
  - 412 je, 613 ici, 1048 b
- Two independent readings. Neither saw the first table or the other reading.
  - Claude Sonnet: 36 parts of image 24, 24 parts of image 18.
  - OpenAI Codex: image 24 in 6 runs by column, image 18 in 4 runs by band. Prompts `second/prompts/codex_key_image24.txt`, `codex_key_image18.txt`. No run log contains command execution.
- Comparison (`src/compare_key.py`):
  - values compared as letters only (lower case, no accents, punctuation, spaces or ?)
  - for "a/b", the first candidate
  - the lists of endings (", s, e" etc.) are part of the comparison

Agreement before correction (used for the judgement):
| Table | Numbers | Codex | Sonnet |
|---|---|---|---|
| Image 24, numbers used in 38–41 | 596 | 515 (86.4%) | 545 (91.4%) |
| Image 24, all | 1192 | 988 (82.9%) | 1069 (89.7%) |
| Image 18, numbers used in 42 | 63 | 61 (96.8%) | 61 (96.8%) |
| Image 18, all | 618 / 621 | 539 (87.2%) | 570 (91.8%) |

- Differences: a value was changed only where the image was checked.
  - Image 24: Codex differed from the first reading on 81 used numbers. On 50 of them Sonnet agreed with the first reading. On 15, both independent readings differed from it.
  - Of the 15, five were checked on the table image and changed: 445 don,t,e → don,t,c (donc); 446 commence → comence,mt; 448 fond,s,mt → fond,z,mt; 939 pourt → point,s; 1078 orient → oient. The change of 1078 changed "se refuseroient" to "se refusoient" in no. 38.
  - Checked and not changed:
    - 99 pour: pour reads in about 20 places; pour on the image.
    - 970 r: reads in Bernis and cher (4 places).
    - 378 p: the context is quittant; neither p nor r fits.
    - 368: the image shows a flourished C or G, the context wants p; left unread.
    - 56 i: the same letter as J.
    - 656 roient: reads in croiroient and pourroient.
  - Not checked on the image: 9, 683, 761, 1104 (spelling or endings only).
  - Image 18, changed to the Sonnet reading: 323 delai? → declar, 820 Va? → &a (not used in 42). Kept:
    - 629 reçu/receu: the same word spelled differently.
    - 783 A/Z: the same flourished A as in "Abbé" and "Aleman" in the table; "bureau" reads.
    - 239: abbreviation only.
    - 819 z/&: 783–819 are the single letters in alphabetical order, ending with z.
- Agreement after correction (a record of the comparison, not called independent): image 24, numbers used, Codex 520/596 (87.2%), Sonnet 550/596 (92.3%).

## 5. Controls
- The key values were shuffled 1000 times. The French letter 4-gram score of each decrypt (`src/score.py`, three French Project Gutenberg books) was compared with that of the real key (`src/control.py`).
- Punctuation, nulls and titles beginning "M." are not scored.

| Text | Real | Best shuffle | Shuffles ≥ real |
|---|---|---|---|
| 38–41 together | −2.115 | −2.499 | 0/1000 |
| 38 | −2.080 | −2.468 | 0/1000 |
| 39 | −2.050 | −2.432 | 0/1000 |
| 40 | −2.091 | −2.459 | 0/1000 |
| 41 | −2.194 | −2.456 | 0/1000 |
| 42 | −2.160 | −2.179 | 0/1000 |

- For no. 42 the margin is small; we take this to be because it is short and mostly single-letter codes (inference).
- Control for the values guessed from context (818 → in, 878 → in, 1167 → M., 11 places; `src/est_control.py`). Only the guessed positions were filled with random table values, 1000 times. Shuffles scored at least as high as the real text 11 times on the whole-text score and 7 times on the score of two groups on each side. Since chance cannot be ruled out, the guesses are not counted as read.

## 6. Groups that read as words
- In `docs/READING.en.md`, groups whose table value does not fit the text are shown in `[ ]`, and groups guessed from context in `{ }`.
- Share = (groups − groups inside either) ÷ groups (`src/count_readable.py`).
- Results: 38 96.5%, 39 95.6%, 40 97.3%, 41 93.8%, 42 98.0%.
- Nulls after "nul" count as reading.

## 7. Judgement
- A letter is called a full reading when all of the following hold:
  - at least 95% of its groups read
  - the letter transcription and the key table each agree with every independent reading at 90% or more (with several independent readings, the lowest value counts)
  - the control is 0/1000
- No. 42 meets all of them.
- For nos. 38–40, the lowest key-table agreement (Codex, 86.4%) is below 90%. No. 41 also reads at 93.8%. All four are therefore called partial readings.

## 8. Limits
- No person has checked the letters or the tables.
- The images are browser captures, not full-resolution files.
- Values on which the first and second readings agree were not spot-checked (for example by asking models to choose between a value and a look-alike on the image). Shared errors may remain.
- Some writers and dates are inferred from the content.

## 9. Use of AI
| Task | Done by |
|---|---|
| first transcription of the key tables and of no. 42, re-checks of the tables, lookup, readings, controls, documents | Anthropic Claude (Opus 5.5) |
| transcription of nos. 38–41 (one of two), independent reading of the key tables | Claude Sonnet |
| transcription of nos. 38–42 (the other), independent reading of the key tables | OpenAI Codex (codex-cli 0.164.0-alpha.11.1, `-m gpt-6-astra`, `model_reasoning_effort=high`; the run logs do not name the model) |
| choice of material, decision to publish | a person |

## Check after publication (7 December 2026)
- Origin: in ledger issue #1342, Brice Dudout compared an independent transcription (agreement 98.6, 98.5, 97.6, 98.4, 100%; 40 differing places), and Andrew Beling checked the table against F 474 image 22 (the alphabetical key) and judged the 40 places on the images. Both state that they worked with AI agents.
- Images: full-size images from Alvin's IIPImage server (F 474 images 22 and 24; F 525 images 167–169, 172, 173, 175, 176, 178–183), cut out around each group or entry.
- Readers: Claude read the cut-outs. OpenAI Codex (codex-cli 0.164.0-alpha.11.1, model gpt-6-astra, reasoning high) received the same cut-outs and only the instruction to write every group as seen, without guessing from context; it was given neither our values nor the other readings or proposals. In the four runs on the letters Codex executed no commands. In the run on the key it executed `pwd` and python to enlarge images in the cut-out folder, which held only the 12 images.
- Rule for changes (set before reading): change only where Claude and Codex agree with each other and with the proposal; otherwise leave the value and list it in `docs/OPEN.en.md`.
- Key table: 11 numbers changed (261, 291, 301, 364, 368, 557, 642, 683, 758, 813, 1016) to the reading of image 22 (same for Claude and Codex). 9, 761 and 1104 match the table on image 22 as well.
- Letters: 15 of the 40 places changed. After the changes the key-shuffle control is 0/1000 for all four letters (real −2.076, −2.038, −2.081, −2.195; best shuffled −2.465, −2.439, −2.471, −2.458). The control on guessed values only: whole text 11/1000, local 9/1000.
- The agreement figures in the README (second transcription of the letters, independent readings of the table) are the values before these changes. The comparisons were used to make the changes, so agreement after the changes is not given as an independent figure.

| No. | Position | Before | Dudout | Beling | Claude (cut-out) | Codex (cut-out) | Changed to |
|---|---|---|---|---|---|---|---|
| 38 | 111 | 133 | 173 | 173 | 173 | 173 | 173 |
| 38 | 182 | 3 | - | delete | beyond the leaf edge | 3 | — |
| 38 | 224 | 845 | 847 | 847 | 847 | 84[7/9] | 847 |
| 38 | 336 | 636 | 676 | 676 | 676 | 676 | 676 |
| 38 | 384 | 713 | 717 | 713 | 713 | 713 | — |
| 38 | 450 | 87 | 81 | 87? | 8[1/7] | 87 | — |
| 38 | 501 | 173 | 177 | 173 | 1[7/3]3 | 173 | — |
| 38 | 547 | 1152 | 1172 | 1172 | 1172 | 1172 | 1172 |
| 38 | 634 | 773 | 777 | 773 | 773 | 773 | — |
| 38 | 654 | 487 | 481 | 487? | 48[1/7] | 487 | — |
| 38 | 744 | 579 | 529 | 579 | 579 | 579 | — |
| 38 | 804 | 60 | 40 | 40 | 40 | 40 | 40 |
| 38 | 946 | 436 | 476 | 476 | 476 | 476 | 476 |
| 38 | 1016 | 804 | 814 | 8?4 | 814 | 804 | — |
| 38 | 1058 | 133 | 177 | 133 | 1[3/7][3/7] | 133 | — |
| 39 | 102 | 437 | 477 | 477 | 477 | 477 | 477 |
| 39 | 116 | 553 | 573 | 573 | 573 | 573 | 573 |
| 39 | 191 | 1189 | 1185 | 1189? | 118[5/9] | 1189 | — |
| 39 | 305 | 501 | 561 | 561 | 561 | 561 | 561 |
| 39 | 336 | 167 | 1167 | 1167 | 1167 | 116? | 1167 |
| 39 | 352 | 635 | 675 | 675 | 675 | 675 | 675 |
| 39 | 398 | 695 | 699 | 697 | 697 | 695 | — |
| 40 | 2 | 20 | 2 | 2? | 2 (+ pale mark) | 2[8/?] | — |
| 40 | 37 | 173 | 177 | 173 | 1[7/3]3 | 177 | — |
| 40 | 182 | 463 | 467 | 463 | 463 | 463 | — |
| 40 | 260 | 61 | 64 | 64 | 64 | 64 | 64 |
| 40 | 278 | 346 | 946 | ?46 | [3/9]46 | 246 | — |
| 40 | 284 | 705 | 765 | 765 | 765 | 765 | 765 |
| 40 | 330 | 618 191 | 615 190 | 6?5 191 | 615 191 | 6[7/?]5 190 | 615? 191 |
| 41 | 60 | 418 | 818 | 818 | 818 | 418 | — |
| 41 | 81 | 263 | 283 | 2?3 | 2[6/8]3 | 243 | — |
| 41 | 223 | 945 | 985 | 985 | 985 | 945 | — |
| 41 | 393 | 267 | 287 | 287 | 287 | 247 | — |
| 41 | 431 | 1158 | 1188 | 1188 | 1188 | 1144 | — |
| 41 | 543 | 620 | 420 | 420 | 420 | 420 | 420 |
| 41 | 545 | 525 | 825 | 825 | 825 | 425 | — |
| 41 | 551 | 315 | 815 | 315 | [3/8]15 | 315 | — |
| 41 | 674 | 525 | 825 | 825 | 825 | 425 | — |
| 41 | 727 | 910 1143 1007 638 604 | - | dup | twice (182 foot, 183 head) | — | — |
| 41 | 773 | 874 | 878 | [8?]78 | [8/0]78 | [8/?]74 | — |