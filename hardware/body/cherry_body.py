#!/usr/bin/env python3
"""
Cherry cat body for the M5Stack StickS3.

Makes a smooth, rounded cat body (based on the niece's drawing) that holds
the StickS3 upright with its screen showing through a window on the front.
The body prints in two halves (front and back) held by 4 small screws.

Run:   python3 cherry_body.py            (writes STLs next to this file)
Needs: pip install numpy scikit-image manifold3d trimesh

Coordinates (mm): x = right (as you look at Cherry's face), y = backwards
(front face is at -y), z = up. The flat bottom is at z = 0.

All the numbers you may want to change are in the PARAMETERS block.
Stick positions come from M5Stack's official StickS3 CAD
(github.com/m5stack/M5_Hardware, Products/K150_StickS3/Structures/StickS3.stl).
"""
import os
import numpy as np
from skimage import measure
import manifold3d as mf
import trimesh

OUT = os.path.dirname(os.path.abspath(__file__))

# ----------------------------------------------------------------- PARAMETERS
RES = 0.30            # mesh grid size in mm (smaller = smoother, slower)

# Main body: a soft "mochi" shape. Round outline from the front, flatter
# front and back so it is easy to hold and the screen sits near the surface.
# v2 (2026-12-12): the stick lies sideways (landscape), like the face firmware.
# The upright v1 is kept in v1_upright/.
BODY_A = 41.0         # half width  (x)  -> 82 mm wide
BODY_B = 14.0         # half depth  (y)  -> 28 mm deep
BODY_C = 30.0         # half height (z)
BODY_ZC = 29.0        # height of the body centre (bottom is cut flat at z=0)
N_OUTLINE = 2.4       # roundness of the front outline (2 = ellipse)
M_DEPTH = 6.5         # flatness of front/back (higher = flatter)

# Stick (official CAD: 24.0 x 48.06 x 14.08 mm, front button sticks out 0.92 mm)
STICK_W, STICK_H, STICK_D = 24.0, 48.06, 14.08
CLEAR = 0.25          # gap around the stick on each side
LANDSCAPE = True      # True: stick lies sideways (screen 240 wide x 135 tall)
USB_SIDE = "right"    # which side the USB-C end goes to, as you look at her face.
                      # Firmware uses setRotation(1); if the face shows upside down
                      # in the body, set this to "left" and run again.
CENTER_SCREEN = True  # shift the stick so the screen (not the stick) is centred
STICK_CZ = 30.5       # height of the stick's middle above the table
STICK_Z0 = 3.0        # (upright only) stick bottom height above the table
FRONT_WALL = 1.6      # plastic in front of the screen at its thinnest

# Ears (base centre, tip centre, base radius, tip radius, thickness factor)
EAR_BASE = (21.0, 49.5)   # (x, z) for the right ear; left is mirrored
EAR_TIP = (27.5, 63.0)
EAR_RB, EAR_RT = 11.0, 4.0
EAR_BACK = 2.5            # ear centre sits this far behind the split line; the
                          # ear's front is cut flat on the split line so it prints flat
EAR_FLAT = 0.55           # ear thickness = this x width

# Feet (centre x, z, y; radii)
FOOT = (14.0, 4.5, -10.0)
FOOT_R = (7.5, 6.0, 6.5)

# Tail: a flat band that hugs the body, from the back round the right side
TAIL_R0, TAIL_R1 = 4.8, 3.4   # band radius at the root and at the tip
TAIL_RAISE = 2.4              # how far the band stands off the surface

# Paint guides: shallow recesses that make painting easy
PAINT_GUIDES = True
GUIDE_DEPTH = 0.6

# Screws: 4 x M2.5 x 8 self-tapping (or M2 x 8), from the back
SCREWS = [(-26.0, 23.5), (-26.0, 37.5), (25.0, 48.0), (8.0, 13.0)]  # (x, z), landscape
SCREWS_UPRIGHT = [(-20.0, 27.0), (-18.5, 47.0), (20.0, 8.5), (18.5, 47.0)]
SCREW_PILOT = 2.1     # hole in the front half the screw cuts into
SCREW_CLEAR = 2.9     # hole in the back half
SCREW_HEAD = 5.2      # counterbore for the head
SCREW_UNDER_HEAD = 3.0  # plastic between head and the split line
# ---------------------------------------------------------------------------

# Derived stick placement
PW, PH, PD = STICK_W + 2 * CLEAR, STICK_H + 2 * CLEAR, STICK_D + 2 * CLEAR


def body_field(x, y, z):
    """~signed distance (mm) of the main body (negative inside)."""
    zr = z - BODY_ZC
    r = (np.abs(x / BODY_A) ** N_OUTLINE + np.abs(zr / BODY_C) ** N_OUTLINE) ** (1.0 / N_OUTLINE)
    F = r ** M_DEPTH + np.abs(y / BODY_B) ** M_DEPTH
    return (F ** (1.0 / M_DEPTH) - 1.0) * BODY_B


def front_surface_y(x, z):
    """y of the front surface at (x, z) (negative number)."""
    zr = z - BODY_ZC
    r = (abs(x / BODY_A) ** N_OUTLINE + abs(zr / BODY_C) ** N_OUTLINE) ** (1.0 / N_OUTLINE)
    return -BODY_B * (1 - r ** M_DEPTH) ** (1.0 / M_DEPTH)


# Stick placement. Cut-outs are first drawn for an upright stick centred on
# (0, 0) in x-z ("stick frame": USB-C end at the bottom), then turned and moved.
SCREEN_MID = (18.5 + 43.7) / 2 - STICK_H / 2      # screen centre above stick centre (7.1)
if LANDSCAPE:
    ROT = -90.0 if USB_SIDE == "right" else 90.0  # degrees about y
    _sx = SCREEN_MID if USB_SIDE == "right" else -SCREEN_MID
    STICK_CX = _sx if CENTER_SCREEN else 0.0
    STICK_CZM = STICK_CZ
else:
    ROT = 0.0
    STICK_CX = 0.0
    STICK_CZM = STICK_Z0 + STICK_H / 2
    SCREWS = SCREWS_UPRIGHT


def to_body(px, pz):
    """stick-frame (x, z) -> body (x, z)"""
    t = np.radians(ROT)
    return (STICK_CX + px * np.cos(t) + pz * np.sin(t), STICK_CZM - px * np.sin(t) + pz * np.cos(t))


def _half_depth(x, z):
    zr = z - BODY_ZC
    r = (abs(x / BODY_A) ** N_OUTLINE + abs(zr / BODY_C) ** N_OUTLINE) ** (1.0 / N_OUTLINE)
    return BODY_B * max(0.0, 1 - r ** M_DEPTH) ** (1.0 / M_DEPTH)


# Put the stick face as far forward as the whole pocket front allows
# (at least FRONT_WALL of plastic everywhere in front of the stick).
_grid = [to_body(px, pz) for px in np.linspace(-STICK_W / 2 - CLEAR, STICK_W / 2 + CLEAR, 25)
         for pz in np.linspace(-STICK_H / 2 - CLEAR, STICK_H / 2 + CLEAR, 49)]
YF = -min(_half_depth(x, z) for x, z in _grid) + FRONT_WALL   # stick face (pocket front)
BACK_WALL = min(_half_depth(x, z) for x, z in _grid) - (YF + STICK_D + 2 * CLEAR)
assert BACK_WALL > 2.0, f"body too small for the stick (back wall {BACK_WALL:.1f} mm)"
YS = YF + 7.0          # split plane between front and back halves
EAR_Y = YS + EAR_BACK


def smin(a, b, k):
    h = np.clip(0.5 + 0.5 * (b - a) / k, 0, 1)
    return b + (a - b) * h - k * h * (1 - h)


def smax(a, b, k):
    return -smin(-a, -b, k)


def round_cone(p, a, b, ra, rb):
    """Distance to a cone with rounded ends between points a and b."""
    ba = b - a
    pa = p - a
    l2 = ba @ ba
    t = np.clip((pa @ ba) / l2, 0, 1)
    r = ra + (rb - ra) * t
    d = pa - t[..., None] * ba
    return np.linalg.norm(d, axis=-1) - r


def ellipsoid(p, c, r):
    q = (p - c) / r
    k0 = np.linalg.norm(q, axis=-1)
    k1 = np.linalg.norm(q / r, axis=-1)
    return k0 * (k0 - 1.0) / np.maximum(k1, 1e-9)


def surface_point(theta, z, inset):
    """Point on the body surface at angle theta (0 = back, 90 = right, 180 = front)."""
    d = np.array([np.sin(np.radians(theta)), np.cos(np.radians(theta))])
    lo, hi = 0.0, 60.0
    for _ in range(40):
        mid = (lo + hi) / 2
        if body_field(np.array(d[0] * mid), np.array(d[1] * mid), np.array(z)) < 0:
            lo = mid
        else:
            hi = mid
    s = lo - inset
    return np.array([d[0] * s, d[1] * s, z])


# Tail path: (angle, height). Angle 0 = middle of the back, -90 = the side
# that is on your left when you look at her face. Starts low on the back,
# sweeps to the side and curls up. It stays on the back so it is flat to hold.
TAIL_PATH = [(8, 6.5), (-5, 6.0), (-25, 7.0), (-40, 9.0), (-50, 12.5),
             (-55, 16.5), (-53, 19.5)]


def cherry_field(P):
    x, y, z = P[..., 0], P[..., 1], P[..., 2]
    d = body_field(x, y, z)

    # ears (mirror x so both ears come from one formula)
    pe = P.copy()
    pe[..., 0] = np.abs(pe[..., 0])
    pe[..., 1] = (pe[..., 1] - EAR_Y) / EAR_FLAT + EAR_Y
    ear = round_cone(pe, np.array([EAR_BASE[0], EAR_Y, EAR_BASE[1]]),
                     np.array([EAR_TIP[0], EAR_Y, EAR_TIP[1]]), EAR_RB, EAR_RT) * EAR_FLAT
    ear = np.maximum(ear, YS - y)       # flat ear front, lies on the print bed
    # ears (and their soft blend) only live in the back half
    d = np.minimum(d, np.maximum(smin(d, ear, 4.0), YS - y))

    # feet
    pf = P.copy()
    pf[..., 0] = np.abs(pf[..., 0])
    foot = ellipsoid(pf, np.array([FOOT[0], FOOT[2], FOOT[1]]), np.array(FOOT_R))
    d = smin(d, foot, 3.0)

    # tail: chain of round cones hugging the surface
    path = smooth_path(TAIL_PATH)
    n = len(path)
    # the root grows out of the body; the rest stands TAIL_RAISE off the surface
    pts = [surface_point(t, zz, TAIL_R0 - TAIL_RAISE * min(1.0, 0.35 + i / (0.25 * n)))
           for i, (t, zz) in enumerate(path)]
    tail = np.full(d.shape, 1e9)
    for i in range(n - 1):
        ra = TAIL_R0 + (TAIL_R1 - TAIL_R0) * i / (n - 1)
        rb = TAIL_R0 + (TAIL_R1 - TAIL_R0) * (i + 1) / (n - 1)
        tail = np.minimum(tail, round_cone(P, pts[i], pts[i + 1], ra, rb))
    # flatten the band against the body (keep only the outer part)
    d = smin(d, tail, 1.8)

    if PAINT_GUIDES:
        # inner ear: a smaller, flatter copy of the ear set into the front
        # (a groove tracing a smaller ear shape on the flat front of each ear)
        pxz = pe.copy()
        pxz[..., 1] = EAR_Y
        inner = round_cone(pxz, np.array([EAR_BASE[0] + 1.0, EAR_Y, EAR_BASE[1] + 8.0]),
                           np.array([EAR_TIP[0] - 0.8, EAR_Y, EAR_TIP[1] - 2.2]), 4.6, 1.4)
        groove = smax(np.abs(inner) - 0.45, y - (YS + GUIDE_DEPTH), 0.2)
        groove = np.maximum(groove, 0.8 - body_field(x, y, z))   # only on the ears
        d = smax(d, -groove, 0.2)
        # two toe lines on each foot
        for tx in (-2.3, 2.3):
            a = np.array([FOOT[0] + tx, FOOT[2] - FOOT_R[2] + 1.2, 2.4])
            b = np.array([FOOT[0] + tx * 1.1, FOOT[2] - FOOT_R[2] + 2.4, 6.8])
            groove = round_cone(pf, a, b, 0.6, 0.6)
            d = smax(d, -groove, 0.25)

    # flat bottom with a softly rounded edge
    d = smax(d, -z, 1.2)
    return d


def smooth_path(pts, per_seg=6):
    """Catmull-Rom spline through the (angle, height) points, so the tail has no kinks"""
    p = np.array(pts, dtype=float)
    p = np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]])
    out = []
    for i in range(1, len(p) - 2):
        p0, p1, p2, p3 = p[i - 1], p[i], p[i + 1], p[i + 2]
        for t in np.linspace(0, 1, per_seg, endpoint=False):
            out.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t
                              + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    out.append(p[-2])
    return [tuple(q) for q in out]


def make_organic_mesh():
    lo = np.array([-BODY_A - 6, -BODY_B - 6, -0.5])
    hi = np.array([BODY_A + 6, BODY_B + 6, 75.0])
    shape = np.ceil((hi - lo) / RES).astype(int) + 1
    xs = [lo[i] + RES * np.arange(shape[i]) for i in range(3)]
    vol = np.empty(shape, dtype=np.float32)
    for i, xv in enumerate(xs[0]):
        Y, Z = np.meshgrid(xs[1], xs[2], indexing="ij")
        P = np.stack([np.full_like(Y, xv), Y, Z], axis=-1)
        vol[i] = cherry_field(P)
    verts, faces, _, _ = measure.marching_cubes(vol, 0.0, spacing=(RES, RES, RES))
    verts += lo
    m = trimesh.Trimesh(verts, faces, process=True)
    if m.volume < 0:          # make sure the outside faces point outwards
        m.invert()
    return m


# ------------------------------------------------------------ mechanical cuts
def box(x0, x1, y0, y1, z0, z1):
    return mf.Manifold.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])


def rbox_y(x0, x1, z0, z1, y0, y1, r):
    """box with rounded edges along y (rounded rectangle in the x-z view)"""
    r = min(r, (x1 - x0) / 2 - 1e-3, (z1 - z0) / 2 - 1e-3)
    c = mf.CrossSection.square([x1 - x0 - 2 * r, z1 - z0 - 2 * r]).offset(r, mf.JoinType.Round, quality=48)
    c = c.translate([x0 + r, z0 + r])
    return _xz_extrude(c, y0, y1)


def _xz_extrude(cs, y0, y1):
    # extrude a 2D shape drawn in (x, z) along +y from y0 to y1
    m = cs.extrude(y1 - y0)            # shape in (x, y), height along z
    m = m.rotate([90, 0, 0])           # (x, y, z) -> (x, -z, y)
    # after rotation: x stays, 2D-y becomes z, extrude goes to -y
    return m.translate([0, y1, 0])


def flared_window(x0, x1, z0, z1, r, y_in, y_out, flare):
    """window opening that widens towards the outside (45 deg chamfer)"""
    # y_out is in front of (more negative than) y_in
    inner = rbox_y(x0, x1, z0, z1, y_out, y_in + 0.3, r)
    outer = mf.Manifold.hull(mf.Manifold.batch_boolean([
        rbox_y(x0, x1, z0, z1, y_in - 0.02, y_in, r),
        rbox_y(x0 - flare, x1 + flare, z0 - flare, z1 + flare, y_in - 0.02 - flare, y_in - flare, r + flare),
        rbox_y(x0 - flare, x1 + flare, z0 - flare, z1 + flare, y_out - 0.02, y_out, r + flare),
    ], mf.OpType.Add))
    return inner + outer


def cyl_x(x0, x1, y, z, d):
    return mf.Manifold.cylinder(x1 - x0, d / 2, d / 2, 32).rotate([0, 90, 0]).translate([x0, y, z])


def cyl_y(y0, y1, x, z, d):
    return mf.Manifold.cylinder(y1 - y0, d / 2, d / 2, 40).rotate([-90, 0, 0]).translate([x, y0, z])


def cyl_z(z0, z1, x, y, d):
    return mf.Manifold.cylinder(z1 - z0, d / 2, d / 2, 32).translate([x, y, z0])


def _slot_x(x0, x1, y, z, h, w):
    a = cyl_x(x0, x1, y - (w - h) / 2, z, h)
    b = cyl_x(x0, x1, y + (w - h) / 2, z, h)
    return mf.Manifold.hull(a + b)


def cutters():
    """Everything removed from the body (shared by both halves)."""
    s0 = -STICK_H / 2                 # stick bottom in the stick frame
    X0 = -PW / 2
    Z0 = s0 - CLEAR
    yb = YF + PD                      # pocket back
    y_out = -BODY_B - 3               # in front of everything
    cuts = []
    # stick pocket (rounded corners like the stick)
    cuts.append(rbox_y(X0, -X0, Z0, Z0 + PH, YF, yb, 2.6))
    # screen window: official opening x 4.5..19.5, y 18.5..43.7 on the stick
    cuts.append(flared_window(-7.5, 7.5, s0 + 18.5, s0 + 43.7, 1.6, YF + 0.01, y_out, 1.5))
    # front button (KEY1 / BtnA): official slot x 5.8..19, y 9.5..11.8; give a finger room
    cuts.append(flared_window(-7.2, 8.0, s0 + 8.0, s0 + 13.2, 2.6, YF + 0.01, y_out, 1.5))
    # USB-C + plug body, straight down through the flat bottom
    cuts.append(rbox_y(-6.6, 6.6, -60, Z0 + 0.5, YF + 0.3, YF + 8.2, 2.5))
    # top end: mic / sensor holes -> hole out through the body
    cuts.append(cyl_z(Z0 + PH - 0.5, 80, 0, YS, 3.2))
    # side buttons: pin holes for a paperclip (parents only)
    cuts.append(cyl_x(-45, X0 + 0.5, YS, s0 + 8.5, 2.6))     # left button (stick y 6..11)
    cuts.append(cyl_x(-X0 - 0.5, 45, YS, s0 + 24.0, 2.6))    # right button (stick y 19..29)
    # sound slots on both sides, lined up with the stick's side vents
    for zc in (s0 + 14.0, s0 + 34.0):
        for sgn in (-1, 1):
            x0, x1 = (-45, X0 + 0.5) if sgn < 0 else (-X0 - 0.5, 45)
            cuts.append(_slot_x(x0, x1, YS, zc, 2.4, 7.0))
    stick = mf.Manifold.batch_boolean(cuts, mf.OpType.Add)
    stick = stick.rotate([0, ROT, 0]).translate([STICK_CX, 0, STICK_CZM])
    cuts = [stick]
    # screws (body frame)
    for sx, sz in SCREWS:
        cuts.append(cyl_y(YS - 5.5, YS + 0.01, sx, sz, SCREW_PILOT))
        cuts.append(cyl_y(YS - 0.01, YS + SCREW_UNDER_HEAD, sx, sz, SCREW_CLEAR))
        cuts.append(cyl_y(YS + SCREW_UNDER_HEAD, 40, sx, sz, SCREW_HEAD))
    return mf.Manifold.batch_boolean(cuts, mf.OpType.Add)


def to_manifold(tm):
    mesh = mf.Mesh(vert_properties=np.asarray(tm.vertices, dtype=np.float32),
                   tri_verts=np.asarray(tm.faces, dtype=np.uint32))
    return mf.Manifold(mesh)


def to_trimesh(m):
    mesh = m.to_mesh()
    return trimesh.Trimesh(np.asarray(mesh.vert_properties)[:, :3], np.asarray(mesh.tri_verts))


def main():
    print(f"stick face y={YF:.2f}, split y={YS:.2f}")
    organic = make_organic_mesh()
    print("organic mesh:", len(organic.faces), "faces, watertight", organic.is_watertight)
    body = to_manifold(organic)
    assert body.status() == mf.Error.NoError, body.status()
    body = body - cutters()
    whole = to_trimesh(body)
    big = 200
    front = body ^ box(-big, big, -big, YS, -big, big)
    back = body ^ box(-big, big, YS, big, -big, big)
    # print orientation: both halves lie on the flat split face
    front_p = to_trimesh(front)
    front_p.apply_transform(trimesh.transformations.rotation_matrix(np.radians(-90), [1, 0, 0]))
    back_p = to_trimesh(back)
    back_p.apply_transform(trimesh.transformations.rotation_matrix(np.radians(90), [1, 0, 0]))
    for m in (front_p, back_p):
        m.apply_translation([0, 0, -m.bounds[0][2]])
    whole.export(os.path.join(OUT, "cherry_body_assembled_preview.stl"))
    front_p.export(os.path.join(OUT, "cherry_body_front.stl"))
    back_p.export(os.path.join(OUT, "cherry_body_back.stl"))
    for n, m in (("front", front_p), ("back", back_p), ("whole", whole)):
        assert m.volume > 0, n
        print(n, "size", np.round(m.extents, 1), "volume cm3", round(m.volume / 1000, 1),
              "watertight", m.is_watertight, "faces", len(m.faces))


if __name__ == "__main__":
    main()
