# junta as 4 partes e mantem o audio original do arquivo do cliente
for k in 0 1 2 3; do echo "file p$k.mp4"; done > l.txt
ffmpeg -v error -y -f concat -i l.txt -i ../vid3/v.bin -map 0:v -map 1:a -af aresample=async=1:first_pts=0 -c:v libx264 -preset fast -crf 20.5 -profile:v high -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:a aac -b:a 256k -t 34.9 -movflags +faststart final.mp4
