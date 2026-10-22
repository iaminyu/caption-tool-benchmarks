# Speed test: 10 AI caption tools on one 73-second video (October 19, 2026)

Write-up: https://captionsgenerator.app/blog/fastest-caption-generator

## Results

Seconds the app kept us waiting from upload to a finished, captioned MP4 (median of each tool's counted runs; clicking time not included).

| Tool | Total | No watermark (free) | Captions ready | MP4 export |
|---|---|---|---|---|
| Captions Generator | 10 s | ✓ | 3 s | 7 s |
| AutoSubtitles | 17 s | ✕ | 8 s | 9 s |
| Descript | 32 s | ✕ | 15 s | 17 s |
| VEED | 47 s | ✕ | 27 s | 20 s |
| Canva | 51 s | ✓ | 25 s | 26 s |
| CapCut | 67 s | ✓ | 19 s | 48 s |
| Kapwing | 77 s | ✕ | 15 s | 62 s |
| Clipchamp | 80 s | ✓ | 68 s | 12 s |
| Happy Scribe | 113 s | ✕ | 61 s | 52 s |
| Submagic | – | – | 18 s | Paid only |

Every run, including the ones not counted and why, is in `timings.csv`. Values written as `<=` are upper bounds (the run had finished when we checked) and are used as-is in the medians.

## Files

- `nasa-graduation-message-9x16.mp4`: NASA's 2019 graduation message from the International Space Station, cropped to 720 × 1280 (public domain).
- `nasa-captions.srt`: NASA's own captions for it; `answer-key.txt`: the same text as one block (168 words after normalising).
- `transcripts/<tool>.txt`: the caption text each tool produced, with no edits.
- `timings.csv`: every timed run in seconds.
- `scripts/timer.js`, `scripts/watch.js`: the in-page scripts that logged when the file was picked, when captions appeared and when the MP4 finished downloading.
- `scripts/score.py`: word-by-word diff of a transcript against the answer key (`python3 scripts/score.py answer-key.txt transcripts/<tool>.txt`). In this clean clip every tool made 0–2 mistakes.

## Method

- Chrome on a Mac in Europe, 29 Mbps down / 36 Mbps up, each tool's default caption style, free plans (Captions Generator has the same transcription and export on its free plan; CapCut via its free online AI Captions tool).
- Every counted caption run used a file the tool hadn't seen before (the original or a fresh, byte-different copy), so a cached result for an identical file couldn't be reused.
- Every wait was timed inside one continuous browser session; runs where the browser tab went into the background (which slows timers) were dropped.
