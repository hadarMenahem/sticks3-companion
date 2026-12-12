// Cherry: an animated face that talks (pre-recorded lines only).
//
//  - Says hello when switched on.
//  - Blinks by itself every few seconds.
//  - Press the front button (KEY1) -> happy face and a happy line.
//  - Shake the device              -> dizzy face and a dizzy line, then a "phew" line when it stops.
//  - Left alone for a while        -> now and then hums or says something small, then goes quiet.
//  - Battery                       -> says when it's low, when it's plugged in, and when it's full.
//
// Everything runs offline. Nothing here uses Wi-Fi, Bluetooth or the microphone.
// Cherry only plays the recorded lines in the file area (see SCRIPT.md); nothing is made up.

#include <M5Unified.h>
#include "face.h"
#include "voice.h"

#if !defined(M5UNIFIED_PC_BUILD)
// The MP3 decoder needs about 16 KB of working space on the stack; the default is 8 KB.
SET_LOOP_TASK_STACK_SIZE(32 * 1024);
#endif

// ---- Tuning knobs ----
static const uint32_t FRAME_MS        = 33;    // ~30 frames per second
static const uint32_t BLINK_MS        = 160;   // how long one blink takes (close + open)
static const uint32_t BLINK_GAP_MIN   = 2000;  // shortest wait between blinks
static const uint32_t BLINK_GAP_MAX   = 5000;  // longest wait between blinks
static const uint32_t HAPPY_MS        = 2000;  // how long the happy face stays
static const uint32_t DIZZY_MIN_MS    = 2500;  // dizzy face stays at least this long
static const float    SHAKE_START     = 0.60f; // shake level (in g) that makes Cherry dizzy
static const uint8_t  BRIGHTNESS      = 120;   // 0..255, kept moderate for a child's eyes

static const uint32_t GREET_DELAY_MS  = 700;     // say hello this long after switching on
static const uint32_t IDLE_GAP_MIN    = 60000;   // shortest quiet time before an idle line (1 min)
static const uint32_t IDLE_GAP_MAX    = 120000;  // longest quiet time before an idle line (2 min)
static const int      IDLE_MAX_LINES  = 3;       // then stay quiet until she plays again (no nagging)
static const uint32_t BATTERY_CHECK_MS = 5000;   // how often to look at the battery
static const int      BATTERY_LOW_PCT = 15;      // "I need charging" at or below this
static const uint32_t BATTERY_LOW_REPEAT_MS = 10UL * 60 * 1000;  // say it again at most every 10 min

// Lines Cherry may say when left alone (ids from SCRIPT.md).
static const char* const IDLE_LINES[] = {
  "idle_01", "idle_02", "idle_03", "idle_04",
  "dog_01", "dog_02", "dog_03",
  "snd_giggle", "snd_yawn", "snd_sneeze", "snd_boing",
};
static const int IDLE_LINE_COUNT = sizeof(IDLE_LINES) / sizeof(IDLE_LINES[0]);

static M5Canvas canvas(&M5.Display);  // draw off-screen, then push: no flicker

static Mood     mood       = Mood::Calm;
static uint32_t moodUntil  = 0;   // when the current Happy/Dizzy mood ends
static uint32_t nextBlink  = 0;   // when the next blink starts
static float    shakeLevel = 0;   // smoothed "how much is it being shaken", in g

static uint32_t greetAt    = 0;   // when to say hello (0 = done)
static uint32_t nextIdle   = 0;   // when the next idle line may come
static int      idleLines  = 0;   // idle lines said since she last played
static const char* waiting = nullptr;  // a line to say as soon as the current one ends
static int      waitingCount = 0;      // how many variants that line has

// How open the eyes are right now (1 = open, 0 = closed), based on the blink timer.
static float eyeOpenness(uint32_t now) {
  if (now < nextBlink) return 1.0f;
  uint32_t into = now - nextBlink;
  if (into >= BLINK_MS) {
    // Blink finished: schedule the next one. Sometimes do a quick double blink.
    nextBlink = now + (random(4) == 0 ? 250 : random(BLINK_GAP_MIN, BLINK_GAP_MAX));
    return 1.0f;
  }
  // Close during the first half, open during the second half.
  float half = BLINK_MS / 2.0f;
  return into < half ? 1.0f - into / half : (into - half) / half;
}

// Reads the IMU and updates shakeLevel.
// When the device is still, the accelerometer reads about 1 g (gravity), whatever way up it is.
// Shaking makes the reading jump far away from 1 g, so we average how far it is from 1 g.
static void updateShake() {
  float ax, ay, az;
#if defined(M5UNIFIED_PC_BUILD)
  // Desktop simulator only: there is no motion sensor, so holding the S key counts as shaking.
  ax = 0; ay = 0; az = m5gfx::gpio_in(20) ? 1.0f : 2.5f;
#else
  if (!M5.Imu.getAccel(&ax, &ay, &az)) return;
#endif
  float g = sqrtf(ax * ax + ay * ay + az * az);
  float jolt = fabsf(g - 1.0f);
  shakeLevel = shakeLevel * 0.85f + jolt * 0.15f;  // smooth out single bumps
}

// She did something: reset the idle timer.
static void played(uint32_t now) {
  idleLines = 0;
  nextIdle = now + random(IDLE_GAP_MIN, IDLE_GAP_MAX);
}

// Say a line (random variant) after the current one ends, instead of cutting it off.
static void sayNext(const char* prefix, int count) {
  waiting = prefix;
  waitingCount = count;
}

// Battery lines: low, plugged in, full. Each is said once per change, not over and over.
static void checkBattery(uint32_t now) {
  static uint32_t nextCheck = 0;
  static bool     first = true;
  static bool     wasCharging = false;
  static bool     saidFull = false;
  static uint32_t lowSaidAt = 0;
  static bool     lowSaid = false;
  if (now < nextCheck) return;
  nextCheck = now + BATTERY_CHECK_MS;

  int  level    = M5.Power.getBatteryLevel();  // 0..100, or -1 if it can't be read
  auto state    = M5.Power.getChargeState();
  bool charging = (state == m5::charge_state_t::charging);
  bool full     = (state == m5::charge_state_t::full) || (charging && level >= 100);

  if (first) {  // just switched on: only remember how things are, the greeting comes first
    first = false;
    wasCharging = charging;
    saidFull = full;
    return;
  }
  if (charging && !wasCharging) {
    sayNext("batt_charge", 1);
    lowSaid = false;
    saidFull = false;
  } else if (full && !saidFull) {
    sayNext("batt_full", 1);
    saidFull = true;
  } else if (!charging && !full && level >= 0 && level <= BATTERY_LOW_PCT &&
             (!lowSaid || now - lowSaidAt > BATTERY_LOW_REPEAT_MS)) {
    sayNext("batt_low", 2);
    lowSaid = true;
    lowSaidAt = now;
  }
  wasCharging = charging;
}

void setup() {
  auto cfg = M5.config();
  M5.begin(cfg);
  Serial.begin(115200);

  M5.Display.setRotation(1);  // landscape, 240 x 135
  M5.Display.setBrightness(BRIGHTNESS);

  canvas.setColorDepth(16);
  canvas.createSprite(M5.Display.width(), M5.Display.height());

  randomSeed(esp_random());
  nextBlink = millis() + 1500;

  bool voiceOk = voiceBegin();
  greetAt = millis() + GREET_DELAY_MS;
  played(millis());

  Serial.printf("Cherry ready. Board id=%d, IMU=%s, voice=%s\n",
                (int)M5.getBoard(), M5.Imu.isEnabled() ? "yes" : "no", voiceOk ? "yes" : "no");
}

void loop() {
  uint32_t frameStart = millis();
  M5.update();  // reads buttons (and the IMU)

  uint32_t now = millis();
  updateShake();

  // ---- Decide the mood (and what to say) ----
  if (shakeLevel > SHAKE_START) {
    if (mood != Mood::Dizzy) {
      voicePlayRandom("dizzy", 4);  // starting to spin: this one may cut off another line
      waiting = nullptr;
    }
    mood = Mood::Dizzy;
    moodUntil = now + DIZZY_MIN_MS;  // keeps extending while shaking continues
    played(now);
  } else if (M5.BtnA.wasPressed() && mood != Mood::Dizzy) {
    mood = Mood::Happy;
    moodUntil = now + HAPPY_MS;
    if (!voiceBusy()) voicePlayRandom("happy", 5);  // pressing fast doesn't stack up lines
    played(now);
  } else if (mood != Mood::Calm && now > moodUntil) {
    if (mood == Mood::Dizzy) sayNext("dizzy_stop", 3);
    mood = Mood::Calm;
    nextBlink = now + 800;  // blink soon after calming down, looks natural
  }

  // ---- Other things to say ----
  if (greetAt && now >= greetAt) {
    greetAt = 0;
    if (!voiceBusy()) voicePlayRandom("greet", 7);
  }
  checkBattery(now);
  if (waiting && !voiceBusy()) {
    voicePlayRandom(waiting, waitingCount);
    waiting = nullptr;
  }
  if (mood == Mood::Calm && idleLines < IDLE_MAX_LINES && now >= nextIdle && !voiceBusy()) {
    voicePlayOneOf(IDLE_LINES, IDLE_LINE_COUNT);
    idleLines++;
    nextIdle = now + random(IDLE_GAP_MIN, IDLE_GAP_MAX);
  }
  voiceUpdate();

  // ---- Draw ----
  bool talking = voiceBusy();
  float eyeOpen = (mood == Mood::Calm) ? eyeOpenness(now) : 1.0f;
  drawFace(canvas, mood, eyeOpen, now, talking);
  canvas.pushSprite(0, 0);
  voiceUpdate();  // top up again after drawing, so the sound never runs dry

  // ---- Wait for the next frame ----
  uint32_t spent = millis() - frameStart;
  if (spent < FRAME_MS) delay(FRAME_MS - spent);
}
