#!/usr/bin/env bash
# Renderiza todas as cenas de motor/scenes.py (4 em paralelo) e junta num MP4 SEM ÁUDIO.
# uso: JEAN_WORK=<pasta-de-trabalho> bash motor/montar.sh <saida.mp4>
set -euo pipefail
M="$(cd "$(dirname "$0")" && pwd)"
export JEAN_WORK="${JEAN_WORK:-$PWD/jean-trabalho}"; W="$JEAN_WORK"
OUT="${1:?passe o arquivo de saída}"
mkdir -p "$W/segs" "$(dirname "$OUT")"
n=$(cd "$M" && python3 -c "import scenes; print(len(scenes.SCENES))" 2>/dev/null | tail -1)
for ((i=0; i<n; i++)); do
  python3 "$M/render_scene.py" $i 2>&1 | grep -E "^scene|Error|Trace" &
  if (( (i+1) % 4 == 0 )); then wait; fi
done; wait
: > "$W/segs/list.txt"; for ((i=0; i<n; i++)); do echo "file 'seg_$i.mp4'" >> "$W/segs/list.txt"; done
ffmpeg -v error -y -f concat -safe 0 -i "$W/segs/list.txt" -map 0:v -c:v libx264 -crf 17 -preset slow -pix_fmt yuv420p \
  -color_primaries bt709 -color_trc bt709 -colorspace bt709 -an -movflags +faststart "$OUT"
ffprobe -v error -show_entries format=duration:stream=codec_type,width,height -of compact "$OUT"
