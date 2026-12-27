# montar.sh <cfg> <dir>: 4 partes em paralelo + junção
cd "$(dirname "$0")"; for k in 0 1 2 3; do python3 split.py parte $1 $k & done; wait
for k in 0 1 2 3; do echo "file p$k.mp4"; done > $2/l.txt
A=-an; [ -f $2/voz.wav ] && A="-i $2/voz.wav -map 0:v -map 1:a -c:a aac -b:a 192k"
ffmpeg -v error -y -f concat -safe 0 -i $2/l.txt $A -c:v libx264 -preset fast -crf 17 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -movflags +faststart $2/final.mp4; rm -f $2/p?.mp4; touch $2/pronto
