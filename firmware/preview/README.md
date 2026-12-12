# Desktop preview

`../../docs/images/faces.png` shows the real `src/face.cpp` drawing code rendered on a computer (no device needed):
calm, blink, happy, and two dizzy frames. `render.cpp` (with `stubs.cpp` and `shim/`) is the small
program that made it. It was built against the M5GFX sources that PlatformIO downloads into
`.pio/libdeps/sticks3/M5GFX/src` with `g++ -DLGFX_LINUX_FB`, linking `lgfx_v1.cpp`, `LGFXBase.cpp`,
`lgfx_fonts.cpp`, `lgfx_v1_panel.cpp` and M5GFX's `lgfx/utility/*.c` and `lgfx/Fonts/**/*.c`.
It's a developer helper, not part of the firmware build.
