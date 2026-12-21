#!/bin/bash
# Mezcla de música (con ducking) y efectos. Uso: bash mix.sh
set -e
cd "$(dirname "$0")"
D=57.6; FX=../../sonido/efectos
ffmpeg -y -v error -ss 13 -t $D -i assets/musica-680.mp3 -i assets/voz.wav -filter_complex \
"[0:a]aresample=48000,loudnorm=I=-34:TP=-6:LRA=7,aresample=48000[m];[1:a]aresample=48000,apad=whole_dur=$D[v];[m][v]sidechaincompress=threshold=0.02:ratio=8:attack=40:release=700[d];[d]afade=t=in:d=1.5,afade=t=out:st=54.1:d=3.5[o]" \
-map "[o]" -t $D -ar 48000 -ac 2 assets/musica.wav
# efecto  segundo  volumen  [recorte]
EV="impacto-788 0.15 0.22 3
whoosh-1492 0.5 0.12
whoosh-1492 1.7 0.12
click-275 2.42 0.3
whoosh-1492 2.8 0.12
whoosh-1492 3.8 0.3
pasos-532 4.1 0.4 2.6
pop-2354 4.5 0.35
pop-2354 6.5 0.3
transicion-1490 8.0 0.3
pasos-532 8.3 0.4 1.5
pop-2354 10.7 0.35
click-275 10.95 0.3
click-275 11.2 0.3
pop-2354 11.4 0.35
whoosh-1492 11.55 0.1
click-275 12.0 0.35
pop-2354 12.15 0.35
click-275 12.42 0.3
click-275 12.64 0.3
click-275 12.86 0.3
whoosh-1492 13.0 0.3
brillo-871 14.4 0.2
pop-2354 14.7 0.3
brillo-871 17.05 0.25
pop-2354 17.2 0.3
subida-1144 17.7 0.12 1.7
impacto-788 19.3 0.3 4
brillo-871 19.5 0.3
brillo-871 20.3 0.2
pop-2354 20.35 0.35
pop-2354 22.76 0.4
whoosh-1492 24.2 0.3
whoosh-1492 24.7 0.12
pop-2354 25.45 0.35
whoosh-1492 25.8 0.12
click-275 26.5 0.3
pop-2354 26.5 0.35
whoosh-1492 26.85 0.12
pop-2354 27.55 0.35
transicion-1490 28.2 0.3
click-275 30.6 0.35
pop-2354 31.15 0.3
pop-2354 31.5 0.25
pop-2354 31.85 0.25
pop-2354 32.2 0.25
subida-1144 32.5 0.1 1.6
impacto-788 34.1 0.3 3
impacto-788 35.9 0.22 2.5
whoosh-1492 36.4 0.3
subida-1144 38.4 0.08 2.0
impacto-788 41.4 0.15 2.5
subida-1144 45.0 0.12 1.7
brillo-871 46.65 0.35
whoosh-1492 46.6 0.2
brillo-871 47.4 0.2
transicion-1490 49.0 0.3
whoosh-1492 50.15 0.1
brillo-871 50.9 0.3
whoosh-1492 51.85 0.1
brillo-871 52.6 0.3
whoosh-1492 53.25 0.1
brillo-871 54.0 0.25
impacto-788 54.3 0.3 3.2
pop-2354 55.0 0.3"
IN=(); FC=""; MIX=""; i=0
while read -r f t v c; do
  IN+=(-i "$FX/$f.mp3"); ms=$(python3 -c "print(int($t*1000))")
  tr=""; [ -n "$c" ] && tr="atrim=0:$c,afade=t=out:st=$(python3 -c "print($c-0.5)"):d=0.5,"
  FC+="[$i:a]aresample=48000,aformat=channel_layouts=stereo,${tr}volume=$v,adelay=$ms|$ms[a$i];"; MIX+="[a$i]"; i=$((i+1))
done <<< "$EV"
ffmpeg -y -v error "${IN[@]}" -filter_complex "${FC}${MIX}amix=inputs=$i:normalize=0,apad=whole_dur=$D[o]" -map "[o]" -t $D -ar 48000 -ac 2 assets/sfx.wav
for f in voz musica sfx; do echo $f $(ffprobe -v error -show_entries format=duration -of csv=p=0 assets/$f.wav) $(ffmpeg -i assets/$f.wav -af volumedetect -f null - 2>&1 | grep -o "mean_volume: [-0-9.]* dB\|max_volume: [-0-9.]* dB" | tr '\n' ' ') $(ffmpeg -i assets/$f.wav -af ebur128 -f null - 2>&1 | grep "I:" | tail -1); done
