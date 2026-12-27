for k in 0 1 2 3; do echo "file p$k.mp4"; done > l.txt
ffmpeg -v error -y -f concat -i l.txt -an -c:v libx264 -preset fast -crf 18 -profile:v high -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -movflags +faststart final.mp4
