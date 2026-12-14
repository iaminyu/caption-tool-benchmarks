#!/bin/sh
# mark.sh runs/<name> <event>  — writes the moment of a test step (file picked, captions shown, export done…).
python3 -c "import json,sys,time; print(json.dumps({'t': round(time.time(),3), 'event': sys.argv[1]}))" "$2" >> "$1/marks.jsonl"
