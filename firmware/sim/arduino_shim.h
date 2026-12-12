// Desktop stand-ins for the few Arduino functions Cherry uses.
#pragma once
#include <M5Unified.h>
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <random>
inline uint32_t millis() { return m5gfx::millis(); }
inline void delay(uint32_t ms) { SDL_Delay(ms); }
inline uint32_t esp_random() { static std::random_device rd; return rd(); }
inline void randomSeed(uint32_t s) { srand(s); }
inline long random(long hi) { return hi > 0 ? rand() % hi : 0; }
inline long random(long lo, long hi) { return hi > lo ? lo + rand() % (hi - lo) : lo; }
struct SimSerial {
  void begin(unsigned long) {}
  template <class... A> void printf(const char* f, A... a) { std::printf(f, a...); std::fflush(stdout); }
};
inline SimSerial Serial;
