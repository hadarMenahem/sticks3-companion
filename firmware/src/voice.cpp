// voice.cpp: reads an MP3 line from the file area, decodes it a few frames at a time, and hands
// the sound to M5.Speaker. Decoder: minimp3 (lib/minimp3, public domain, a single header).

#include "voice.h"
#include <string.h>
#include <stdio.h>
#include <stdlib.h>

#define MINIMP3_ONLY_MP3
#define MINIMP3_IMPLEMENTATION
#include <minimp3.h>

#if defined(M5UNIFIED_PC_BUILD)
  // Desktop simulator: the lines are read from a "voice" folder next to the program,
  // or from the firmware's data/voice folder when run from sim/.
#else
  #include <LittleFS.h>
#endif

// ---- Settings ----
static const uint8_t  VOICE_CHANNEL = 0;     // speaker channel used for speech
static const size_t   BUF_SAMPLES   = 4608;  // one chunk of sound (about 0.2 s at 22.05 kHz)
static const int      BUF_COUNT     = 4;     // chunks used in turn (the speaker queues up to 2)
static const uint32_t AMP_OFF_MS    = 1000;  // switch the speaker amplifier off after this much quiet

static bool     ready = false;
static uint8_t* mp3 = nullptr;     // the whole MP3 file of the current line (files are < 40 KB)
static size_t   mp3Len = 0;
static size_t   mp3Pos = 0;
static mp3dec_t decoder;
static int16_t  pcm[BUF_COUNT][BUF_SAMPLES];
static int      nextBuf = 0;
static char     lastId[24] = "";
static uint32_t quietSince = 0;    // when the speaker last went quiet (0 = not quiet)

// The amplifier is only switched on while Cherry talks. Left on, it plays a soft hum
// (noise from USB power), and it uses battery for nothing.
static void speakerOn() {
  if (!M5.Speaker.isRunning()) {
    M5.Speaker.begin();
    M5.Speaker.setVolume(VOICE_VOLUME);
  }
  quietSince = 0;
}

// Reads /voice/<id>.mp3 into memory. Returns nullptr if it isn't there.
static uint8_t* loadFile(const char* id, size_t* len) {
#if defined(M5UNIFIED_PC_BUILD)
  const char* folders[] = {"voice", "../data/voice", "data/voice"};
  for (const char* folder : folders) {
    char path[96];
    snprintf(path, sizeof(path), "%s/%s.mp3", folder, id);
    FILE* f = fopen(path, "rb");
    if (!f) continue;
    fseek(f, 0, SEEK_END);
    long size = ftell(f);
    fseek(f, 0, SEEK_SET);
    uint8_t* data = size > 0 ? (uint8_t*)malloc(size) : nullptr;
    if (data && fread(data, 1, size, f) == (size_t)size) {
      fclose(f);
      *len = size;
      return data;
    }
    free(data);
    fclose(f);
  }
  return nullptr;
#else
  char path[48];
  snprintf(path, sizeof(path), "/voice/%s.mp3", id);
  File f = LittleFS.open(path, "r");
  if (!f) return nullptr;
  size_t size = f.size();
  uint8_t* data = size > 0 ? (uint8_t*)malloc(size) : nullptr;
  if (data && f.read(data, size) == size) {
    f.close();
    *len = size;
    return data;
  }
  free(data);
  f.close();
  return nullptr;
#endif
}

static void freeLine() {
  free(mp3);
  mp3 = nullptr;
  mp3Len = mp3Pos = 0;
}

bool voiceBegin() {
#if defined(M5UNIFIED_PC_BUILD)
  ready = true;
  // The PC's sound output has much more gain than the stick's speaker; turn it down so the
  // simulator doesn't distort. (The stick itself is not affected.)
  auto spk = M5.Speaker.config();
  spk.magnification = 8;
  M5.Speaker.config(spk);
#else
  // false = never format: if the file area is empty or broken, stay silent instead of wiping it.
  ready = LittleFS.begin(false);
  if (!ready) {
    Serial.printf("[voice] No file area found. Did you run 'Upload Filesystem Image'?\n");
  } else if (!LittleFS.exists("/voice")) {
    Serial.printf("[voice] File area is there, but /voice is missing. Upload the filesystem image.\n");
  }
#endif
  if (!M5.Speaker.isEnabled()) {
    Serial.printf("[voice] This board has no speaker.\n");
    ready = false;
  }
  M5.Speaker.setVolume(VOICE_VOLUME);
  if (M5.Speaker.isRunning()) M5.Speaker.end();  // amplifier off until the first line
  return ready;
}

void voiceStop() {
  M5.Speaker.stop(VOICE_CHANNEL);
  freeLine();
}

bool voicePlay(const char* id) {
  if (!ready) return false;
  voiceStop();
  mp3 = loadFile(id, &mp3Len);
  if (!mp3) {
    Serial.printf("[voice] Missing file: /voice/%s.mp3\n", id);
    return false;
  }
  mp3dec_init(&decoder);
  speakerOn();
  strncpy(lastId, id, sizeof(lastId) - 1);
  Serial.printf("[voice] %s\n", id);
  voiceUpdate();  // start right away
  return true;
}

bool voicePlayRandom(const char* prefix, int count) {
  char id[24];
  for (int tries = 0; tries < 4; tries++) {
    snprintf(id, sizeof(id), "%s_%02d", prefix, (int)random(1, count + 1));
    if (count == 1 || strcmp(id, lastId) != 0) break;
  }
  return voicePlay(id);
}

bool voicePlayOneOf(const char* const ids[], int count) {
  const char* id = ids[0];
  for (int tries = 0; tries < 4; tries++) {
    id = ids[random(count)];
    if (count == 1 || strcmp(id, lastId) != 0) break;
  }
  return voicePlay(id);
}

// Switches the amplifier off once nothing has played for AMP_OFF_MS.
static void ampOffWhenQuiet() {
  if (mp3 || !M5.Speaker.isRunning() || M5.Speaker.isPlaying(VOICE_CHANNEL) > 0) {
    quietSince = 0;
    return;
  }
  uint32_t now = millis();
  if (quietSince == 0) quietSince = now;
  else if (now - quietSince > AMP_OFF_MS) M5.Speaker.end();
}

void voiceUpdate() {
  ampOffWhenQuiet();
  // The speaker holds up to 2 chunks. Whenever there is room, decode the next chunk.
  while (mp3 && M5.Speaker.isPlaying(VOICE_CHANNEL) < 2) {
    int16_t* out = pcm[nextBuf];
    size_t n = 0;
    int rate = 22050;
    bool stereo = false;
    while (n + MINIMP3_MAX_SAMPLES_PER_FRAME <= BUF_SAMPLES && mp3Pos < mp3Len) {
      mp3dec_frame_info_t info;
      int samples = mp3dec_decode_frame(&decoder, mp3 + mp3Pos, (int)(mp3Len - mp3Pos), out + n, &info);
      if (info.frame_bytes == 0) {  // nothing more that looks like MP3
        mp3Pos = mp3Len;
        break;
      }
      mp3Pos += info.frame_bytes;
      if (samples > 0) {
        n += (size_t)samples * info.channels;
        rate = info.hz;
        stereo = (info.channels == 2);
      }
    }
    if (n == 0) {  // the whole line has been handed to the speaker
      freeLine();
      return;
    }
    M5.Speaker.playRaw(out, n, rate, stereo, 1, VOICE_CHANNEL, false);
    nextBuf = (nextBuf + 1) % BUF_COUNT;
  }
}

bool voiceBusy() {
  return mp3 != nullptr || M5.Speaker.isPlaying(VOICE_CHANNEL) > 0;
}
