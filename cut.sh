#!/bin/bash
# seg start dur_out speed  -> 1080x1920 30fps silent clips
S=$(cd "$(dirname "$0")" && pwd)/build; U=${RUSHES:-$(dirname "$S")/rushes}/
rm -rf $S/seg; mkdir -p "$S/seg"; i=0
while read id st du sp ex; do [ -z "$id" ] && continue
 i=$((i+1)); n=$(printf %02d $i); f=$(ls $U*IMG_$id.* | head -1)
 fr=$(python3 -c "print(round($du*30))"); len=$(python3 -c "print($du*$sp+0.3)")
 echo "$S/seg/$n.mp4|$f|$st|$len|$sp|$fr|${ex:-null}"
done < $1 > $S/jobs
one(){ IFS='|' read o f st len sp fr ex <<<"$1"
 ffmpeg -nostdin -v error -y -ss $st -t $len -i "$f" -an -vf "setpts=(PTS-STARTPTS)/$sp,fps=30,scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,$ex,setsar=1,format=yuv420p" -frames:v $fr -c:v libx264 -preset veryfast -crf 14 -threads 2 "$o"; }
export -f one; tr '\n' '\0' < $S/jobs | xargs -0 -P3 -I{} bash -c 'one "$1"' _ {}
for x in $S/seg/*.mp4; do echo "file '$x'"; done > $S/list.txt
