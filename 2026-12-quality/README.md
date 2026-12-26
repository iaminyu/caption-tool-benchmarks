# Picture quality test: free exports of 9 caption tools (December 25, 2026)

Write-up: [Does adding captions reduce video quality? We tested 9 tools](https://captionsgenerator.app/blog/does-adding-captions-reduce-video-quality)

Question: how much picture quality do you lose when a caption tool saves your video again, and how big is the file?
I make one of the tools, [Captions Generator](https://captionsgenerator.app/).

## Results

VMAF (0 to 100) against the uploaded clip, mean of 540 frames per clip. MB per minute = the three 20-second files added up.

| Tool | Free export | Clip 1 | Clip 2 | Clip 3 | Mean | MB per minute | Watermark |
|---|---|---|---|---|---|---|---|
| Clipchamp | 1080p | 98.3 | 95.9 | 97.6 | 97.3 | 148.6 | no |
| Captions Generator (Pro export, see below) | 1080p | 96.4 | 93.5 | 94.6 | 94.8 | 53.7 (free: 68.7) | free: yes |
| OpenSubs | 1080p | 96.0 | 93.5 | 93.8 | 94.4 | 48.3 | no |
| CapCut | 1080p | 95.7 | 92.3 | 93.0 | 93.7 | 56.0 | no |
| Canva | 1080p | 94.2 | 90.0 | 87.9 | 90.7 | 55.6 | no |
| AutoSubtitles | 720p | 91.3 | 86.6 | 91.4 | 89.8 | 49.0 | yes |
| Descript | 720p | 89.7 | 85.5 | 86.6 | 87.3 | 86.1 | yes |
| VEED | 720p | 88.7 | 84.0 | 86.9 | 86.5 | 22.9 | yes |
| Zeemo | 720p | 83.0 | 79.5 | 82.0 | 81.5 | 19.7 | yes |
| Happy Scribe (1 clip only, free minutes used up) | 1080p | 95.8 | – | – | – | – | small text line |

The uploaded clips add up to 134.3 MB per minute (about 18 Mbps).

## Files

- `scores/summary.csv`: per clip and tool: mean VMAF, mean of the worst 5% of frames, mean luma PSNR, file size.
- `scores/per-frame.csv`: VMAF and PSNR of every scored frame.
- `scores/control-per-frame.csv`: the same for the control encodes (see the last method note).
- `scripts/`: how the clips were made and scored (ffmpeg with libvmaf). The exported videos are not included.

## Clips (NASA, public domain; NASA does not endorse any tool here)

1. 10 s of [exercise on the space station](https://images.nasa.gov/details/jsc2025m000002_How_Do_Astronauts_Exercise_in_Space_250106-MP4) and 10 s of [helicopter training](https://images.nasa.gov/details/HAATSTRAINING-VOY_UHD-80Mbps), 1920x1080
2. An [interview](https://images.nasa.gov/details/GENTRY%20BARNETT_1_14_26), 1920x1080
3. An [astronaut profile](https://images.nasa.gov/details/Crew11CardmanProfile_4K), cut to 1080x1920 from 4K landscape, with cuts

## Method notes

- One export per tool and clip, in Chrome on a Mac, with the best setting the free plan offers. 720p files were scaled up to 1080p (bicubic).
- Scored only where no tool shows captions or a watermark: 1200x432 px at x 720, y 160 (clips 1 and 2) and 820x390 px at x 260, y 570 (clip 3), frames 30 to 569.
- Captions Generator: scores and the 53.7 MB come from the live site with a Pro account, because the free watermark covers the whole frame. The free files (68.7 MB) come from the site's own export code run locally. Its 1080p export settings were improved earlier the same day.
- CapCut: its caption tool puts landscape video on a 9:16 canvas, so clips 1 and 2 were exported from the full editor. For clip 2 the editor marked auto captions as a Pro feature, so that file has no captions.
- OpenSubs: the clip 3 file carries the captions of clip 2. This does not touch the scored area.
- Control, clips 2 and 3 without captions, `ffmpeg -i clip.mp4 -an -c:v h264_videotoolbox -profile:v high -b:v 6M` (or `19M`) `-g 60`: about 6 Mbps 95.0 / 93.6, 18 to 19 Mbps 97.7 / 97.6.
