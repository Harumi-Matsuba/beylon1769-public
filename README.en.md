# Number-cipher letters to Beylon (Uppsala UB, Gustavianska F 525, nos. 38–42)

Uppsala University Library, Gustavianska samlingen F 525, "Brev till Jean François Beylon", holds five letters written entirely in numbers (nos. 38–42, Alvin images 167–186). Beylon was reader to Queen Lovisa Ulrika of Sweden.
The keys are in the same collection, in F 474 ("Grön portfölj med chiffre-klaver"). This repository records how the five letters were decrypted with those keys and read.

日本語: [README.md](README.md)

## Status
- **No. 42: full reading.** 197 of 201 groups (98.0%) read as words. Agreement with an independent second transcription: 98.0%. Agreement of the key table (F 474 image 18) with two independent readings, on the 63 numbers this letter uses: 61/63 (96.8%) for both.
- **Nos. 38, 39, 40, 41: partial readings.** Most of the text reads. Groups that read as words: 96.5%, 95.6%, 97.3% and 93.8%. But the key table (F 474 image 24) agrees with the two independent readings, on the 596 numbers the four letters use, at 86.4% (OpenAI Codex) and 91.4% (Claude Sonnet). The lower value is below 90%, so the table values are not taken as sure enough to call these full readings.
- In 1000 shuffles of the key values, no shuffled key scored as high as the real key, for any letter.
- **No person has checked the transcriptions,** of the letters or of the key tables. Agreement between AI readers does not replace a human check.
- No calibration: no contemporary decipherment or plaintext copy was found, so no passage has a known answer.

## Relation to earlier work
Daniel Bourdeau's ledger of unsolved ciphers (dbourdeau/cyphersolver) lists these five letters as lead 3997. Its record of 18 Nov 2026 says the images were transcribed but a key-less attack failed its control (`research/dudout_leads_2026-11-25b`).
On 6 Dec 2026 we searched the following places and found no reading of these letters and no record of the F 474 tables being applied to them:
- the whole ledger (version of 2026-12-06 06:33 UTC), with its issues and pull requests
- Cryptiana's list of unsolved ciphers
- all 3,196 entries of Cryptoole
- GitHub search
- web search

Some sources were not searched (see Sources and `docs/OPEN.en.md`), so we do not claim a first reading.
What this repository adds:
- the location of the keys (F 474 images 24 and 18)
- transcriptions of the key tables
- readings of the five letters
- the checks and figures, and a list of open points

## Writers and content (from the readings; partly inferred)
The volume cover says "36–42 Lettres du Duc de Choiseul", but nos. 38–41 are not Choiseul's letters.
| No. | Writer | Date | Content |
|---|---|---|---|
| 38 | abbé du Prat (inferred) | 15 July (year read as 1769) | Sends a letter from ambassador Breteuil. The cipher left with Beylon for corresponding with the ambassador; the ambassador will speak to Choiseul about Sweden in Paris in November; horses for the Queen; how to use the cipher (no clear words between cipher lines; everything after "nul marq. la fin" is null); publishing the gift of a faience service |
| 39 | signed "le baron de Breteuil" | 15 July (as above) | Thanks for Beylon's letter and for his promise of news of the Diet |
| 40 | signed "l'abbé du Prat" | The Hague, 9 June 1769 | He has joined the ambassador; they want news of the Diet from Beylon |
| 41 | abbé du Prat (inferred) | spring 1771 (inferred) | Breteuil left him the cipher on leaving The Hague; Breteuil is in the King's favour despite Choiseul's fall; "unforeseen events" in Sweden; the new minister d'Usson; the secretary Barthélemy |
| 42 | (unsigned) | while Choiseul was in office (before Dec 1770), inferred | Choiseul has agreed that Beylon may come to Paris when he wishes, travel paid; take the baths as a pretext |

Full text: [docs/READING.en.md](docs/READING.en.md); English translation: [docs/TRANSLATION.en.md](docs/TRANSLATION.en.md).

## System and keys
- Nos. 38–41: a nomenclator, numbers 1–1200 for words, syllables, letters, names and phrases. Looked up in the number → plaintext table of F 474 image 24.
- No. 42: another table. The plaintext → number table of F 474 image 18 (210–841, read as the 1767 set), inverted. Single letters are 783–819; numbers above 841 are nulls.
- Key tables in `data/key/`, letter transcriptions in `data/transcription/`, lookup in `src/decode.py`.

## Figures
| Item | 38 | 39 | 40 | 41 | 42 |
|---|---|---|---|---|---|
| Groups | 1071 | 475 | 332 | 915 | 201 |
| Groups that read as words | 96.5% | 95.6% | 97.3% | 93.8% | 98.0% |
| Control (shuffled key ≥ real, of 1000) | 0 | 0 | 0 | 0 | 0 |
| Agreement of the two letter transcriptions (groups) | 94.6% | 93.6% | 95.5% | 95.9% | 98.0% |
| Agreement of the key table with independent readings (numbers used) | Codex 86.4%, Sonnet 91.4% (one table for 38–41) | ← | ← | ← | Codex and Sonnet 96.8% |
| Calibration | none | none | none | none | none |

- Letter agreement compares two blind transcriptions by OpenAI Codex and Claude Sonnet; for no. 42, Claude's transcription against Codex.
- Key-table agreement is before any correction; corrections and the values after them are in `docs/METHOD.en.md`.
- Values guessed from context (`{ }`) could not be told apart from chance by a control that shuffles only them (whole text 11/1000, local 7/1000), so they are not counted as read.

## Use of AI
Anthropic's Claude (Opus 5.5) did the following: the first transcription of the key tables and of no. 42, the lookup, the readings, the controls and the documents.
OpenAI Codex (codex-cli 0.164.0-alpha.11.1, model gpt-6-astra, reasoning high) and Claude Sonnet made the independent transcriptions. They received only the images and the transcription instructions.
A person chose the material and decided to publish; no person checked the transcriptions.

## Files
- `data/transcription/no38.txt` … `no42.txt`: the numbers of each letter (one line per line of the letter)
- `data/key/f474_image24.tsv`, `f474_image18.tsv`: the key tables
- `data/decrypt/no38.txt` … `no42.txt`: each line of the ciphertext with the table value of every group (`src/make_decrypt.py`)
- `docs/READING.en.md` (readings), `docs/TRANSLATION.en.md` (English translation), `docs/METHOD.en.md` (method and figures), `docs/OPEN.en.md` (open points), `SOURCES.en.md`
- `second/`: the second transcriptions (letters and tables) and the prompts
- `src/`: lookup, counting, comparison and controls. For the controls run `sh src/get_corpus.sh` first (French texts). Tests: `python3 -m unittest discover -s tests`

No images are included; the originals can be seen on Alvin (`SOURCES.en.md`).

## License
Code: MIT. Documents and data (transcriptions, tables, readings): CC BY 4.0 (`LICENSE`).
