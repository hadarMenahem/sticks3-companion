#!/bin/bash
# Converts one ElevenLabs master (audio_master/) into the louder stick format (data/voice/).
# Usage: bash tools/make_loud.sh audio_master/<id>.mp3 data/voice/<id>.mp3 -11   (-15 for whispered/soft lines)
in=$1; out=$2; T=$3
PRE="silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.05,areverse,silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.15,areverse,highpass=f=200,acompressor=threshold=-22dB:ratio=3:attack=3:release=120"
L=$(ffmpeg -nostdin -i "$in" -af "$PRE,ebur128" -f null - 2>&1 | grep -A1 "Integrated loudness" | grep -oE "I: +[-0-9.]+" | tail -1 | grep -oE "[-0-9.]+$")
G=$(python3 -c "print(round($T-($L),2))")
ffmpeg -nostdin -loglevel error -y -i "$in" -af "$PRE,volume=${G}dB,alimiter=limit=0.89:attack=2:release=50:level=false,aresample=22050" -ac 1 -c:a libmp3lame -b:a 32k "$out"
echo "$(basename $in) L=$L gain=$G"
