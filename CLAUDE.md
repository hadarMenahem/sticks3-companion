# Cherry: a kid-safe talking friend

Cherry is a pocket-sized talking companion toy for a 7-year-old girl. It runs on an
M5Stack StickS3. It shows a friendly animated face, reacts to touch and movement, and will
later talk and listen in **Hebrew**. It works **offline first**.

## Status

- Milestone 1 (done, tested on the real StickS3 2026-12-12): an animated face. Blinks by itself,
  looks happy when KEY1 is pressed, looks dizzy when shaken.
- Sounds and voice (built 2026-12-12): plays the recorded MP3 lines from `data/voice/` (LittleFS,
  `partitions_cherry.csv`) on face events, battery changes and now and then when idle.
- Next ideas: more faces, simple games, battery face, sleep mode.
- Ideas for later are kept outside this repo. Do not build anything new unless the owner asks.

## Hardware: M5Stack StickS3 (SKU K150)

| Part      | Details                                                                  |
|-----------|--------------------------------------------------------------------------|
| SoC       | ESP32-S3-PICO-1-N8R8: dual-core 240 MHz, 8 MB flash, 8 MB octal PSRAM    |
| Screen    | 1.14" ST7789 IPS, 135x240. We use it landscape (`setRotation(1)`): 240x135 |
| IMU       | BMI270 accelerometer + gyro, I2C                                          |
| Buttons   | KEY1 (G11) = `M5.BtnA`, KEY2 (G12) = `M5.BtnB`, plus a power button      |
| Power     | M5PM1 power chip. Power button: 1 click on/reset, 2 clicks off           |
| Audio     | Built-in mic and speaker (via M5Unified `M5.Mic` / `M5.Speaker`)          |
| USB       | USB-C, native ESP32-S3 USB (CDC serial). No separate USB-serial chip     |

M5Unified detects the board at runtime; do not hard-code pins unless M5Unified lacks something.
Product docs: https://docs.m5stack.com/en/core/StickS3

## Kid-safety principles (these override everything else)

1. **No open internet by default.** No Wi-Fi or Bluetooth in the firmware unless a feature
   truly needs it and the parent agrees. Never connect to arbitrary servers.
2. **No collecting data.** Do not record, store or send the child's voice, name, photos or
   any personal information. If the microphone is used, process audio on the device and
   throw it away right away.
3. **Everything Cherry says is written in advance** (or comes from a parent-approved,
   filtered source). No unfiltered generated speech, no links, no ads, no purchases.
4. **Gentle on the senses.** Moderate screen brightness (default 120/255), soft colours,
   no fast flashing or strobing, quiet default volume.
5. **Kind and age-appropriate.** Cherry is warm, encouraging and never scary, rude or
   guilt-tripping. It does not pressure the child to keep playing.
6. **Physically safe.** Keep the device in its case; never suggest opening it or using
   another charger. Watch for heat while charging.
7. **Parent in control.** Any future settings (volume, time limits, network) are set by
   the parent, not changeable by accident.

## Hebrew and offline-first

- All features must work with no network. Network features, if ever added, are optional extras.
- Hebrew is right-to-left. When we show Hebrew text, use a font that has Hebrew glyphs and
  draw the string reversed (or with proper RTL handling); M5GFX does not do bidi on its own.
  Prefer pictures and voice over text: the child is still learning to read.
- Hebrew speech will come from pre-recorded clips (WAV/MP3 in flash or LittleFS), played with
  `M5.Speaker`. Any on-device speech recognition must also run offline (e.g. a small keyword
  model), not cloud speech services.
- Keep source code and comments in English; user-facing strings in Hebrew.

## Code layout

```
firmware/platformio.ini      build settings (board, flash/PSRAM, pinned library versions)
firmware/src/main.cpp        setup/loop: reads buttons and IMU, picks the mood, timing knobs at the top
firmware/src/face.h/.cpp     drawFace(): draws one frame for a Mood; only drawing, no input logic
firmware/src/voice.h/.cpp    voicePlay("greet_03") etc.: plays /voice/<id>.mp3, call voiceUpdate() every frame
firmware/lib/minimp3/        MP3 decoder (single header, CC0), vendored so builds work offline
firmware/data/voice/         the recorded lines (ids = docs/SCRIPT.md), uploaded with "Upload Filesystem Image"
firmware/partitions_cherry.csv  flash layout: 3 MB app + 4.9 MB file area
firmware/include/config.example.h  template for future secrets (copy to config.h, which git ignores)
firmware/sim/                desktop simulator (runs the real src/ in an SDL2 window)
tools/                       scripts that made the voice files (ElevenLabs) and made them louder
docs/                        script of every line, audio notes, games research
hardware/body/               3D-printable body (Python source + STLs)
```

Conventions:
- Keep it simple and readable; a curious adult should be able to follow it.
- Draw each frame into the off-screen `M5Canvas` then `pushSprite`, to avoid flicker.
- Tuning values live as named constants at the top of the file.
- New moods: add to `enum class Mood`, a draw case in `drawFace`, a trigger in `loop()`.

## Build and flash

Requires PlatformIO (VS Code extension or `pip install platformio`). Run these inside `firmware/`.

```sh
pio run                      # build
pio run -t upload            # build and flash over USB-C
pio device monitor           # serial monitor, 115200 baud (Ctrl+C to quit)
pio run -t upload -t monitor # flash, then watch the serial output
pio run -t uploadfs          # copy data/ (the voice files) to the file area
```

Platform is pioarduino (Arduino core 3.x) pinned to an exact release in `platformio.ini`.
Libraries M5Unified and M5GFX are pinned to 0.3.0 (these releases support the StickS3).
See firmware/README.md for download mode and troubleshooting.

## Not yet verified on real hardware

- Shake threshold (`SHAKE_START`) and blink timing feel right on the device.
- Face layout and colours on the real 1.14" panel.
- That KEY1 is the button the child naturally presses (if not, swap to `M5.BtnB`).
- Upload speed 1500000 works on all hosts (lower it if uploads fail).
- Voice: loudness of VOICE_VOLUME (150/255) on the real speaker, no crackle, battery level and
  charge state reading on the M5PM1 (low / charging / full lines).
