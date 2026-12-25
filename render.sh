#!/bin/bash
# Rend le montage et la version guide dans build/. Rushes : dossier rushes/ ou $RUSHES.
set -e
cd "$(dirname "$0")"
export RUSHES="${RUSHES:-$PWD/rushes}"
bash cut.sh edl.txt
python3 ambiance.py
python3 guide.py
F=build/spa-finlandais-montage.mp4
ffmpeg -v error -y -f concat -safe 0 -i build/list.txt -i build/amb.wav -vf "fade=t=out:st=34.4:d=0.5" -map 0:v -map 1:a -c:v libx264 -preset fast -crf 20 -maxrate 10M -bufsize 20M -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 192k -movflags +faststart -shortest "$F"
ffmpeg -v error -y -i "$F" -vf "scale=720:-2,ass=build/guide.ass" -c:v libx264 -preset veryfast -crf 25 -c:a copy -movflags +faststart build/spa-finlandais-guide-voix-off.mp4
