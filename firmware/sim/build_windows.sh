#!/usr/bin/env bash
# Cross-builds cherry_sim.exe for Windows on a Linux machine (used by Claude in the cloud).
# Needs: mingw-w64 (apt install mingw-w64), git, curl. Output: windows/cherry-sim-windows.zip
# Run from the sim/ folder:  bash build_windows.sh
set -e
cd "$(dirname "$0")"
LIBS=libs; OUT=obj_win; SDLV=2.30.9
mkdir -p "$LIBS" "$OUT" windows
[ -d "$LIBS/M5GFX" ]     || git clone -q --depth 1 -b 0.3.0 https://github.com/m5stack/M5GFX.git     "$LIBS/M5GFX"
[ -d "$LIBS/M5Unified" ] || git clone -q --depth 1 -b 0.3.0 https://github.com/m5stack/M5Unified.git "$LIBS/M5Unified"
if [ ! -d "$LIBS/SDL2-$SDLV" ]; then
  curl -sSL "https://github.com/libsdl-org/SDL/releases/download/release-$SDLV/SDL2-devel-$SDLV-mingw.tar.gz" | tar xz -C "$LIBS"
fi
SD="$LIBS/SDL2-$SDLV/x86_64-w64-mingw32"
CXX=x86_64-w64-mingw32-g++-posix
FLAGS="-std=c++17 -Os -w -ffunction-sections -fdata-sections -I$LIBS/M5GFX/src -I$LIBS/M5Unified/src -I../lib/minimp3
  -I$SD/include -I$SD/include/SDL2 -DM5GFX_BOARD=board_M5StickS3 -DM5GFX_SCALE=2 -DM5GFX_ROTATION=3
  -include arduino_shim.h"
SRCS="$(find $LIBS/M5GFX/src -name '*.cpp' -o -name '*.c' | grep -v '/platforms/esp32')
      $(find $LIBS/M5Unified/src -name '*.cpp')
      ../src/face.cpp ../src/voice.cpp ../src/main.cpp sim_main.cpp"
OBJS=""
for f in $SRCS; do
  o="$OUT/$(echo "$f" | tr '/.' '__').o"; OBJS="$OBJS $o"
  if [ ! -f "$o" ] || [[ "$f" != $LIBS/* ]]; then
    $CXX -x c++ $FLAGS -c "$f" -o "$o" &
    while [ "$(jobs -r | wc -l)" -ge 8 ]; do sleep 0.1; done
  fi
done
wait
PKG=$(mktemp -d)
$CXX $OBJS -o "$PKG/cherry_sim.exe" -L$SD/lib -lmingw32 -lSDL2main -lSDL2 -static-libgcc -static-libstdc++ \
  -Wl,-Bstatic -lpthread -Wl,-Bdynamic -mwindows -Wl,--gc-sections -s
cp "$SD/bin/SDL2.dll" windows/HOW-TO-RUN.txt "$PKG/"
cp -r ../data/voice "$PKG/voice"   # Cherry's recorded lines, read from a folder next to the .exe
rm -f windows/cherry-sim-windows.zip
(cd "$PKG" && python3 -m zipfile -c "$OLDPWD/windows/cherry-sim-windows.zip" cherry_sim.exe SDL2.dll HOW-TO-RUN.txt voice)
echo "Built windows/cherry-sim-windows.zip"
