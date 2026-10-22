# Accuracy test: 8 AI caption tools on hard audio (October 21, 2026)

Write-up: https://captionsgenerator.app/blog/most-accurate-subtitle-generator

## Results

Word error rate (wrong, missing or extra words ÷ words in the human answer key). Lower is better.

| Tool | Accented conversation | 4-person meeting | Speech over loud music | Earnings call | Overall | Mistakes |
|---|---|---|---|---|---|---|
| Captions Generator | 11.4% | 6.4% | 0.6% | 4.8% | 5.7% | 45 / 789 |
| Kapwing | 13.3% | 6.0% | 0.6% | 4.8% | 6.0% | 47 / 789 |
| Descript | 14.5% | 6.9% | 0.6% | 4.3% | 6.3% | 50 / 789 |
| VEED | 16.3% | 6.9% | 0.6% | 6.1% | 7.2% | 57 / 789 |
| Happy Scribe | 15.7% | 9.6% | 0.6% | 7.8% | 8.4% | 66 / 789 |
| AutoSubtitles | 16.9% | 8.7% | 1.1% | 10.4% | 9.3% | 73 / 789 |
| CapCut | 25.9% | 12.8% | 2.3% | 9.1% | 12.2% | 96 / 789 |
| OpenSubs | 44.0% | 14.2% | 1.7% | 8.7% | 16.1% | 127 / 789 |

The same file sent twice to the same tool can come back a few words different, so gaps of 2–5 mistakes are within noise.

## Re-run the scores

```
pip install jiwer whisper-normalizer
python score.py
```

`score.py` compares `transcripts/<tool>/<clip>.txt` with `answer-keys/<clip>.txt`. Both sides get the same treatment first: speaker/time labels and `<tags>` removed, cut-off words ("exist-") removed, then OpenAI's Whisper English normaliser (lowercase, no punctuation, numbers and British/American spellings unified, "um"/"uh" dropped).

## Method

- Tools: Captions Generator, Kapwing, Descript, VEED, Happy Scribe, AutoSubtitles, CapCut, OpenSubs. Free accounts, default settings, language detected automatically; OpenSubs had English picked on three clips (meeting, music, earnings) because its automatic detection took several minutes per clip on our Mac.
- Each clip was uploaded as the MP4 in `clips/` to each tool's normal caption or transcription flow; the text was copied from the editor right after the automatic transcription, with no edits. Line breaks in `transcripts/` follow each tool's caption lines and don't affect the score.
- Tested in Chrome on a Mac on October 21, 2026. Captions Generator transcribes with ElevenLabs Scribe v2.
- The answer keys keep the words exactly as published by their sources, reformatted with speaker/time labels (which the scorer removes). They have a few disputed words of their own (for example "overlay" where every tool heard "overall" in the earnings call), which count against every tool equally.

## Clips and licences

All four clips were cut from their sources, re-encoded to MP4 and given a plain dark video frame (except the NASA clip). Licences: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

| File | What it is | Source | Licence |
|---|---|---|---|
| `clips/accented-conversation.mp4`, `answer-keys/accented-conversation.txt` | Two Vietnamese speakers chatting in English, 83 s, 166 words | [Edinburgh International Accents of English Corpus (EdAcc)](https://huggingface.co/datasets/edinburghcstr/edacc), University of Edinburgh, test conversation C60; consecutive segments joined with 0.4 s pauses | CC BY-SA 4.0 (this clip and its key are shared under the same licence) |
| `clips/meeting-4-speakers.mp4`, `answer-keys/meeting-4-speakers.txt` | Product design meeting, one microphone in the middle of the room, 77 s, 218 words | [AMI Meeting Corpus](https://groups.inf.ed.ac.uk/ami/corpus/), meeting ES2004b, single distant microphone, excerpt 1238–1313 s rebuilt from its transcribed segments | CC BY 4.0 |
| `clips/speech-over-music.mp4`, `answer-keys/speech-over-music.txt` | NASA astronaut Nick Hague's 2019 graduation message from the ISS with "Anchors Aweigh" by the US Navy Band mixed 3 dB under the voice, 73 s, 174 words | NASA (video and captions) and the US Navy Band recording on [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:06-United_States_Navy_Band-Victory_at_Sea-Anchors_Aweigh.mp3) | Public domain |
| `clips/earnings-call.mp4`, `answer-keys/earnings-call.txt` | Analyst question and executive answer on an enterprise software earnings call, 85 s, 231 words | [Earnings-22 by Rev](https://github.com/revdotcom/speech-datasets/tree/main/earnings22), file 4483589, excerpt of segments 457–469 (audio as distributed; transcript words as published, reformatted with time labels) | CC BY-SA 4.0 (this clip and its key are shared under the same licence) |

Word counts are after normalising; the NASA speech counts 174 words here and 168 in the speed test because that test used a simpler hand-checked normaliser.
