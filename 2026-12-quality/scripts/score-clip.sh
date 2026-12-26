#!/bin/bash
# Scores one export against its uploaded clip, frames 30-569 (all scenes). Usage: score-clip.sh <clip 1|2|3> <tool> [ref file] [name] [out file]
# Area per clip = free of captions and watermarks in every tool: clips 1-2 x720 y160 1200x432, clip 3 x260 y570 820x390.
cd "$(dirname "$0")/.." || exit 1
c=$1; t=$2; name=${4:-area}
case $c in 1) ref=clip/quality-clip.mp4; pre=q-;; 2) ref=clip2/quality-clip-2.mp4; pre=c2-;; 3) ref=clip3/quality-clip-3.mp4; pre=c3-;; esac
if [ $c = 3 ]; then S=1080:1920; crop=820:390:260:570; s=540:960; sc=410:194:130:286; else S=1920:1080; crop=1200:432:720:160; s=960:540; sc=600:216:360:80; fi
ref=${3:-$ref}; out=${5:-exports/$pre$t.mp4}; [ -f "$out" ] || out=exports/c$c-$t.mp4
f() { echo "settb=1/1000,setpts=N*20,scale=$1:flags=bicubic:out_range=tv,crop=$2,format=yuv420p"; }
best=; bo=0; all=
for o in -1 0 1; do
  a=0; b=0; [ $o -lt 0 ] && a=$((-o)); [ $o -gt 0 ] && b=$o
  m=$(ffmpeg -nostdin -hide_banner -i "$out" -i "$ref" -filter_complex "[0:v]trim=start_frame=$((30+b)):end_frame=$((90+b)),$(f $s $sc)[a];[1:v]trim=start_frame=$((30+a)):end_frame=$((90+a)),$(f $s $sc)[b];[a][b]psnr" -an -frames:v 60 -f null - 2>&1 | grep -oE 'average:(inf|[0-9.]+)' | tail -1 | cut -d: -f2 | sed 's/inf/99/')
  if [ -z "$best" ] || [ "$(echo "$m > $best" | bc)" = 1 ]; then best=$m; bo=$o; fi; all="$all $o:$m"
done
a=0; b=0; [ $bo -lt 0 ] && a=$((-bo)); [ $bo -gt 0 ] && b=$bo
j=results/v2-c$c-$t-$name.json
ffmpeg -nostdin -v error -i "$out" -i "$ref" -filter_complex "[0:v]trim=start_frame=$((30+b)):end_frame=$((570+b)),$(f $S $crop)[a];[1:v]trim=start_frame=$((30+a)):end_frame=$((570+a)),$(f $S $crop)[b];[a][b]libvmaf=n_threads=2:feature=name=psnr:shortest=1:log_fmt=json:log_path=$j" -an -f null - || exit 1
python3 -I - "$c" "$t" "$name" "$bo" "$j" "$all" <<'P'
import json,sys
c,t,n,o,p,al=sys.argv[1:]; f=json.load(open(p))['frames']
v=[x['metrics']['vmaf'] for x in f]; y=[x['metrics']['psnr_y'] for x in f]
s=sorted(v); k=max(1,len(s)//20); m=lambda a:sum(a)/len(a)
low=[i+30 for i,x in enumerate(v) if x<m(v)-15]
print(f"clip{c} {t:16} {n:6} off {o:>2} n {len(v)} VMAF {m(v):5.1f} worst5% {m(s[:k]):5.1f} PSNR {m(y):.1f} low {low[:4]}x{len(low)} |{al}")
P
