# Cherry's audio: format and storage plan

Written 2026-11-25.

## What we have

| Folder | What | Size |
|---|---|---|
| `audio_master/` | The 95 files exactly as ElevenLabs made them (MP3, 44.1 kHz, 128 kbps, mono). Kept as a backup outside this repo (not committed). | 3.6 MB |
| `firmware/data/voice/` | The same 95 lines converted for the stick. This is what goes on the device. | 0.87 MB |

All 95 offline lines from [SCRIPT.md](SCRIPT.md) are there. Checked 2026-11-25: no file missing,
none broken, no clipping. Total speech: about 3 min 40 s.

Not recorded yet (on purpose): the 2 lines that say "צ'רי" (`intro_01`, `menu_g1`) and the
21 chat-mode `fb_` lines.

## The format on the stick

**MP3, mono, 22.05 kHz, 32 kbps** (about 4 KB per second).

- The 1 W speaker can't play the high notes a 44.1 kHz file has, so 22.05 kHz loses nothing
  you can hear on it **[opinion]**.
- Plain WAV would be 8x bigger: this set would be about 7 MB, too much **[arithmetic]**.
- Playing MP3 needs a decoder in the firmware. M5Unified has an example that plays MP3 with
  the ESP8266Audio library; we start from that in the "sounds and voice" milestone **[to check
  when we build it]**.

The conversion also:
- **trims silence** at the start and end, so Cherry answers right away;
- **evens out loudness**, so no line is much louder than another. Lines tagged `[whispers]`
  or `[softly]` stay a bit quieter on purpose (target -20 LUFS, the rest -16 LUFS).

### Louder version (2026-12-12, this is what's on the stick now)

The first version was too quiet on the real speaker. The files were made again from
`audio_master/`, louder: low bass cut (below 200 Hz, the tiny speaker can't play it anyway and
it wastes power), gentle compression, then raised to -11 LUFS (soft/whispered lines -15) with a
limiter so nothing clips. About 4 to 5 dB louder than before. Script: `tools/make_loud.sh`:

```sh
bash tools/make_loud.sh audio_master/<id>.mp3 data/voice/<id>.mp3 -11   # -15 for [whispers]/[softly]
```

### First version (2026-11-25, replaced)

Put the new ElevenLabs files in `audio_master/`, then for each file (Claude can run this):

```sh
ffmpeg -i audio_master/<id>.mp3 \
  -af "silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.05,areverse,silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.15,areverse,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=22050" \
  -ac 1 -c:a libmp3lame -b:a 32k data/voice/<id>.mp3
```

(use `I=-20` for whispered or soft lines)

## Flash layout

The StickS3 has 8 MB of flash. The current layout (`default_8MB.csv`) keeps two app slots for
over-the-air updates and leaves only ~1.5 MB for files. Cherry never updates over the air (that
would need Wi-Fi), so we can use one app slot and a much bigger file area.

New layout: [`partitions_cherry.csv`](partitions_cherry.csv)

| Part | Size | For |
|---|---|---|
| App (firmware) | 3 MB | Today's firmware is ~0.6 MB, so lots of room for games |
| Files | **4.9 MB** | Voice lines, music, sounds |
| Settings + crash log | small | |

What fits in 4.9 MB **[arithmetic]**:
- Today's voice set: 0.87 MB (18% of the space).
- At 4 KB/s, the whole area holds about **20 minutes** of speech. So the personal batch for
  her, games 2 and 3, and some short music loops all fit.

## Sounds and voice milestone (2026-12-12)

Done in the firmware: points 1 to 3 below. MP3 decoding uses minimp3 (a single public-domain
header in `lib/minimp3`) instead of ESP8266Audio: it is small, has no extra dependencies and
also runs in the desktop simulator, so the simulator talks too. Volume is `VOICE_VOLUME` = 150
of 255 (59%) in `src/voice.h`, with a compile-time check that it stays at or under 191 (75%).
2026-12-12 after the first test on the stick: volume raised to 191 (the most allowed), files made
louder (above), and the amplifier is now switched off after 1 s of quiet, because it hummed
while the USB cable was plugged in.
Still to do on the device: point 4 (listen on the real speaker).

## Original to-do list

1. Switch `platformio.ini` to `board_build.partitions = partitions_cherry.csv` and
   `board_build.filesystem = littlefs`. Not switched now, so the first test build still
   uses the known-good settings.
2. Upload the files: `pio run -t uploadfs` copies `data/` to the stick.
3. Write the player: play `/voice/<id>.mp3`, pick a random variant (`greet_01`, `greet_02`...),
   keep volume under 75% on battery (M5Stack's warning).
4. Listen on the real speaker. If something sounds thin, go up to 48 kbps (still fits easily).
