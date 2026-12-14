#!/bin/sh
# start.sh <tool> — start sampling for one tool's run, record a 10 s idle baseline, then mark "pick".
cd "$(dirname "$0")/.." && R=runs/$1 && mkdir -p $R && rm -f $R/net.jsonl $R/marks.jsonl
nohup python3 scripts/sample.py $R/net.jsonl > $R/sampler.log 2>&1 &
echo $! > $R/sampler.pid
sleep 2; scripts/mark.sh $R idle; sleep 10; scripts/mark.sh $R pick; echo "sampling $R"
