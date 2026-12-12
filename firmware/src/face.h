// face.h: draws Cherry's face. Knows nothing about buttons or sensors.
#pragma once

#include <M5Unified.h>

enum class Mood {
  Calm,   // normal face, blinks by itself
  Happy,  // squinty smiling eyes, big open smile, rosy cheeks
  Dizzy,  // spinning spiral eyes, wobbly mouth
};

// Draws one frame of the face for `mood` onto `canvas`.
//   eyeOpen: 1.0 = eyes fully open, 0.0 = closed (used for blinking)
//   t:       time in milliseconds, drives the small animations
//   talking: true while Cherry is speaking (the calm mouth opens and closes)
void drawFace(M5Canvas& canvas, Mood mood, float eyeOpen, uint32_t t, bool talking = false);
