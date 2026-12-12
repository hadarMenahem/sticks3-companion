// face.cpp: all the drawing for Cherry's face.
//
// The screen is used sideways (landscape), 240 wide x 135 tall.
// Coordinates: (0,0) is the top-left corner, y grows downwards.
// M5GFX arcs use degrees, 0 = pointing right, growing clockwise (90 = down).

#include "face.h"
#include <math.h>

// ---- Colours (RGB565, built with color565(r, g, b)) ----
static const uint16_t BG     = lgfx::color565(255, 214, 224);  // soft pink background
static const uint16_t INK    = lgfx::color565( 60,  40,  70);  // dark plum for eyes and mouth
static const uint16_t SHINE  = lgfx::color565(255, 255, 255);  // little white sparkle in the eyes
static const uint16_t CHEEK  = lgfx::color565(255, 150, 170);  // rosy cheeks
static const uint16_t TONGUE = lgfx::color565(240, 100, 120);

// ---- Layout ----
static const int EYE_Y     = 52;   // centre line of the eyes
static const int EYE_LX    = 72;   // left eye centre x
static const int EYE_RX    = 168;  // right eye centre x
static const int EYE_W     = 34;   // eye width
static const int EYE_H     = 46;   // eye height when fully open
static const int MOUTH_X   = 120;
static const int MOUTH_Y   = 98;

// One calm eye: a rounded rectangle that gets shorter as the eye closes.
static void drawCalmEye(M5Canvas& c, int cx, float eyeOpen) {
  int h = (int)(EYE_H * eyeOpen);
  if (h < 4) {
    // Closed: a thick line.
    c.fillRoundRect(cx - EYE_W / 2, EYE_Y - 2, EYE_W, 5, 2, INK);
    return;
  }
  c.fillRoundRect(cx - EYE_W / 2, EYE_Y - h / 2, EYE_W, h, EYE_W / 2 > h / 2 ? h / 2 : EYE_W / 2, INK);
  // Sparkle, only when the eye is open enough to fit it.
  if (h > 20) {
    c.fillCircle(cx + 6, EYE_Y - h / 2 + 11, 5, SHINE);
  }
}

// One happy eye: an upside-down "U", like ^ when smiling with your eyes.
static void drawHappyEye(M5Canvas& c, int cx) {
  // Thick arc across the top half of a circle (180..360 degrees).
  c.fillArc(cx, EYE_Y + 8, 20, 13, 180, 360, INK);
}

// One dizzy eye: a spiral that turns over time.
static void drawDizzyEye(M5Canvas& c, int cx, uint32_t t) {
  float spin = t * 0.008f;  // radians; bigger number = faster spin
  float prevX = cx, prevY = EYE_Y;
  for (float a = 0; a < 3.0f * 2 * M_PI; a += 0.25f) {
    float r = a * 1.05f;  // radius grows as we go round
    float x = cx + r * cosf(a + spin);
    float y = EYE_Y + r * sinf(a + spin);
    c.drawWideLine(prevX, prevY, x, y, 2.0f, INK);
    prevX = x;
    prevY = y;
  }
}

static void drawCheeks(M5Canvas& c) {
  c.fillEllipse(EYE_LX - 22, 88, 14, 8, CHEEK);
  c.fillEllipse(EYE_RX + 22, 88, 14, 8, CHEEK);
}

static void drawCalmMouth(M5Canvas& c) {
  // Small gentle smile: the bottom part of a ring (20..160 degrees).
  c.fillArc(MOUTH_X, MOUTH_Y - 14, 18, 14, 20, 160, INK);
}

static void drawTalkingMouth(M5Canvas& c, uint32_t t) {
  // A small oval that opens and closes, a bit unevenly so it looks like speech.
  float open = 0.5f + 0.5f * sinf(t * 0.025f) * sinf(t * 0.011f + 1.0f);
  int h = 3 + (int)(11 * fabsf(open));
  c.fillEllipse(MOUTH_X, MOUTH_Y - 4, 13, h, INK);
  if (h > 8) c.fillEllipse(MOUTH_X, MOUTH_Y - 4 + h / 2, 7, h / 3, TONGUE);
}

static void drawHappyMouth(M5Canvas& c) {
  // Big open smile: a filled half circle with a tongue.
  c.fillArc(MOUTH_X, MOUTH_Y - 8, 24, 0, 0, 180, INK);
  c.fillArc(MOUTH_X, MOUTH_Y - 8, 12, 0, 30, 150, TONGUE);
}

static void drawDizzyMouth(M5Canvas& c, uint32_t t) {
  // Wavy line that wobbles.
  float phase = t * 0.012f;
  float prevX = MOUTH_X - 26;
  float prevY = MOUTH_Y + 4 * sinf(phase);
  for (int x = -26; x <= 26; x += 2) {
    float px = MOUTH_X + x;
    float py = MOUTH_Y + 4 * sinf(x * 0.25f + phase);
    c.drawWideLine(prevX, prevY, px, py, 2.5f, INK);
    prevX = px;
    prevY = py;
  }
}

void drawFace(M5Canvas& c, Mood mood, float eyeOpen, uint32_t t, bool talking) {
  c.fillScreen(BG);

  switch (mood) {
    case Mood::Calm:
      drawCalmEye(c, EYE_LX, eyeOpen);
      drawCalmEye(c, EYE_RX, eyeOpen);
      if (talking) drawTalkingMouth(c, t);
      else drawCalmMouth(c);
      break;

    case Mood::Happy:
      drawCheeks(c);
      drawHappyEye(c, EYE_LX);
      drawHappyEye(c, EYE_RX);
      drawHappyMouth(c);
      break;

    case Mood::Dizzy:
      drawDizzyEye(c, EYE_LX, t);
      drawDizzyEye(c, EYE_RX, t + 400);  // a bit out of step, looks sillier
      drawDizzyMouth(c, t);
      break;
  }
}
