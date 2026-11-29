#!/usr/bin/env bash
# Prepara os brutos: cor do iPhone (HDR HLG) -> SDR 1080x1920 e detecção do corpo em cada clipe.
# uso: JEAN_WORK=<pasta-de-trabalho> bash motor/preparar.sh <pasta-com-os-brutos>
set -euo pipefail
M="$(cd "$(dirname "$0")" && pwd)"
export JEAN_WORK="${JEAN_WORK:-$PWD/jean-trabalho}"; W="$JEAN_WORK"
RAW="${1:?passe a pasta com os .MOV}"
mkdir -p "$W"/{sdr,det,models,segs,test}
python3 -c "import scipy, mediapipe, cv2" 2>/dev/null || pip install -q scipy
MP=https://storage.googleapis.com/mediapipe-models
[ -s "$W/models/pose_landmarker_heavy.task" ] || curl -sSfL -o "$W/models/pose_landmarker_heavy.task" "$MP/pose_landmarker/pose_landmarker_heavy/float16/latest/pose_landmarker_heavy.task"
[ -s "$W/models/selfie_multiclass_256x256.tflite" ] || curl -sSfL -o "$W/models/selfie_multiclass_256x256.tflite" "$MP/image_segmenter/selfie_multiclass_256x256/float32/latest/selfie_multiclass_256x256.tflite"
HDR="zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,eq=saturation=0.88:gamma=1.04,scale=1080:1920"
for f in "$RAW"/*.MOV "$RAW"/*.mov "$RAW"/*.mp4; do
  [ -f "$f" ] || continue
  b=$(basename "${f%.*}"); [ -s "$W/sdr/$b.mp4" ] && continue
  trc=$(ffprobe -v error -select_streams v:0 -show_entries stream=color_transfer -of csv=p=0 "$f")
  case "$trc" in arib-std-b67|smpte2084) VF="$HDR";; *) VF="scale=1080:1920,format=yuv420p";; esac
  ffmpeg -v error -y -i "$f" -vf "$VF" -c:v libx264 -crf 12 -preset medium -an \
    -color_primaries bt709 -color_trc bt709 -colorspace bt709 "$W/sdr/$b.mp4" &
done; wait
for v in "$W"/sdr/*.mp4; do
  b=$(basename "${v%.mp4}"); [ -s "$W/det/$b.npz" ] && continue
  python3 "$M/detect.py" "$v" "$W/det/$b.npz" 2>&1 | grep "pose detected" &
done; wait
echo "pronto: $W/sdr (vídeos SDR) e $W/det (corpo detectado)"
