# montar.sh <cfg> <dir>: 4 partes em paralelo + junção
cd "$(dirname "$0")"; for k in 0 1 2 3; do python3 split.py parte $1 $k & done; wait
for k in 0 1 2 3; do echo "file p$k.mp4"; done > $2/l.txt
ffmpeg -v error -y -f concat -safe 0 -i $2/l.txt -an -c:v libx264 -preset fast -crf 17 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -movflags +faststart $2/final.mp4; rm -f $2/p?.mp4; touch $2/pronto
