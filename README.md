# Cherry: a StickS3 companion

A small companion gadget I'm building for my niece on an M5Stack StickS3 (ESP32-S3).
It shows an animated face and talks in Hebrew, using only voice lines recorded in advance.

> **Early prototype, in progress.**

## What works now

Everything below runs offline on the stick. The firmware does not use Wi-Fi, Bluetooth or the
microphone, and it can only play the recorded lines stored on the device.

- **Animated face.** A soft pink screen with a calm face that blinks by itself every 2 to 5 seconds
  (sometimes a quick double blink).
- **Shake it: dizzy face and voice.** The BMI270 accelerometer is read every frame (about 30 times
  a second). When the stick is still it reads about 1 g whatever way up it is, so the code
  measures how far the reading is from 1 g and smooths that value over a few frames, so single bumps
  are ignored. When the smoothed value goes above 0.6 g, the face turns dizzy (spinning spiral eyes,
  wobbly mouth) and Cherry says one of 4 dizzy lines. The dizzy face stays while the shaking goes
  on, plus 2.5 seconds, and then Cherry says a "phew" line.
- **Press the front button: happy face and voice.** Squinty smiling eyes, a big open smile and rosy
  cheeks for 2 seconds, plus one of 5 happy lines. Pressing fast doesn't pile up lines.
- **Talking mouth.** While a line plays on the calm face, the mouth opens and closes.
- **Hello, idle lines and battery lines.** It says hello when switched on. Left alone, it says a small
  line or a silly sound every 1 to 2 minutes, at most 3 times, then stays quiet until someone plays<img width="1536" height="2048" alt="WhatsApp Image 2026-12-12 at 19 22 57" src="https://github.com/user-attachments/assets/4104840a-9919-4f63-bdfe-a9320be76b2f" />
<img width="1536" height="2048" alt="WhatsApp Image 2026-12-12 at 19 22 57" src="https://github.com/user-attachments/assets/42ed43ee-8620-4565-b641-6c74308663ca" />

  with it again. It says when the battery is low (15% or less), when it's plugged in and when it's full.
- **Variety.** For each event it picks a random variant and never plays the same one twice in a row.

How faces and audio are played:

- **Faces** are drawn in code (no image files): each frame is drawn into an off-screen canvas and
  then copied to the 240 x 135 screen in one go, so it doesn't flicker.
- **Audio** is 95 short Hebrew MP3 lines (about 0.9 MB) stored in a LittleFS file area on the
  stick's flash. A line is loaded into memory, decoded a bit at a time with the
  [minimp3](https://github.com/lieff/minimp3) decoder and sent to the built-in speaker through
  M5Unified. The volume is capped at 75% (M5Stack's limit on battery), and the speaker amplifier
  is switched off after a second of quiet.

The voice lines were made with an ElevenLabs Voice Design voice (an AI voice, not a real person's
recording). Every line is listed in [docs/SCRIPT.md](docs/SCRIPT.md), so you can read everything
the toy can say.

## Demo

![Demo: Cherry blinking, smiling and getting dizzy](docs/images/demo.gif)

Video: [docs/images/demo.mp4](docs/images/demo.mp4) (with sound)

| The faces, rendered from the real drawing code | The 3D-printable body (work in progress) |
|---|---|
| ![faces](docs/images/faces.png) | ![body](docs/images/body-preview.png) |      

## Hardware

- **M5Stack StickS3** (SKU K150): ESP32-S3-PICO-1-N8R8 (8 MB flash, 8 MB PSRAM), 1.14" 135 x 240
  ST7789 screen, BMI270 accelerometer and gyro, built-in speaker, front button, M5PM1 power chip
  with a small battery, USB-C.
- A USB-C **data** cable (some cables only charge).
- Nothing else. Optional: a 3D-printed cat body, see [hardware/body/](hardware/body/).

## How it works

Every ~33 ms, `loop()` in `firmware/src/main.cpp`:

1. Reads the buttons and the accelerometer and updates the smoothed shake level.
2. Picks the mood: **Dizzy** (shaking), **Happy** (button pressed), or back to **Calm** when the
   time is up.
3. Decides what to say: a mood line, the hello, a queued line (like "phew" or a battery line, which
   waits until the current line ends), or an idle line. The battery is checked every 5 seconds.
4. Feeds the speaker, draws the face, feeds the speaker again, and waits for the next frame.

| Module | What it does |
|---|---|
| `firmware/src/main.cpp` | Setup and main loop: input, moods, when to talk. Tuning values are at the top. |
| `firmware/src/face.cpp` / `face.h` | Draws the face for each mood (eyes, mouth, cheeks). Only drawing, no input. |
| `firmware/src/voice.cpp` / `voice.h` | Plays `/voice/<id>.mp3` from the file area, picks random variants. |
| `firmware/lib/minimp3/` | MP3 decoder (single header, public domain), included so builds work offline. |
| `firmware/data/voice/` | The recorded lines that get uploaded to the stick's file area. |
| `firmware/partitions_cherry.csv` | Flash layout: 3 MB for the program, 4.9 MB for the voice files. |
| `firmware/sim/` | A desktop simulator that runs the same code in a window, with sound. |
| `tools/` | Scripts I used to make the voice files with ElevenLabs and make them louder. |
| `docs/` | The full script of lines, audio notes, games research. |

## Planned next (not built yet)

- **Simple games** (not built yet). First one planned: "Guess my feeling", where Cherry shows a
  face and you answer with the buttons. The lines for it are already recorded, but there is no game
  code yet. Ideas are in [docs/GAMES_RESEARCH.md](docs/GAMES_RESEARCH.md).
- **Conversation feature** (not built yet, later). An optional "ask me anything" mode over home
  Wi-Fi through a home server, with a safety check before and after every answer, a daily limit,
  and parent controls. The offline mode stays fully scripted.
- **Printed body** (in progress). A cat-shaped case, design files in [hardware/body/](hardware/body/).

## How I worked

I used [Claude Code](https://claude.ai/code) to write the code from my specs. I did the testing and
iteration on the device. [CLAUDE.md](CLAUDE.md) holds the project rules Claude worked from,
including the kid-safety rules.

## How to build and flash

You need [VS Code](https://code.visualstudio.com/) with the **PlatformIO IDE** extension (or
`pip install platformio`). PlatformIO downloads everything else the first time you build.

**Settings** (already in `firmware/platformio.ini`, nothing to change):

- Platform: [pioarduino](https://github.com/pioarduino/platform-espressif32) 55.03.313 (Arduino core 3.x)
- Board: `esp32-s3-devkitc-1` with 8 MB flash, octal PSRAM (`qio_opi`), USB CDC on boot
- Partitions: `partitions_cherry.csv`, file system: LittleFS
- Libraries: [M5Unified](https://github.com/m5stack/M5Unified) 0.3.0 and
  [M5GFX](https://github.com/m5stack/M5GFX) 0.3.0 (pinned), minimp3 (included)

**Steps:**

1. Clone or download this repository.
2. In VS Code: **File > Open Folder** and pick the `firmware` folder (the one with `platformio.ini`).
3. Plug in the StickS3. If the upload can't find it, put it in download mode: hold the side button
   while plugging in the USB-C cable.
4. Click **→ (Upload)** in the PlatformIO toolbar at the bottom, or run `pio run -t upload`.
5. Upload the voice files once: PlatformIO icon (ant head) > PROJECT TASKS > sticks3 > Platform >
   **Upload Filesystem Image**, or run `pio run -t uploadfs`.
6. Press the power button once to restart. The serial monitor (115200 baud) should show
   `Cherry ready. Board id=26, IMU=yes, voice=yes`.

More detail and a troubleshooting table: [firmware/README.md](firmware/README.md).

### Secrets

The firmware has no passwords or API keys today. For the planned Wi-Fi stage,
`firmware/include/config.example.h` is a template: copy it to `config.h` (which `.gitignore` keeps
out of git) and put real values there. The voice script `tools/make_voice.py` asks for the
ElevenLabs API key when it runs and never saves it.
