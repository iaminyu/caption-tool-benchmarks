#!/bin/bash
# Test clip: 10 s of NASA jsc2025m000002 (treadmill on the ISS, 1080p) + 10 s of NASA HAATSTRAINING-VOY_UHD-80Mbps
# (helicopters, 4K scaled to 1080p; its 24 fps frames shown at 30 fps, none repeated). Sound: the first video's narration.
# Run from quality-test/. source/haats-20-45.mp4 = that file from 20 s to 45 s, stream copy.
ffmpeg -nostdin -v error -y -ss 11.5 -t 20 -i source/exercise.mp4 -ss 10.8 -t 12.51 -i source/haats-20-45.mp4 -filter_complex "
[0:v]setpts=N/30/TB,fps=30,trim=end_frame=300,format=yuv420p,setsar=1[a];
[1:v]setpts=N/30/TB,fps=30,trim=end_frame=300,scale=1920:1080:flags=lanczos,format=yuv420p,setsar=1[b];
[a][b]concat=n=2:v=1[v]" -map "[v]" -map 0:a -r 30 -c:v libx264 -preset medium -profile:v high -b:v 18M -maxrate 26M -bufsize 36M -g 60 \
-color_primaries bt709 -color_trc bt709 -colorspace bt709 -color_range tv -c:a aac -b:a 192k -t 20 -movflags +faststart clip/quality-clip.mp4
