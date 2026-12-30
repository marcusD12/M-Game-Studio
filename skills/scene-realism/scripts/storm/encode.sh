#!/bin/sh
set -eu
# From the directory containing the pass images. Pass the scripts directory and output directory.
here=$(cd "$(dirname "$0")" && pwd)
mkdir -p "$2"
g++ -std=c++17 -O3 "$here/wipe.cpp" -o ./wipe
./wipe
python "$here/verify_walk.py" "$1" . > "$2/verification.json"
for pattern in 'wipe-%d.ppm' '%d_6.ppm'; do
    name=Forest-Wipe
    if [ "$pattern" = '%d_6.ppm' ]; then name=Forest-Walk; fi
    ffmpeg -loglevel error -nostdin -n -framerate 30 -start_number 1 -i "$pattern" -an -frames:v 240 -c:v libx264 -preset fast -crf 15 -threads 4 -pix_fmt yuv420p -movflags +faststart "$2/$name.mp4"
    ffprobe -loglevel error -select_streams v -count_frames -show_entries stream=codec_name,width,height,r_frame_rate,nb_read_frames,duration "$2/$name.mp4"
done
