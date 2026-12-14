#!/bin/sh
# stop.sh <tool> — mark the end after 10 s, stop sampling and print the per-step bytes.
cd "$(dirname "$0")/.." && R=runs/$1 && sleep 10 && scripts/mark.sh $R end && kill $(cat $R/sampler.pid) 2>/dev/null
python3 scripts/analyze.py $R | tee $R/summary.txt; python3 scripts/analyze.py $R --json > $R/summary.json
