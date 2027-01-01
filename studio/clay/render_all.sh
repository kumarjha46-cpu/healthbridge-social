#!/bin/bash
# clay/render_all.sh stories/<slug> [langs]  -> timeline, sound and video for every language, one after the other (about 10 to 15 minutes each; run it in the background)
cd "$(dirname "$0")/.."; S=${1%/}; shift; for l in ${*:-bn ru ar en fr}; do python3 clay/timeline.py "$S" $l && node clay/render.js "$S" $l render || echo "FAILED $l"; done; echo "ALL DONE"
