// Native preview: renders the real face.cpp frames to raw RGB files.
#include <M5Unified.h>
#include "face.h"
#include <cstdio>
int main(int argc, char** argv) {
  const int W = 240, H = 135;
  M5Canvas c;
  c.setColorDepth(16);
  c.createSprite(W, H);
  struct Shot { const char* name; Mood m; float eye; uint32_t t; };
  Shot shots[] = {
    {"calm", Mood::Calm, 1.0f, 0}, {"blink", Mood::Calm, 0.0f, 0},
    {"happy", Mood::Happy, 1.0f, 0},
    {"dizzy0", Mood::Dizzy, 1.0f, 0}, {"dizzy1", Mood::Dizzy, 1.0f, 150},
  };
  for (auto& s : shots) {
    drawFace(c, s.m, s.eye, s.t);
    char fn[64]; snprintf(fn, sizeof fn, "%s.rgb", s.name);
    FILE* f = fopen(fn, "wb");
    for (int y = 0; y < H; y++) for (int x = 0; x < W; x++) {
      
      auto p = c.readPixelRGB(x, y);
      fputc(p.R8(), f); fputc(p.G8(), f); fputc(p.B8(), f);
    }
    fclose(f);
  }
}
