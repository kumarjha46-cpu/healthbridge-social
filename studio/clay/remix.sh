#!/bin/bash
# clay/remix.sh stories/<slug> <langs>  -> new sound on films that are already rendered (after a change in sound.py or timeline.py; the spoken lines must be the same)
cd "$(dirname "$0")/.."; S=${1%/}; shift; W=${HB_WORK:-/home/claude/hb_work}/$(basename "$S"); for l in "$@"; do python3 clay/timeline.py "$S" $l && ffmpeg -v error -y -i "$W/$l.mp4" -i "$W/$l.wav" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart "$W/$l.new.mp4" && mv "$W/$l.new.mp4" "$W/$l.mp4" && echo "remixed $l"; done
