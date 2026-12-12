// Desktop entry point: opens a StickS3-sized window and runs the real setup()/loop().
// Keys: Space or Left arrow = front button (BtnA), Down = BtnB, hold S = shake.
#include <M5GFX.h>
void setup(void);
void loop(void);
static int user_func(bool* running) {
  setup();
  do { loop(); } while (*running);
  return 0;
}
int main(int, char**) {
  lgfx::Panel_sdl::addKeyCodeMapping(SDLK_SPACE, 39);  // 39 = BtnA in M5Unified's PC mode
  lgfx::Panel_sdl::addKeyCodeMapping(SDLK_s, 20);      // 20 = pretend shake sensor
  return lgfx::Panel_sdl::main(user_func, 128);
}
