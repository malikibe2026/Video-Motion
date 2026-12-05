#!/bin/bash
# Applies the film's one grade to every photo layer (run after gen.py).
cd /home/user/Video-Motion/video/dakwah-usia-muda
G='{"preset":"muted-editorial","intensity":0.45,"details":{"vignette":0.28,"grain":0.1}}'
for pair in s1:s1-photo s2:s2-photo s3:s3-photo s4:s4-photo s5:s5-photo s6:s6-col s6:s6-grey s7:s7-photo s8:s8-photoA s8:s8-photoB s9:s9-photo s10:s10-photo s11:s11-photo; do
  f=${pair%%:*}; sel=${pair##*:}
  npx --prefix /home/user/video-edit hyperframes media-treatment --file compositions/$f.html --selector "#$sel" --grading "$G" --apply --json 2>/dev/null | python3 -c "import json,sys;d=json.load(sys.stdin);print('$sel', d.get('ok'), (d.get('error') or {}).get('message',''))"
done
