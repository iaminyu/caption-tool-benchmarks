# Upload test: what 12 AI caption tools send from your computer (December 14, 2026)

Write-up: [Do caption generators upload your whole video? We tested 12 tools](https://captionsgenerator.app/blog/do-caption-generators-upload-your-video)

Question: when you add captions to a video in your browser, does the tool upload your whole video?
We watched the network traffic of Chrome while each tool made captions for the same 73-second video.

## Results

Megabytes Chrome sent from the moment we gave the tool the file until its captions were on screen
(Kapwing and Happy Scribe made no captions: until their upload finished). The video file itself was 9.3 MB.
Every connection that carried these bytes was to port 443 (HTTPS or QUIC), so all of it was encrypted.

| Tool | Account used | Sent before captions | What that is | When the upload started | Sent to |
|---|---|---|---|---|---|
| OpenSubs | none | 0.33 MB | small page requests only; speech recognition runs in the browser tab | – | – |
| Captions Generator | none | 0.37 MB | the sound track only (0.35 MB) | after the file was picked | Cloudflare |
| AutoSubtitles | none | 1.35 MB | the sound track only (1.17 MB) | after the file was picked | Cloudflare |
| Happy Scribe | free account | 9.63 MB | the whole video (9.38 MB) | before "Create subtitles" was clicked | Cloudflare |
| VEED | none (guest) | 9.78 MB | the whole video (9.34 MB) | before "Auto-subtitle" was clicked | Google |
| Zeemo | free account | 9.81 MB | the whole video (9.39 MB) | after "Confirm", which starts the captions | Amazon (S3, us-west-2) |
| Kapwing | free account | 10.17 MB | the whole video (9.94 MB) | before "Auto subtitles" was clicked | Google |
| CapCut (AI captions) | free account | 10.34 MB | the whole video (9.88 MB) | after the file was picked | Akamai |
| Descript | free account | 11.41 MB | the whole video (10.80 MB) | after the file was picked | Google |
| Submagic | trial account | 11.51 MB | the whole video (10.56 MB) | after the file was picked | Cloudflare |
| Canva | free account | 11.98 MB | the whole video (11.59 MB) | before "Generate captions" could be clicked | Cloudflare |
| Clipchamp | free account | 28–29 MB (two runs: 28.08 and 29.20 MB; 27.59 and 27.75 MB of it to Microsoft) | not the file as it is: about 3 times its size; see notes | only after "Transcribe media" was clicked | Microsoft |

"Sent to" is the owner of the address the bytes went to (whois). A tool may store files with a cloud
provider, so this says where the data went, not who runs the service.

Export: Captions Generator sent 0.04 MB while it made the captioned MP4 (it is made in the browser).
AutoSubtitles sent 0.02 MB during its MP4 export, in a first run on December 11 that used the
October clip (`runs/autosubtitles-first-run`; it sent 0.89 MB of sound before captions in that run).
We did not export from the other tools.

## Notes

- **Clipchamp**: importing the video sent nothing (0.11–0.23 MB of page traffic). After "Transcribe media"
  it sent about 28 MB to a Microsoft address (27.59 and 27.75 MB; 28.08 and 29.20 MB in all from file pick to captions), twice with fresh copies of the clip. The upload came from a
  background worker, so the page's request list did not show it, and we could not see what it contained.
  We only report the size.
- **CapCut remembered a file**: our first CapCut run used a file byte-for-byte identical to one this
  account had uploaded on October 19, 2026 (for the speed test). CapCut sent only 0.66 MB, showed captions,
  and its export dialog named the project "AI captions - graduation-message.mp4", the October file's name,
  not the name of the file we gave it. With a fresh copy it uploaded the whole file. Data: `runs/capcut-known-file`.
- **Kapwing** and **Happy Scribe**: the accounts had no free credits/minutes left, so we stopped after the
  upload finished and did not make captions. The upload had already happened before the caption button.
- **Descript**: a first try sent the file to Descript's AI chat box by mistake; it was uploaded there too
  (10.56 MB). Not counted. The counted run used the normal "Upload file" box.
- **OpenSubs** downloads a speech model the first time (that is incoming data, not counted) and took about
  3.5 minutes to make captions on our laptop.
- **Zeemo**: picking the file and the two option dialogs sent 0.09 MB; the upload started when "Confirm"
  was clicked. A first try earlier the same day (`runs/zeemo-blocked`) was not really signed in: after
  "Confirm" the site went back to its home page and sent nothing. The counted run (`runs/zeemo`) used a
  fresh copy of the clip after signing in again; making the captions used 3 of the account's 10 credits.
  The `confirm` mark in `runs/zeemo/marks.jsonl` was set by hand a few seconds after the click, so in the
  log the S3 upload starts just before that mark (and after `options`).
- Signed-out Kapwing showed a sign-in box as soon as a file was picked and sent nothing.

## Method

- Clip: NASA's 2019 graduation message (public domain), the same clip as `../2026-10-speed/`,
  re-encoded once so no tool had seen it:
  `ffmpeg -i nasa-graduation-message-9x16.mp4 -c:v libx264 -preset medium -b:v 900k -maxrate 1200k -bufsize 2400k -c:a aac -b:a 128k -movflags +faststart base-v2.mp4`
  (9,312,998 bytes, 73.3 s, 720 × 1280). Every tool got its own copy with a random comment:
  `ffmpeg -i base-v2.mp4 -c copy -metadata comment="upload-test <tool> <random id>" -movflags +faststart clip-<tool>.mp4`.
  Why: tools can recognise a file they have seen before and skip the upload (see CapCut above).
- Machine: MacBook, Google Chrome, home internet. One tool at a time, in one tab.
- `scripts/sample.py` reads macOS `nettop` for Chrome's network process every 0.5 s and logs the bytes sent on
  each open connection. Every tab, worker and service worker goes through that one process, so nothing a page
  does can hide from it. A step's total is the sum over Chrome's connections. A connection's last half second
  before it closes can be missed; that is small next to a file upload.
- The test was driven by a browser extension (Claude in Chrome), which talks to Anthropic's servers
  (160.79.104.0/21). That traffic is left out of every total and shown separately in `summary.json`.
- `scripts/start.sh <tool>` starts logging, waits 10 s (idle baseline), marks "pick"; we then gave the file to
  the page; `scripts/mark.sh` marked steps by hand (captions on screen, export clicked, file saved);
  `scripts/stop.sh` waits 10 s and runs `scripts/analyze.py`.
- How the file reached each page: the extension's file tool sets the page's own file field. Clipchamp and
  Descript open the system file picker instead, so there we handed the same file to the page through a
  temporary file field and a drop on their drop area (Clipchamp) or their own file field (Descript).

## Files

The totals in `summary.json` were computed by `scripts/analyze.py` from the full logs, which also hold the
whole-Mac counter and every other Chrome connection. Those are not published, so the trimmed logs below show each
tool connection but cannot reproduce the totals exactly.

- `runs/<tool>/marks.jsonl`: the time of each step.
- `runs/<tool>/summary.json`: per step, Chrome's total, the extension's traffic, and every address that got more
  than 50 KB. Made by `scripts/analyze.py` from the full logs.
- `runs/<tool>/net.jsonl.gz`: the 0.5-second samples, trimmed for privacy: only connections to the addresses in
  `summary.json` are kept (local address removed); `other_out_total` is the sum of the bytes-sent counters of all
  other Chrome connections open at that moment (other tabs).
