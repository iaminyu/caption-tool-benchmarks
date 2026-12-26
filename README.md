# Caption tool benchmarks

Open data from hands-on tests of AI caption and subtitle generators: the media we used, the answer keys, every tool's raw output, timings and the scripts that score them. Anyone can re-run the numbers.

I make one of the tools tested, [Captions Generator](https://captionsgenerator.app/). Every tool, mine included, was run the same way, and all raw output is here so you can check the results.

| Test | What it measures | Headline result | Write-up |
|---|---|---|---|
| [2026-10-accuracy](2026-10-accuracy/) | Word error rate on 4 hard clips (accented conversation, 4-person meeting, speech over loud music, earnings call), 789 words | Captions Generator 5.7%, Kapwing 6.0%, Descript 6.3% (within a few words of each other); CapCut 12.2%, OpenSubs 16.1% | [The most accurate AI subtitle generator?](https://captionsgenerator.app/blog/most-accurate-subtitle-generator) |
| [2026-12-spanish-accuracy](2026-12-spanish-accuracy/) | Word error rate on 7 hard Spanish clips from Spain and Latin America, 1,736 words, 8 tools | Five tools tied: VEED 15.8%, Descript 16.0%, Captions Generator 16.9%, Kapwing 17.0%, Happy Scribe 18.7%; CapCut 28.5%, AutoSubtitles 28.6%, OpenSubs 39.7% | [The most accurate AI subtitle generator?](https://captionsgenerator.app/blog/most-accurate-subtitle-generator) |
| [2026-10-speed](2026-10-speed/) | Seconds of waiting from upload to a finished captioned MP4, one 73-second NASA clip, 10 tools | Captions Generator 10 s, AutoSubtitles 17 s … Happy Scribe 113 s | [The fastest caption generator?](https://captionsgenerator.app/blog/fastest-caption-generator) |
| [2026-12-uploads](2026-12-uploads/) | Megabytes Chrome sent before captions appeared, one 9.3 MB video, 12 tools | OpenSubs 0.3 MB and Captions Generator 0.4 MB (sound only), AutoSubtitles 1.4 MB; Happy Scribe, VEED, Zeemo, Kapwing, CapCut, Descript, Submagic and Canva uploaded the whole video (9.6–12.0 MB); Clipchamp sent 28–29 MB after "Transcribe" | [Do caption generators upload your whole video?](https://captionsgenerator.app/blog/do-caption-generators-upload-your-video) |
| [2026-12-quality](2026-12-quality/) | Picture quality (VMAF) and file size of free exports, three 20-second NASA clips, 9 tools | Clipchamp 97.3 (149 MB a minute); Captions Generator 94.8, OpenSubs 94.4 and CapCut 93.7 (48 to 69 MB); Canva 90.7; AutoSubtitles, Descript, VEED and Zeemo export 720p on free plans | [Does adding captions reduce video quality?](https://captionsgenerator.app/blog/does-adding-captions-reduce-video-quality) |

## Licences

- Code (`*.py`, `*.js`): MIT, see [LICENSE](LICENSE).
- Media and answer keys keep the licence of their source, listed in each test's README. The accented-conversation and earnings-call clips and their answer keys are [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/); the meeting clip is [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); NASA and US Navy Band material is public domain.
- The Spanish clips come from [Corpus Ameresco](https://corpusameresco.org/) ([CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) according to its handbook). The audio and full transcripts are not in this repository.
- Tool outputs (`transcripts/`) are the text each tool produced from these clips, published as test results. Tool names are trademarks of their owners.

Found a mistake in a score or a method you'd do differently? Open an issue.
