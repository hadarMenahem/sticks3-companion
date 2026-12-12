# Desktop simulator

Runs Cherry's **real firmware code** (`../src/main.cpp`, `face.cpp` and `voice.cpp`) in a window on your
computer, with sound: the voice lines are read from `../data/voice` (or a `voice` folder next to the program), using M5Stack's own "PC mode" of the M5GFX and M5Unified libraries (they draw into an SDL2
window instead of the LCD). The window is the StickS3's 240 x 135 screen, shown twice as big.

![calm, happy, dizzy, blink](../../docs/images/simulator.png)

## Run it, step by step

You type a few commands into the **Terminal**, a window where you type instructions instead of clicking.
Copy each line exactly, paste it, and press Enter. Wait until it finishes before the next one.

Mac and Linux: first, put the whole repository folder (`sticks3-companion`) somewhere easy on your computer, for example your Desktop.

### Mac

1. Open Terminal: press Cmd + Space, type `Terminal`, press Enter.
2. Install Apple's developer tools (a window pops up, click Install, takes a few minutes):
   `xcode-select --install`
3. Install Homebrew, a free installer for tools like SDL2 (it asks for your Mac password; letters don't show while you type, that's normal):
   `/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"`
   At the end it may print two or three "Next steps" lines starting with `echo` or `eval`. Copy and run those too.
4. Install SDL2 (the part that draws the window): `brew install sdl2`
5. Go into the simulator folder: `cd ~/Desktop/sticks3-companion/firmware/sim`
6. Build and start Cherry: `bash build.sh && ./cherry_sim`

Steps 2 to 4 are once only. Next time, just steps 1, 5 and 6.

### Windows (easiest: nothing to install)

The ready-made `cherry-sim-windows.zip` is not stored in this repository (it's a build output).
Build it on Linux with `bash build_windows.sh` (needs mingw-w64), copy the zip to Windows, extract it,
and double-click `cherry_sim.exe`.
If Windows says "Windows protected your PC", click "More info", then "Run anyway".
Rebuild the zip whenever the code changes.

(Building it yourself on Windows is also possible through WSL, the Linux steps below inside Ubuntu.)

### Linux (Ubuntu)

`sudo apt install build-essential git libsdl2-dev`, then in the `sim` folder `bash build.sh && ./cherry_sim`.

The first build takes a minute or two; later ones are quick.

## Keys

| Key | Acts like |
| --- | --- |
| Space or Left arrow | front button (KEY1, `BtnA`) -> happy face |
| Hold S | shaking the device -> dizzy face |
| L / R | turn the window |
| 1 - 6 | zoom |

## What it can and can't tell you

- Good for: how faces, animations, timing of moods and button logic look and behave. Any change to
  `src/` shows up after `bash build.sh`.
- Not real: the motion sensor (S key fakes a strong shake, so the shake *threshold* still needs the
  real device), true speed and frame rate of the ESP32-S3, battery, Wi-Fi, microphone.
- Speaker: M5Unified's PC mode can play `M5.Speaker` sounds through the computer's speakers (seen in
  its source code, not tried with Cherry yet).

## Files

- `sim_main.cpp`: opens the window and maps keys to buttons.
- `arduino_shim.h`: desktop versions of the few Arduino functions Cherry uses (`millis`, `random`, `Serial`...).
- `build.sh`: downloads M5GFX/M5Unified 0.3.0 (same as `platformio.ini`) into `libs/` and builds `cherry_sim`.
- The only change in the firmware itself: in `updateShake()`, a block that is compiled **only** in the
  desktop build reads the S key instead of the sensor. The device build is unchanged.
