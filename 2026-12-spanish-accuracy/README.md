# Spanish accuracy test: 8 AI caption tools on hard audio (December 2026)

Write-up: https://captionsgenerator.app/blog/most-accurate-subtitle-generator

I make one of the tools tested, Captions Generator. It did not come first here.

## Results

Word error rate (wrong, missing or extra words ÷ words in the human transcript). Lower is better. Gaps under 3 points count as a tie. We set that rule before the test, so the first five tools are tied.

| Tool | 1 taxi | 2 street | 3 fast talk | 4 four people | 5 three people | 6 four people (Spain) | 7 loud music | Overall | Mistakes | Disputed spots either way |
|---|---|---|---|---|---|---|---|---|---|---|
| VEED | 25.5% | 17.3% | 8.3% | 12.5% | 19.5% | 7.6% | 22.3% | 15.8% | 275 / 1,736 | 13.8% |
| Descript | 28.2% | 17.3% | 9.4% | 11.8% | 16.7% | 7.6% | 23.1% | 16.0% | 277 / 1,736 | 14.1% |
| Captions Generator | 27.8% | 18.5% | 9.0% | 11.4% | 20.3% | 7.6% | 26.2% | 16.9% | 293 / 1,736 | 15.0% |
| Kapwing | 29.6% | 18.8% | 10.8% | 12.2% | 21.1% | 8.4% | 20.1% | 17.0% | 295 / 1,736 | 14.7% |
| Happy Scribe | 31.0% | 21.4% | 10.8% | 12.5% | 21.9% | 8.9% | 26.6% | 18.7% | 324 / 1,736 | 17.0% |
| CapCut | 31.5% | 21.8% | 8.3% | 10.6% | 22.3% | 14.3% | 99.6% | 28.5% | 495 / 1,736 | 26.4% |
| AutoSubtitles | 42.1% | 29.2% | 13.0% | 22.4% | 30.7% | 16.0% | 52.0% | 28.6% | 497 / 1,736 | 27.1% |
| OpenSubs | 44.9% | 41.0% | 34.3% | 22.0% | 39.8% | 27.4% | 72.5% | 39.7% | 690 / 1,736 | 38.5% |

"Disputed spots either way": before the test we listed places where the published transcript may be wrong. In this column, either wording counts as right.

## Clips

All seven come from [Corpus Ameresco](https://corpusameresco.org/), University of Valencia: recorded everyday conversations with published transcripts. The corpus handbook gives the licence as [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). We do not republish the audio or the full transcripts. Use the recording number and the times to find each clip.

| Clip | Recording | Seconds | Words scored | What makes it hard |
|---|---|---|---|---|
| 1 taxi (Iquique, Chile) | IQQ_007_11_12 | 401.255–489.55 | 216 | Road noise |
| 2 street (Havana, Cuba) | HAV_058_02_17 | 892.95–977.6 | 271 | Street noise |
| 3 fast talk (Buenos Aires, Argentina) | BUE_070_04_21 | 414.3–495.58 | 277 | Fast speech, room echo |
| 4 four people (Mexico) | MEX_014_04_20 | 457.35–535.35 | 255 | Four speakers, voices in the background |
| 5 three people (Barranquilla, Colombia) | BAQ_006_03_16 | 1160.25–1242.15 | 251 | Three people talking over each other |
| 6 four people (Las Palmas, Spain) | LPA_002_04_18 | 1211.09–1285.9 | 237 | Four speakers |
| 7 loud music (Tucumán, Argentina) | TUC_004_02_15 | 1266.47–1351.6 | 229 | "Anchors Aweigh" (US Navy Band, public domain) added 3 LU below the voices |

## Method

- Clips, transcripts, scoring rules and the list of disputed spots were fixed before the first tool ran.
- We picked clips that OpenAI's whisper-1 model found hard. OpenSubs also uses Whisper, so this may have hurt its score. We had not seen any tested tool's result on these clips.
- An earlier small trial used easier clips and only some of the tools. Its results are not included.
- Chrome on a Mac, free accounts, default settings, no edits to the text. We scored one run per clip.
- Language was left on each tool's default. Happy Scribe has no automatic detection, so we picked Spanish (Global). VEED had Spanish (Spain) selected after the upload.
- Descript's clips were uploaded through its AI assistant's file button. The assistant did not edit the text.
- CapCut returned an empty result for clip 5 the first time. We uploaded it again and scored the second result.
- CapCut wrote clip 7 as English song lyrics, twice. With Spanish picked by hand its error rate on that clip was 59.4%. That run is not in the table.

## Limits

- 115 of the 1,736 words were missed by every tool. Some are typing mistakes in the published transcripts. They push every score up.
- No Spanish speaker checked the transcripts again for this test.
- The recordings were public before the test, so some tools may have been trained on them.

## Scoring

`score_es.py` holds the text rules (listed at the top of the file) and the scorer. `disputed.json` lists the disputed spots. Put the transcripts in `keys/<clip>.txt` and a tool's text in `outputs/<tool>/<clip>.txt`, then run `python3 score_es.py`.
