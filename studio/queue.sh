#!/bin/bash
# ./queue.sh stories/<slug> <YYYY-MM-DD>  -> copies the five finished videos and their captions into queue/<date>/ for the posting task
set -e
cd "$(dirname "$0")"; S=${1%/}; D=$2; Q=../queue/$D; W=${HB_WORK:-/home/claude/hb_work}/$(basename "$S"); mkdir -p "$Q"
python3 - "$S" "$D" "$Q" "$W" <<'P'
import sys, json, os, shutil, subprocess
S, D, Q, W = sys.argv[1:]; J = json.load(open(S+'/story.json')); out = {}
for l in ('bn', 'ru', 'ar', 'en', 'fr'):
    f = f'{W}/{l}.mp4'; p = J['posts'][l]
    d = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f])); mb = os.path.getsize(f)/1e6
    assert 20 <= d <= 88, (l, 'length', d); assert mb < 40, (l, 'size', mb); assert len(p['yt_title']) <= 100, (l, 'title too long'); assert '87961 77360' in p['caption'] and '95997' not in json.dumps(p), (l, 'phone number')
    shutil.copy(f, f'{Q}/{l}.mp4'); out[l] = dict(video_url=f'https://raw.githubusercontent.com/kumarjha46-cpu/healthbridge-social/main/queue/{D}/{l}.mp4', seconds=round(d, 1), **p)
json.dump(dict(date=D, slug=J['slug'], topic=J['topic'], languages=out), open(Q+'/index.json', 'w'), ensure_ascii=False, indent=1); print('queued', D, {l: v['seconds'] for l, v in out.items()})
P
