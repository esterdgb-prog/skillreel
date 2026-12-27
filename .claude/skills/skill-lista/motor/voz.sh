# voz.sh <dir>: áudio do corte em -14 LUFS (2 passadas, sem mexer no timbre)
F="highpass=f=80,acompressor=threshold=-22dB:ratio=3:attack=5:release=120:makeup=1"
J=$(ffmpeg -hide_banner -nostats -i $1/c.mov -vn -af "$F,loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json" -f null - 2>&1 | sed -n '/^{/,/^}/p')
g(){ echo "$J" | grep "\"$1\"" | grep -o '[-0-9.]*' | tail -1; }
ffmpeg -v error -y -i $1/c.mov -vn -af "$F,loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset)" -ar 48000 $1/voz.wav
ffmpeg -hide_banner -nostats -i $1/voz.wav -af ebur128=peak=true:framelog=quiet -f null - 2>&1 | egrep " I:|Peak:"
