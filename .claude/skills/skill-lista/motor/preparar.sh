#!/usr/bin/env bash
# Monta a pasta de trabalho (motor + modelos do MediaPipe). uso: bash motor/preparar.sh <pasta-de-trabalho>
set -euo pipefail
M="$(cd "$(dirname "$0")" && pwd)"; W="${1:?passe a pasta de trabalho}"; mkdir -p "$W/models"
cp -r "$M"/. "$W"/; for f in "$M"/../exemplos/*.py; do [ -e "$W/$(basename "$f")" ] || cp "$f" "$W"/; done
python3 - <<'P' 2>/dev/null || pip install -q scipy mediapipe opencv-contrib-python-headless
import scipy, mediapipe, cv2; cv2.ximgproc.guidedFilter
P
U=https://storage.googleapis.com/mediapipe-models
[ -s "$W/models/pose_landmarker_heavy.task" ] || curl -sSfL -o "$W/models/pose_landmarker_heavy.task" "$U/pose_landmarker/pose_landmarker_heavy/float16/latest/pose_landmarker_heavy.task" &
[ -s "$W/models/selfie_multiclass_256x256.tflite" ] || curl -sSfL -o "$W/models/selfie_multiclass_256x256.tflite" "$U/image_segmenter/selfie_multiclass_256x256/float32/latest/selfie_multiclass_256x256.tflite" &
wait; ls "$W"/models/pose_landmarker_heavy.task "$W"/models/selfie_multiclass_256x256.tflite; echo "pronto: $W"
