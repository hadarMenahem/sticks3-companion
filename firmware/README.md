# Cherry firmware (M5Stack StickS3): build, flash and troubleshoot

An animated face that blinks, smiles when you press the front button, and gets dizzy when you
shake it. Since the "sounds and voice" milestone Cherry also talks: she plays the recorded Hebrew
lines in `data/voice/` (hello on start, happy and dizzy lines, small idle lines, battery lines). See `../CLAUDE.md` for the project goals and safety rules.

## 1. Install the tools (one time)

1. Install [VS Code](https://code.visualstudio.com/) and the **PlatformIO IDE** extension.
   (Or, on the command line: `pip install platformio`.)
2. Open this `firmware` folder (the one with `platformio.ini` in it) in VS Code. PlatformIO will download the ESP32
   toolchain and libraries the first time you build. That takes a few minutes.
3. Use a **USB-C data cable**. Some cables only charge and will not work.

On Linux you may also need the PlatformIO udev rules:
https://docs.platformio.org/en/latest/core/installation/udev-rules.html

## 2. Build and flash

Plug the StickS3 into the computer, then:

```sh
pio run -t upload            # build and upload
pio device monitor           # watch messages (115200 baud), Ctrl+C to quit
```

In VS Code use the PlatformIO toolbar at the bottom: the ✓ (Build), → (Upload) and
plug icon (Serial Monitor).

After upload the device restarts and the face appears. In the serial monitor you should see
`Cherry ready. Board id=26, IMU=yes, voice=yes` (26 is M5Unified's id for the StickS3).

### The voice files (filesystem image)

The firmware and the voice files are uploaded separately. The voice files live in `data/voice/`
and go to the stick's file area with **Upload Filesystem Image**:

- VS Code: PlatformIO icon (ant head) on the left > PROJECT TASKS > sticks3 > Platform >
  **Upload Filesystem Image**.
- Command line: `pio run -t uploadfs`

Do it once after the first upload with the new flash layout, and again only when files in
`data/` change. Uploading the firmware does not erase the voice files. If the serial monitor
says `voice=no` or `No file area found`, the filesystem image is missing: upload it.

## 3. Download mode (if upload cannot find the device)

The StickS3 normally accepts uploads directly. If it doesn't (for example after a crash,
or the very first time), put it into download mode:

1. **Hold the side button and plug in the USB-C cable**, then let go. (This is what worked on
   my stick. M5Stack's docs also say: press and hold the power button until the green LED
   blinks.) The screen stays dark in download mode, that's normal.
2. Run the upload again (firmware or filesystem image).
3. After uploading, press the power button once to reset into the new firmware.

(Procedure from M5Stack's StickS3 docs: https://docs.m5stack.com/en/core/StickS3)

## 4. Troubleshooting

| Problem | Try this |
|---|---|
| No serial port shows up | Different cable (data, not charge-only), different USB port, enter download mode. On Windows, check Device Manager for a "USB JTAG/serial debug unit". |
| `Failed to connect to ESP32-S3` / timeouts | Enter download mode (section 3). Close any open serial monitor first, it holds the port. |
| Upload stops partway | Lower `upload_speed` in `platformio.ini` to `921600` or `460800`. |
| Linux: `Permission denied` on `/dev/ttyACM0` | Install the udev rules above, or add yourself to the `dialout` group and log in again. |
| Uploaded, but screen stays black | Press the power button once to reset. Check the serial monitor for errors. |
| Port changes after reset | Normal with native USB; PlatformIO usually finds it. Otherwise set `upload_port` / `monitor_port` in `platformio.ini`. |
| Nothing printed in the serial monitor | Open the monitor, then press the power button once to restart so you see the boot messages. |
| No sound | Serial monitor says `voice=no`: do Upload Filesystem Image. Still quiet: the volume is `VOICE_VOLUME` in `src/voice.h` (keep it at 191 or below on battery). |
| Shaking doesn't trigger dizzy (or it triggers too easily) | Change `SHAKE_START` in `src/main.cpp` (lower = easier). |

## How it works

- `src/main.cpp`: every ~33 ms reads the buttons and accelerometer, decides the mood
  (Calm, Happy, Dizzy), and draws a frame. Tuning numbers are at the top.
- `src/voice.cpp`: reads `/voice/<id>.mp3` from the file area, decodes it a bit at a time
  (minimp3, in `lib/minimp3`) and feeds the speaker. Only recorded files can be played.
- `src/face.cpp`: draws the eyes, mouth and cheeks for each mood onto an off-screen
  canvas, which is then copied to the screen in one go so it doesn't flicker.
