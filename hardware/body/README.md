# Cherry's printed body (v2, sideways screen)

A smooth cat body for the M5Stack StickS3, based on my niece's drawing.
It replaces the lumpy MakerWorld AI model. v1 (2026-12-11) held the stick
upright; v2 (2026-12-12) holds it **sideways**, the way the face firmware
draws (`setRotation(1)`, 240 x 135).

![preview](preview/cherry_body_preview.png)

## Files

| File | What it is |
|---|---|
| `cherry_body_front.stl` | Front half, already turned so it lies flat on the bed |
| `cherry_body_back.stl` | Back half (ears and tail), already lying flat |
| `cherry_body.py` | The editable source. Change the numbers at the top and run it to make new STLs |
| `preview/` | Pictures of the body and the print layout |

## Size

About 82 mm wide, 67 mm tall (59 without ears) and 32 mm deep. It's wider
than v1 so the sideways stick fits and the screen sits in the middle of the
face. Roughly 88 cm³, so about 35 to 50 g of PLA with normal infill.

## What's in it

- **Screen window** that matches the stick's own screen opening, with a small bevel.
- **Button opening** to the right of the screen for the front button (BtnA / KEY1).
- **USB-C hole** on Cherry's side (your right as you face her), big enough
  for a normal cable plug, so she charges standing up without opening.
  **Check:** this assumes `setRotation(1)` puts the USB end on the right. If
  the face shows upside down, set `USB_SIDE = "left"` in the script and run it again.
- **Paperclip holes** for the stick's two edge buttons: one underneath
  (power), one on top of the head (KEY2). They are small on purpose, so only
  a grown-up turns it off.
- **Sound slots**, two on top and two underneath, lined up with the stick's vents.
- **Small hole** on the other side (your left), over the stick's end holes (mic / sensors).
- **Paint guides:** a shallow groove outlining the inner ear, and toe lines on the feet.
- **Flat tail** that hugs the back, so it's comfortable to hold.
- No small parts that can come off. All outside edges are rounded.

Positions come from M5Stack's official StickS3 3D file
(github.com/m5stack/M5_Hardware, `Products/K150_StickS3/Structures/StickS3.stl`).
I checked in the computer that the stick fits with no collisions. Still print a
test first: real parts can differ by a few tenths of a mm.

## Print settings (assumed: Bambu printer, 0.4 mm nozzle, PLA)

- Both halves print **flat side down**, as the STLs are already turned. No supports should be needed.
- Layer height 0.12 to 0.16 mm for smooth curves.
- 3 walls, 15 to 20% gyroid infill.
- If the tail edge or the ear tips look rough, turn on "tree supports, on build plate only".

## Putting it together

1. Put the stick in the front half, screen facing the window, USB-C end on the right.
2. Put the back half on.
3. Screw in **4 × M2.5 × 8 mm self-tapping screws** (or M2 × 8) from the back.
   Don't over-tighten, PLA threads strip.

Gap around the stick is 0.25 mm per side (`CLEAR` in the script). If it rattles,
make it 0.15. If it's too tight, make it 0.35.

## Changing it

Install once: `pip install numpy scikit-image manifold3d trimesh`
Then run `python3 cherry_body.py`. It takes about 20 seconds.

Useful knobs at the top of the script: `LANDSCAPE` (False = upright like v1),
`USB_SIDE`, `CENTER_SCREEN`, `BODY_A/B/C` (size), `N_OUTLINE` (roundness),
`M_DEPTH` (how flat front and back are), `EAR_*`, `FOOT*`, `TAIL_PATH`,
`PAINT_GUIDES`, `CLEAR`, `SCREWS`. The script stops with a message if the
body gets too small for the stick.

## Still open

- Eyes / extra paint guides: not decided yet.
- Which vents are the speaker: the slots cover both ends, test by ear.
- Which side the USB-C end goes to (see the check above).

