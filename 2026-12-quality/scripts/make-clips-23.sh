#!/bin/bash
# Clips 2 and 3 of the quality test: 20 s, 30 fps, 1080p, H.264 ~18 Mbps. NASA, public domain.
# 2 = Gentry Barnett interview (landscape, 4K 59.94 -> every second frame). 3 = Zena Cardman, cut to 9:16 from 4K.
cd "$(dirname "$0")/.." || exit 1
enc="-c:v libx264 -preset medium -profile:v high -pix_fmt yuv420p -b:v 18M -maxrate 26M -bufsize 36M -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:a aac -b:a 192k -ar 48000 -t 20 -movflags +faststart"
mkdir -p clip2/parts clip3/parts
ffmpeg -nostdin -v error -y -ss 3 -i source/barnett-88-118.mp4 -vf "fps=30000/1001,setpts=N/30/TB,scale=1920:1080:flags=lanczos" -r 30 $enc clip2/quality-clip-2.mp4 &
ffmpeg -nostdin -v error -y -ss 2.2 -i source/cardman-100-130.mp4 -vf "setpts=N/30/TB,crop=1214:2160:1256:0,scale=1080:1920:flags=lanczos,setsar=1" -r 30 $enc clip3/quality-clip-3.mp4 &
wait
for n in 2 3; do split -b 9500000 -d -a 2 clip$n/quality-clip-$n.mp4 clip$n/parts/c$n-part-; done
