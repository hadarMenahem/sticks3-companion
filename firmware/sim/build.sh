#!/usr/bin/env bash
# Builds Cherry's real firmware (src/main.cpp + src/face.cpp) as a desktop program
# using M5Stack's own PC mode of M5GFX/M5Unified (SDL2 window). Linux or macOS.
#   Needs: g++ (or clang++), git, SDL2 dev files  (Ubuntu: sudo apt install libsdl2-dev
#                                                  macOS:  brew install sdl2)
# Run from the sim/ folder:  bash build.sh && ./cherry_sim
set -e
cd "$(dirname "$0")"
LIBS=libs
mkdir -p "$LIBS" obj
# Same library versions as the firmware (platformio.ini).
[ -d "$LIBS/M5GFX" ]     || git clone -q --depth 1 -b 0.3.0 https://github.com/m5stack/M5GFX.git     "$LIBS/M5GFX"
[ -d "$LIBS/M5Unified" ] || git clone -q --depth 1 -b 0.3.0 https://github.com/m5stack/M5Unified.git "$LIBS/M5Unified"

CXX=${CXX:-g++}
SDL_CFLAGS=$(sdl2-config --cflags 2>/dev/null || echo "")
SDL_LIBS=$(sdl2-config --libs 2>/dev/null || echo "-lSDL2")
FLAGS="-std=c++17 -O1 -w -I$LIBS/M5GFX/src -I$LIBS/M5Unified/src -I../lib/minimp3 $SDL_CFLAGS
  -DM5GFX_BOARD=board_M5StickS3 -DM5GFX_SCALE=2 -DM5GFX_ROTATION=${ROTATION:-3}
  -include arduino_shim.h"

SRCS="$(find $LIBS/M5GFX/src -name '*.cpp' -o -name '*.c' | grep -v '/platforms/esp32')
      $(find $LIBS/M5Unified/src -name '*.cpp')
      ../src/face.cpp ../src/voice.cpp ../src/main.cpp sim_main.cpp"
OBJS=""
for f in $SRCS; do
  o="obj/$(echo "$f" | tr '/.' '__').o"
  OBJS="$OBJS $o"
  # Libraries are compiled once; Cherry's own files every time.
  if [ ! -f "$o" ] || [[ "$f" != $LIBS/* ]]; then
    $CXX -x c++ $FLAGS -c "$f" -o "$o" &
    while [ "$(jobs -r | wc -l)" -ge 8 ]; do sleep 0.1; done
  fi
done
wait
$CXX $OBJS -o cherry_sim $SDL_LIBS -lpthread
echo "Built ./cherry_sim  (Space = front button, hold S = shake, L/R = turn the window, 1-6 = zoom)"
