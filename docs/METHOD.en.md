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
