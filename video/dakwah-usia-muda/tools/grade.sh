#!/bin/bash
# Applies each scene's grade (from tools/grade_jobs.json, written by gen_scenes.py).
# HF: command that runs the hyperframes CLI (default: npx hyperframes).
cd "$(dirname "$0")/.."
HF=${HF:-"npx hyperframes"}
python3 -c "
import json
for f,sel,g in json.load(open('tools/grade_jobs.json')): print(f, sel, json.dumps(g))
" | while read -r f sel g; do
  $HF media-treatment --file compositions/$f.html --selector "#$sel" --grading "$g" --apply --json 2>/dev/null \
    | python3 -c "import json,sys;d=json.load(sys.stdin);print('$sel', 'ok' if d.get('ok') else d.get('error'))"
done
