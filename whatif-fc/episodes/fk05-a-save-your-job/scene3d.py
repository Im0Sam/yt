"""Finders Keepers, Episode 5A (A: SAVE YOUR JOB, fk04 tied 0-0 so the tie-break picked A) — Blender scene. FINAL VOTE.
Library set (x = 400) for the hook + the staff office from fk03/fk04 (x = 430, door open onto the corridor). Ms. Pell is
already in the office; Nia plays her the CAM 3 clip, Pell clears her, then turns on Chloe (a false report means expulsion)
and leaves the call to Nia.
Shots (t in seconds, 30 fps):
  0.0-1.5   HOOK    reading room: Nia strides alone at the camera, her STAFF keys in hand, looks up into the lens at 0.25 s
  1.5-3.2   NIA     office, Nia in the monitor's glow, clicks PLAY ("Wait. Watch the camera first.")
  3.2-4.9   PELL    NEW: Pell bent toward the monitor, lit by it, from the desk side ("It fell out of her own wallet.")
  4.9-6.4   CLEARED NEW: Nia swivels to Pell and breaks into a smile (Pell: "You never took a cent. Keep your keys.")
  6.4-7.9   TURN    NEW: wide from the doorway, Pell turns on Chloe ("Miss Vance. A false report means expulsion.")
  7.9-9.4   CHLOE   Chloe close, terrified ("Please. I'll lose everything.")
  9.4-11.4  ASK     NEW: Pell turns back to Nia ("Your call, Nia. Do I report her?")
  11.4-13.6 FACE    Nia, at the monitor, looks up into the lens (peak)
  still @18.4 CLUE  NEW: Chloe's phone on the desk: LANDLORD "FRIDAY OR YOU'RE OUT." (her rent is due Friday too)"""
import sys, math, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent / 'engine3d'))
import bpy
from mathutils import Vector, Matrix
from lib3d import *

TEX = HERE / 'build' / 'tex'
S = setup(res=(540, 960), samples=10, exposure=-0.85)
world((0.6, 0.7, 0.85), 0.2)

SHOTS = [  # (name, start, end, frame step)
    ('hook', 0.0, 0.7, 1), ('hook', 0.7, 1.5, 2), ('nia', 1.5, 3.2, 2), ('pell', 3.2, 4.9, 2), ('cleared', 4.9, 6.4, 2),
    ('turn', 6.4, 7.0, 1), ('turn', 7.0, 7.9, 2), ('chloe', 7.9, 9.4, 2), ('ask', 9.4, 11.4, 2), ('face', 11.4, 11.7, 1),
    ('face', 11.7, 13.6, 2)]
STILLS = [('clue', 18.4)]


NIA = dict(skin=(0.27, 0.15, 0.09), hair='curly', top=(0.8, 0.56, 0.1), top_kind='jacket', pants=(0.03, 0.03, 0.035),
           shoes=(0.9, 0.9, 0.88), height=0.96, width=0.9, seed=21, eye_col=(0.1, 0.05, 0.02))
CHLOE = dict(skin='pale', hair='short', hair_col=(0.8, 0.64, 0.34), top=(0.85, 0.42, 0.58), top_kind='jacket', pants=(0.62, 0.68, 0.8),
             shoes=(0.95, 0.95, 0.93), height=1.0, width=0.92, seed=22, eye_col=(0.15, 0.33, 0.45))
AWAY = (400, -60, 0)
LX = 400


def wpos(o):
    return o.matrix_world.translation.copy()


def walk_pose(t, speed=1.9, amp=0.38):
    s = math.sin(2 * math.pi * speed * t)
    return dict(leg_l=-amp * s, leg_r=amp * s, knee_l=0.55 * max(0.0, s), knee_r=0.55 * max(0.0, -s),
                arm_l=(amp * 0.8 * s, 0.1, 0), arm_r=(-amp * 0.8 * s, -0.1, 0), elbow_l=-0.35, elbow_r=-0.35)


def talk(t, a, b, rate=7.0):
    if a < t < b:
        return 'open' if (t * rate) % 1 < 0.55 else 'neutral'
    return None


# =========================================================================================== HALDEN LIBRARY (x = 400), day
woodM = mat('libFloor', (0.42, 0.26, 0.14), 0.32, coat=0.35, bump=0.12, bump_scale=14)
box('l_floor', (10.4, 14.4, 0.1), (LX, 0.0, -0.05), woodM)
for k in range(-25, 26):                                                     # plank seams
    box('l_seam', (0.012, 14.4, 0.004), (LX + k * 0.2, 0.0, 0.001), mat('seam', (0.2, 0.12, 0.06), 0.6))
box('l_ceil', (10.4, 14.4, 0.1), (LX, 0.0, 3.65), mat('lCeil', (0.86, 0.84, 0.8), 0.9))
wallM = mat('lWall', (0.78, 0.72, 0.6), 0.85)
trimM = mat('lTrim', (0.3, 0.18, 0.1), 0.45, coat=0.3)
caseM = mat('lCase', (0.33, 0.2, 0.11), 0.5, coat=0.2)
# back wall (y = +6) with three tall bright windows, the HALDEN LIBRARY sign over the middle one
BW = 6.0
box('l_back', (10.4, 0.2, 3.7), (LX, BW, 1.85), wallM)
for wx in (-2.7, 0.0, 2.7):
    plane_img('l_win', str(TEX / 'window.png'), 1.2, 2.3, (LX + wx, BW - 0.105, 1.75), strength=2.2)
    box('l_winBar', (0.05, 0.06, 2.3), (LX + wx, BW - 0.13, 1.75), trimM)
    box('l_winBarH', (1.2, 0.06, 0.05), (LX + wx, BW - 0.13, 2.2), trimM)
    box('l_winFrame', (1.36, 0.02, 2.46), (LX + wx, BW - 0.09, 1.75), trimM)
    box('l_sill', (1.4, 0.25, 0.06), (LX + wx, BW - 0.15, 0.56), trimM)
plane_img('l_sign', str(TEX / 'libsign.png'), 1.6, 0.36, (LX, BW - 0.12, 3.12), strength=1.0, emit=False)
# left wall (x = LX - 5) with two tall windows
SW = LX - 5.0
box('l_left', (0.2, 14.4, 3.7), (SW, 0.0, 1.85), wallM)
for wy in (-0.2, 2.6):
    plane_img('l_lwin', str(TEX / 'window.png'), 1.2, 2.3, (SW + 0.105, wy, 1.75), rot=(math.pi / 2, 0, math.pi / 2), strength=2.0)
    box('l_lwinFrame', (0.02, 1.36, 2.46), (SW + 0.09, wy, 1.75), trimM)
box('l_right', (0.2, 14.4, 3.7), (LX + 5.0, 0.0, 1.85), wallM)
box('l_front', (10.4, 0.2, 3.7), (LX, -7.0, 1.85), wallM)


def bookcase(name, x, y, length, along='y', faces=(+1, -1), h=2.35):
    """A tall bookcase `length` m long; book planes on the given faces (+1/-1 along the perpendicular axis)."""
    d = 0.42
    if along == 'y':
        box(name, (d, length, h), (x, y, h / 2), caseM, bevel=0.01)
        box(name + 'Top', (d + 0.06, length + 0.06, 0.06), (x, y, h + 0.03), trimM)
        n = max(1, round(length / 1.0)); w = length / n
        for f in faces:
            for i in range(n):
                plane_img(name + 'B', str(TEX / 'books.png'), w * 0.98, h - 0.12, (x + f * (d / 2 + 0.004), y - length / 2 + w * (i + 0.5), h / 2),
                          rot=(math.pi / 2, 0, math.pi / 2 if f > 0 else -math.pi / 2), emit=False)
    else:
        box(name, (length, d, h), (x, y, h / 2), caseM, bevel=0.01)
        box(name + 'Top', (length + 0.06, d + 0.06, 0.06), (x, y, h + 0.03), trimM)
        n = max(1, round(length / 1.0)); w = length / n
        for f in faces:
            for i in range(n):
                plane_img(name + 'B', str(TEX / 'books.png'), w * 0.98, h - 0.12, (x - length / 2 + w * (i + 0.5), y + f * (d / 2 + 0.004), h / 2),
                          rot=(math.pi / 2, 0, 0 if f < 0 else math.pi), emit=False)


# the aisle (x = LX, y -6.5 .. -0.6) between two rows of tall cases, more rows beyond for depth
for sx in (-1, 1):
    bookcase('aisle', LX + sx * 0.95, -3.55, 5.9, 'y', faces=(-sx, sx))
    bookcase('row2', LX + sx * 2.9, -3.55, 5.9, 'y', faces=(-sx, sx))
bookcase('rwall', LX + 4.65, 1.6, 6.0, 'y', faces=(-1,))
plane_img('l_quiet', str(TEX / 'quiet.png'), 0.6, 0.19, (LX + 0.95, -0.58, 2.05), rot=(math.pi / 2, 0, math.pi), strength=0.9, emit=False)
# reading room: two long tables (long axis X) with green banker lamps, chairs
lampM = mat('lampGreen', (0.05, 0.3, 0.12), 0.2, coat=0.8)
brassM = mat('brass', (0.8, 0.6, 0.25), 0.25, metal=1.0)
tableM = mat('lTable', (0.36, 0.21, 0.11), 0.3, coat=0.5)
chairM = mat('lChair', (0.3, 0.18, 0.1), 0.45, coat=0.2)
TA = (LX - 1.75, 2.4)                       # Nia's table
TB = (LX + 2.2, 2.9)
for (tx, ty) in (TA, TB):
    box('t_top', (2.4, 0.9, 0.06), (tx, ty, 0.75), tableM, bevel=0.01)
    for lx in (-1.05, 1.05):
        box('t_leg', (0.08, 0.8, 0.72), (tx + lx, ty, 0.36), tableM)
    for lx in (-0.6, 0.6):
        cyl('lampBase', 0.06, 0.03, (tx + lx, ty, 0.795), brassM)
        cyl('lampStem', 0.012, 0.3, (tx + lx, ty, 0.94), brassM)
        sh = cyl('lampShade', 0.11, 0.07, (tx + lx, ty - 0.03, 1.11), lampM, rot=(0, math.pi / 2, 0), verts=16)
        sh.scale = (1, 1, 1.0)
        box('lampGlow', (0.18, 0.04, 0.01), (tx + lx, ty - 0.03, 1.07), emissive('lampE', (1.0, 0.85, 0.55), 6.0))
        light('lampL', 'POINT', 8, (tx + lx, ty - 0.03, 1.0), (1.0, 0.8, 0.5), size=0.05)


def chair(x, y, face):
    o = empty('chair', (x, y, 0))
    box('cSeat', (0.46, 0.44, 0.05), (0, 0, 0.45), chairM, bevel=0.01, parent=o)
    box('cBack', (0.46, 0.05, 0.5), (0, 0.22, 0.73), chairM, bevel=0.01, parent=o)
    for (a, b) in ((-0.2, -0.19), (0.2, -0.19), (-0.2, 0.19), (0.2, 0.19)):
        box('cLeg', (0.04, 0.04, 0.45), (a, b, 0.225), chairM, parent=o)
    o.rotation_euler = (0, 0, face)
    return o


NSEAT = (LX - 2.0, 1.55)
chair(NSEAT[0], NSEAT[1] - 0.02, math.pi)      # Nia's chair (she faces +Y, the back is toward -Y)
chair(LX - 1.0, 1.55, math.pi)
for cx in (-0.7, 0.4):
    chair(TB[0] + cx, TB[1] + 0.85, 0)
    chair(TB[0] + cx, TB[1] - 0.85, math.pi)
# Nia's things on the table: the FINAL NOTICE, a closed laptop, a pencil
plane_img('rentNote', str(TEX / 'rent.png'), 0.2, 0.26, (NSEAT[0] + 0.05, 2.12, 0.782), rot=(0, 0, math.pi + 0.12), strength=0.5, emit=True)
box('laptop', (0.34, 0.24, 0.02), (NSEAT[0] - 0.42, 2.2, 0.79), mat('laptopM', (0.2, 0.2, 0.22), 0.3, metal=0.6), bevel=0.006)
box('book1', (0.2, 0.28, 0.05), (NSEAT[0] + 0.45, 2.35, 0.805), mat('bookR', (0.55, 0.1, 0.12), 0.6), bevel=0.004)
# the ceiling camera dome (the clue) over the reading room
DOME = (LX + 0.1, 0.9, 3.6)
cyl('domeMount', 0.11, 0.04, (DOME[0], DOME[1], DOME[2] - 0.02), mat('domeW', (0.9, 0.9, 0.9), 0.4))
sphere('dome', 0.09, (DOME[0], DOME[1], DOME[2] - 0.04), mat('domeG', (0.02, 0.02, 0.03), 0.05, coat=1.0), scale=(1, 1, 0.8))
sphere('domeLed', 0.012, (DOME[0] + 0.0, DOME[1] - 0.075, DOME[2] - 0.065), emissive('ledE', (1.0, 0.05, 0.03), 40.0))
light('domeLedL', 'POINT', 0.6, (DOME[0], DOME[1] - 0.09, DOME[2] - 0.08), (1.0, 0.1, 0.05), size=0.02)
# lights: daylight through the windows, ceiling panels, aisle lights, and a soft key that follows the active camera
for (px, py) in ((-1.75, 2.4), (2.2, 2.9), (0.0, 0.6), (0.0, 4.6), (-3.5, 1.0), (3.5, 1.0)):
    box('panel', (1.2, 0.5, 0.02), (LX + px, py, 3.59), emissive('panelE', (1.0, 0.97, 0.92), 3.0))
    light('l_panel', 'AREA', 45, (LX + px, py, 3.5), (1.0, 0.96, 0.9), size=1.2)
for py in (-1.6, -3.6, -5.6):
    box('aPanel', (0.5, 1.0, 0.02), (LX, py, 3.59), emissive('panelE2', (1.0, 0.97, 0.92), 3.0))
    light('l_aisle', 'AREA', 40, (LX, py, 3.4), (1.0, 0.95, 0.88), size=0.8)
light('l_sunB', 'AREA', 160, (LX, BW - 0.4, 1.9), (1.0, 0.96, 0.9), size=7.0, rot=(math.radians(-90), 0, 0))
light('l_sunL', 'AREA', 110, (SW + 0.4, 1.2, 1.9), (1.0, 0.97, 0.92), size=5.0, rot=(0, math.radians(-90), 0))
KEY = light('key', 'AREA', 30, (LX, 0, 1.5), (1.0, 0.95, 0.88), size=1.0)

# people
nia = Char('nia', **NIA)
hairN = bpy.data.materials['nia_hair']
_p = hairN.node_tree.nodes['Principled BSDF']; _p.inputs['Sheen Weight'].default_value = 0.08; _p.inputs['Roughness'].default_value = 0.65
import random as _r
_R = _r.Random(5)
for i in range(34):                                   # a high curly puff on top of her head
    th = _R.uniform(0, 2 * math.pi); ph = _R.uniform(0, math.pi); rr = _R.uniform(0.035, 0.07)
    sphere('niaPuff', _R.uniform(0.028, 0.04), (rr * math.sin(ph) * math.cos(th), 0.03 + rr * math.sin(ph) * math.sin(th), 0.15 + rr * 0.75 * math.cos(ph)),
           hairN, parent=nia.head, seg=(10, 7))
goldM = mat('gold', (0.9, 0.7, 0.3), 0.2, metal=1.0)
for sx in (-1, 1):
    sphere('niaEar', 0.011, (sx * 0.115, -0.005, -0.045), goldM, parent=nia.head)
chloe = Char('chloe', **CHLOE)
hairC = bpy.data.materials['chloe_hair']
box('chloeLong', (0.25, 0.07, 0.3), (0, 0.075, -0.1), hairC, bevel=0.04, subsurf=1, parent=chloe.head)
for sx in (-1, 1):
    box('chloeSide', (0.035, 0.07, 0.2), (sx * 0.117, 0.02, -0.06), hairC, bevel=0.015, subsurf=1, parent=chloe.head)
    sphere('chloeHoop', 0.014, (sx * 0.113, -0.01, -0.05), goldM, parent=chloe.head)
for i in range(4):
    sphere('chloeFringe', 0.05, (-0.055 + i * 0.03, -0.083 + 0.004 * i, 0.088 - 0.012 * i), hairC, scale=(1.25, 0.75, 0.62), rot=(0.5, 0.0, -0.3), parent=chloe.head)
box('chloeScarf', (0.3, 0.12, 0.06), (0, -0.02, 0.56), mat('scarf', (0.96, 0.94, 0.9), 0.85, sheen=0.4), bevel=0.03, parent=chloe.chest)


def add_smile(ch):
    cu = bpy.data.curves.new(ch.name + '_m_smile', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = 0.0034; cu.bevel_resolution = 2
    sp = cu.splines.new('BEZIER'); sp.bezier_points.add(2)
    for i, (x, z) in enumerate(((-0.032, 0.009), (0, -0.007), (0.032, 0.009))):
        bp = sp.bezier_points[i]; bp.co = (x, 0, z); bp.handle_left_type = bp.handle_right_type = 'AUTO'
    o = link(bpy.data.objects.new(ch.name + '_mouth_smile', cu)); cu.materials.append(bpy.data.materials[ch.name + '_lip'])
    o.parent = ch.head; o.location = (0, -0.112, -0.068)
    o.scale = (0.0001, 0.0001, 0.0001)
    ch.mouths['smile'] = o


for _c in (nia, chloe):
    add_smile(_c)

# Chloe's pink wallet: closed (in her pocket / falling / on the floor / in Nia's hand), and open (in Nia's hands)
pinkM = mat('pinkWallet', (0.85, 0.3, 0.5), 0.35, coat=0.6, bump=0.1, bump_scale=120)
WCLOSED = empty('walletC')
box('wcBody', (0.17, 0.02, 0.095), (0, 0, 0), pinkM, bevel=0.008, parent=WCLOSED)
box('wcClasp', (0.03, 0.026, 0.02), (0.07, 0, 0.0), goldM, bevel=0.004, parent=WCLOSED)
WOPEN = empty('walletO')
box('woL', (0.15, 0.008, 0.095), (-0.078, 0.004, 0), pinkM, bevel=0.004, parent=WOPEN, rot=(0, 0, 0.18))
box('woR', (0.15, 0.008, 0.095), (0.078, 0.004, 0), pinkM, bevel=0.004, parent=WOPEN, rot=(0, 0, -0.18))
plane_img('woID', str(TEX / 'idcard.png'), 0.12, 0.075, (-0.078, -0.007, -0.004), rot=(math.pi / 2, 0, -0.18), parent=WOPEN, strength=0.6)
for k in range(4):                                     # four notes stay in; the fifth falls out (FALL below)
    plane_img('woBill', str(TEX / 'bill.png'), 0.15, 0.065, (0.075 + 0.004 * k, -0.006 - 0.001 * k, 0.022 + 0.011 * k),
              rot=(math.pi / 2, 0, -0.18 + 0.06 * (k - 2)), parent=WOPEN, strength=0.55)



# =========================================================================================== STAFF OFFICE (x = 430), day
OX = 430.0
OY0, OY1 = -1.5, 3.0
carpetM = mat('oCarpet', (0.2, 0.24, 0.3), 0.95, bump=0.25, bump_scale=300)
oWallM = mat('oWall', (0.74, 0.76, 0.74), 0.85)
box('o_floor', (4.4, 4.9, 0.1), (OX, 0.75, -0.05), carpetM)
box('o_ceil', (4.4, 4.9, 0.1), (OX, 0.75, 3.05), mat('oCeil', (0.88, 0.88, 0.86), 0.9))
box('o_back', (4.4, 0.2, 3.1), (OX, OY1 + 0.1, 1.5), oWallM)
for (cx, wdt) in ((OX - 1.375 - 0.825 / 2, 0.825), (OX - 0.45 + 2.65 / 2, 2.65)):   # front wall with a doorway (x OX-1.375 .. OX-0.45)
    box('o_front', (wdt, 0.2, 3.1), (cx, OY0 - 0.1, 1.5), oWallM)
box('o_frontTop', (0.925, 0.2, 1.0), (OX - 0.9125, OY0 - 0.1, 2.6), oWallM)
# fk04: the library corridor outside the door (bookcases, warm light)
box('c_floor', (3.0, 3.0, 0.1), (OX - 0.9, OY0 - 1.6, -0.05), woodM)
box('c_ceil', (3.0, 3.0, 0.1), (OX - 0.9, OY0 - 1.6, 3.05), mat('cCeil', (0.86, 0.84, 0.8), 0.9))
box('c_back', (3.0, 0.2, 3.1), (OX - 0.9, OY0 - 2.9, 1.5), wallM)
bookcase('c_case', OX - 0.9, OY0 - 2.55, 2.6, 'x', faces=(+1,))
for sx in (-1, 1):
    box('c_side', (0.2, 3.0, 3.1), (OX - 0.9 + sx * 1.5, OY0 - 1.6, 1.5), wallM)
light('c_light', 'AREA', 60, (OX - 0.9, OY0 - 1.5, 2.9), (1.0, 0.93, 0.82), size=1.5)
box('o_right', (0.2, 4.9, 3.1), (OX + 2.1, 0.75, 1.5), oWallM)
box('o_left', (0.2, 4.9, 3.1), (OX - 2.1, 0.75, 1.5), oWallM)
plane_img('o_win', str(TEX / 'window.png'), 1.1, 1.5, (OX - 1.995, 1.3, 1.6), rot=(math.pi / 2, 0, math.pi / 2), strength=2.0)
box('o_winFrame', (0.02, 1.24, 1.64), (OX - 1.985, 1.3, 1.6), trimM)
# the door in the front wall + the rota board beside it (behind Chloe in her close-ups)
HINGE = empty('o_hinge', (OX - 1.35, OY0 + 0.02, 0))          # fk04: the door swings into the room (hinge on its left edge)
box('o_door', (0.9, 0.04, 2.1), (0.45, 0, 1.05), mat('oDoor', (0.42, 0.27, 0.15), 0.45, coat=0.3), bevel=0.01, parent=HINGE)
cyl('o_handle', 0.025, 0.12, (0.8, 0.05, 1.0), brassM, rot=(0, math.pi / 2, 0), parent=HINGE)
plane_img('o_rota', str(TEX / 'rota.png'), 0.9, 0.67, (OX + 0.55, OY0 + 0.025, 1.6), rot=(math.pi / 2, 0, math.pi), strength=0.6, emit=True)
plane_img('o_staff', str(TEX / 'staffonly.png'), 0.4, 0.13, (0.45, 0.025, 1.9), rot=(math.pi / 2, 0, math.pi), strength=0.5, emit=True, parent=HINGE)
# shelves on the back wall: lost-property boxes, binders
shelfM = mat('oShelf', (0.6, 0.6, 0.62), 0.4, metal=0.5)
for z in (0.9, 1.5, 2.1):
    box('o_shelf', (1.8, 0.35, 0.03), (OX + 0.9, OY1 - 0.18, z), shelfM)
    for k in range(5):
        c = [(0.7, 0.55, 0.35), (0.2, 0.35, 0.6), (0.6, 0.2, 0.2), (0.75, 0.7, 0.55), (0.25, 0.45, 0.3)][(k + int(z * 10)) % 5]
        box('o_boxes', (0.28, 0.28, 0.26 + 0.04 * (k % 2)), (OX + 0.15 + k * 0.36, OY1 - 0.18, z + 0.15), mat(f'oBox{k}', c, 0.8), bevel=0.01)
box('o_cab', (0.5, 0.6, 1.3), (OX - 1.6, OY1 - 0.35, 0.65), mat('oCab', (0.45, 0.47, 0.5), 0.35, metal=0.6), bevel=0.01)
# the desk with the CCTV monitor, keyboard, mouse and Chloe's phone
DESK = (OX, 1.6)
box('o_desk', (1.5, 0.72, 0.05), (DESK[0], DESK[1], 0.735), mat('oDesk', (0.85, 0.83, 0.8), 0.4, coat=0.2), bevel=0.01)
for (a, b) in ((-0.7, -0.31), (0.7, -0.31), (-0.7, 0.31), (0.7, 0.31)):
    box('o_dleg', (0.05, 0.05, 0.71), (DESK[0] + a, DESK[1] + b, 0.355), shelfM)
blackM = mat('oBlack', (0.02, 0.02, 0.025), 0.35)
MON = (OX, 1.8, 1.1)
box('o_mon', (0.66, 0.05, 0.42), MON, blackM, bevel=0.01)
box('o_monNeck', (0.06, 0.04, 0.25), (MON[0], MON[1] + 0.03, 0.88), blackM)
box('o_monFoot', (0.26, 0.2, 0.015), (MON[0], MON[1] + 0.02, 0.767), blackM, bevel=0.005)
SCR_PLAY = plane_img('scrPlay', str(TEX / 'mon_play.png'), 0.62, 0.3875, (MON[0], MON[1] - 0.026, MON[2]), strength=1.6)
SCR_SEND = plane_img('scrSend', str(TEX / 'mon_send.png'), 0.62, 0.3875, (MON[0], MON[1] - 0.028, MON[2]), strength=1.6)
SEND_AT = (MON[0], MON[1] - 0.028, MON[2])
box('o_kb', (0.44, 0.15, 0.02), (OX, 1.42, 0.77), mat('oKb', (0.15, 0.15, 0.17), 0.5), bevel=0.005)
MOUSE = (OX - 0.36, 1.4, 0.775)
sphere('o_mouse', 0.035, MOUSE, mat('oMouse', (0.15, 0.15, 0.17), 0.3), scale=(0.8, 1.2, 0.45))
cup = cyl('o_cup', 0.04, 0.1, (OX + 0.6, 1.75, 0.81), mat('oCup', (0.9, 0.9, 0.88), 0.3))
PHONE = (OX + 0.42, 1.38, 0.766)
box('cPhone', (0.075, 0.155, 0.009), PHONE, mat('cPhoneM', (0.85, 0.75, 0.8), 0.3, metal=0.3), bevel=0.006)
plane_img('cPhoneScr', str(TEX / 'cphone.png'), 0.068, 0.144, (PHONE[0], PHONE[1], PHONE[2] + 0.0052), rot=(0, 0, 0), strength=1.2)
# office chair (Nia sits facing +Y, toward the monitor)
NSEAT3 = (OX, 0.88)
ch_o = empty('oChair', (NSEAT3[0], NSEAT3[1] - 0.04, 0))
box('ocSeat', (0.5, 0.48, 0.07), (0, 0, 0.45), blackM, bevel=0.02, parent=ch_o)
box('ocBack', (0.46, 0.06, 0.45), (0, -0.27, 0.8), blackM, bevel=0.03, parent=ch_o)
cyl('ocPost', 0.03, 0.4, (0, 0, 0.22), shelfM, parent=ch_o)
for k in range(5):
    a = k * 2 * math.pi / 5
    box('ocLeg', (0.03, 0.3, 0.03), (0.15 * math.sin(a), 0.15 * math.cos(a), 0.04), shelfM, rot=(0, 0, -a), parent=ch_o)
# lights: ceiling panels, the window, the monitor's cool glow
for (px, py) in ((0.0, 0.4), (0.0, 2.2)):
    box('o_panel', (1.2, 0.5, 0.02), (OX + px, py, 2.99), emissive('panelE3', (1.0, 0.97, 0.92), 3.0))
    light('o_panelL', 'AREA', 40, (OX + px, py, 2.9), (1.0, 0.96, 0.9), size=1.2)
light('o_sun', 'AREA', 70, (OX - 1.6, 1.3, 1.6), (1.0, 0.97, 0.92), size=2.0, rot=(0, math.radians(-90), 0))
MGLOW = light('monGlow', 'AREA', 6, (MON[0], MON[1] - 0.25, MON[2]), (0.75, 0.85, 1.0), size=0.5, rot=(math.radians(90), 0, 0))


SCR_SAVED = plane_img('scrSaved', str(TEX / 'mon_saved.png'), 0.62, 0.3875, AWAY, strength=1.6)
SAVED_AT = (MON[0], MON[1] - 0.03, MON[2])

# Ms. Pell, head librarian (NEW in fk04): sixties, grey hair in a bun, navy cardigan, grey trousers, black shoes,
# a red lanyard with her HALDEN staff card; carries Chloe's incident report on a clipboard. Voice bf_emma.
PELL = dict(skin=(0.68, 0.47, 0.36), hair='short', hair_col=(0.17, 0.165, 0.16), top=(0.1, 0.13, 0.27), top_kind='jacket',
            pants=(0.32, 0.32, 0.34), shoes=(0.05, 0.05, 0.05), height=0.97, width=1.05, seed=31, eye_col=(0.2, 0.15, 0.1))
pell = Char('pell', **PELL)
sphere('pellBun', 0.062, (0, 0.11, 0.07), bpy.data.materials['pell_hair'], parent=pell.head)
redM = mat('lanyard', (0.75, 0.08, 0.08), 0.6)
for sx in (-1, 1):
    box('pellLan', (0.018, 0.008, 0.3), (sx * 0.06, -0.128, 0.42), redM, rot=(0, -sx * 0.25, 0), parent=pell.chest)
plane_img('pellCard', str(TEX / 'pellcard.png'), 0.07, 0.098, (0, -0.135, 0.24), strength=0.5, parent=pell.chest)
CLIP = empty('clipboard')
box('clipB', (0.23, 0.012, 0.31), (0, 0.004, 0), mat('clipBrd', (0.45, 0.3, 0.17), 0.5), bevel=0.004, parent=CLIP)
plane_img('clipRep', str(TEX / 'report.png'), 0.2, 0.264, (0, -0.004, -0.01), strength=0.55, parent=CLIP)
box('clipClamp', (0.09, 0.02, 0.03), (0, -0.004, 0.15), mat('clipMetal', (0.7, 0.7, 0.72), 0.3, metal=1.0), bevel=0.004, parent=CLIP)

cam_hook = camera('cam_hook', 34, 2.2)
cam_nia = camera('cam_nia', 40, 2.0)
cam_pell = camera('cam_pell', 40, 2.0)
cam_cleared = camera('cam_cleared', 40, 2.0)
cam_turn = camera('cam_turn', 26, 3.0)
cam_chloe = camera('cam_chloe', 42, 2.0)
cam_ask = camera('cam_ask', 40, 2.0)
cam_face = camera('cam_face', 44, 2.0)
cam_clue = camera('cam_clue', 30, 2.4)
CAMS = {'hook': cam_hook, 'nia': cam_nia, 'pell': cam_pell, 'cleared': cam_cleared, 'turn': cam_turn, 'chloe': cam_chloe,
        'ask': cam_ask, 'face': cam_face, 'clue': cam_clue}
CHARS = [nia, chloe, pell]

# fk05: Nia's library keys (ring + a big yellow STAFF tag), in her right hand in the hook
KEYS = empty('keys')
KEYS.scale = (1.8, 1.8, 1.8)
cyl('keyRing', 0.022, 0.004, (0, 0, 0), brassM, rot=(math.pi / 2, 0, 0), parent=KEYS)
for k in range(3):
    box('keyBlade', (0.012, 0.003, 0.05), (-0.01 + 0.01 * k, 0, -0.035), mat('keySteel', (0.75, 0.75, 0.78), 0.25, metal=1.0), rot=(0, 0.25 * (k - 1), 0), parent=KEYS)
plane_img('keyTag', str(TEX / 'keytag.png'), 0.06, 0.084, (0.0, -0.004, -0.07), strength=0.7, parent=KEYS)
box('keyTagB', (0.062, 0.003, 0.086), (0.0, 0.0, -0.07), mat('keyTagM', (1.0, 0.75, 0.1), 0.4), parent=KEYS)

_PREV_ROT = {}


def aimcam(cam, loc, target, dof_off=0.0):
    cam.location = Vector(loc)
    aim(cam, target)
    # keep the Euler angles continuous between keyed frames (a flip makes the motion blur spin the whole frame)
    if cam.name in _PREV_ROT:
        e = cam.rotation_euler.copy(); e.make_compatible(_PREV_ROT[cam.name]); cam.rotation_euler = e
    _PREV_ROT[cam.name] = cam.rotation_euler.copy()
    cam.data.dof.focus_distance = max(0.25, (Vector(target) - cam.location).length - dof_off)


def keylight(loc, target, energy):
    KEY.location = Vector(loc); aim(KEY, target); KEY.data.energy = energy


def face_dir(frm, to):
    """rotation_euler.z so a character at `frm` faces `to` (characters face local -Y)."""
    dx, dy = to[0] - frm[0], to[1] - frm[1]
    return math.atan2(dx, -dy)


def fwd(rz):
    return Vector((math.sin(rz), -math.cos(rz), 0))


CO = (OX + 0.45, 0.22)       # Chloe standing behind Nia's chair (right)
P2 = (OX - 0.6, 0.95)        # Pell standing at Nia's left, by the desk
PF = (OX - 1.35, 0.15)       # Pell for the face shot (off to the side, out of frame)
R_DESK = math.pi
R_PELL = face_dir(NSEAT3, P2)
R_P_MON = face_dir(P2, (MON[0], MON[1]))
R_P_NIA = face_dir(P2, NSEAT3)
R_P_CHL = face_dir(P2, CO)


def nia_rot(t):
    """Nia's chair swivel: desk -> Pell (4.75-5.1) -> back to the desk (10.2-10.8, while the ASK shot is on Pell)."""
    r = R_DESK + (R_PELL - R_DESK) * ease(seg(t, 4.75, 5.1))
    r += (R_DESK - R_PELL) * ease(seg(t, 10.3, 10.9))
    return r


def pell_rot(t):
    """Pell: monitor -> Nia (4.8-5.1) -> Chloe (6.4-6.75) -> Nia (9.4-9.8)."""
    r = R_P_MON + (R_P_NIA - R_P_MON) * ease(seg(t, 4.8, 5.1))
    r += (R_P_CHL - R_P_NIA) * ease(seg(t, 6.4, 6.75))
    r += (R_P_NIA - R_P_CHL) * ease(seg(t, 9.4, 9.8))
    return r


def state(t):
    # ---------------- NIA
    if t < 1.5:                                   # HOOK: strides across the reading room alone, keys in hand, looks up into the lens
        k = eout(seg(t, 0.0, 0.95))
        nia.root.location = (LX - 0.05, -1.05 + 1.0 * k, 0.012 * abs(math.sin(2 * math.pi * 1.9 * t)) * (1 - k))
        nia.root.rotation_euler = (0, 0, math.pi)
        wp = walk_pose(t, 1.9, 0.36 * (1 - k))
        lift = ease(seg(t, 0.1, 0.6))           # raises the keys a little toward the lens as she stops
        wp.update(arm_r=(-0.2 - 0.85 * lift, 0.25 * lift, 0), elbow_r=-0.3 - 0.7 * lift)
        up = eout(seg(t, 0.2, 0.45))
        nia.pose(head=(0.3 - 0.36 * up, 0, 0.08 * (1 - up)), look=(0, -0.18 + 0.22 * up), brows=0.25 + 0.3 * up, brow_tilt=-0.35,
                 mouth='neutral', blink=1.0 if 1.15 < t < 1.21 else 0.0, **wp)
        ch_o.rotation_euler = (0, 0, 0)
    else:                                         # OFFICE: seated, the chair swivels
        r = nia_rot(t)
        nia.root.location = (NSEAT3[0], NSEAT3[1], 0.04); nia.root.rotation_euler = (0, 0, r)
        ch_o.rotation_euler = (0, 0, r - math.pi)
        mouse = dict(arm_r=(-0.6, 0.18, 0), elbow_r=-0.55, arm_l=(-0.25, -0.05, 0), elbow_l=-1.2)
        lap = dict(arm_r=(-0.35, 0.1, 0), elbow_r=-0.9, arm_l=(-0.35, -0.1, 0), elbow_l=-0.9)
        if t < 3.2:                               # 'Wait. Watch the camera first.' -> clicks PLAY at 2.9
            nia.pose(sit=1.0, head=(0.04, 0, 0), look=(0, 0.0), brows=0.5, brow_tilt=-0.3, mouth=talk(t, 1.62, 2.8, 6.5) or 'neutral',
                     blink=1.0 if 3.0 < t < 3.06 else 0.0, **mouse)
        elif t < 4.9:                             # watches the playback
            nia.pose(sit=1.0, head=(0.06, 0, 0), look=(0, 0.0), brows=0.45, brow_tilt=-0.2, mouth='neutral', **mouse)
        elif t < 6.4:                             # CLEARED: turns to Pell, relief, a smile
            sm = seg(t, 5.3, 6.4) > 0
            nia.pose(sit=1.0, head=(0.0, 0, 0), look=(0, 0.03), brows=0.55, brow_tilt=-0.35 + 0.3 * ease(seg(t, 5.2, 5.6)),
                     mouth='smile' if sm else 'open' if 5.0 < t < 5.3 else 'neutral', blink=1.0 if 5.8 < t < 5.86 else 0.0, **lap)
        elif t < 11.4:                            # Pell turns on Chloe; Nia watches, the smile gone
            nia.pose(sit=1.0, head=(0.05, 0, -0.25 * ease(seg(t, 6.6, 7.0)) * (1 - ease(seg(t, 9.4, 9.8)))), look=(0.05, 0.02),
                     brows=0.6, brow_tilt=-0.5, mouth='sad', **lap)
        else:                                     # FACE: looks up from the screen into the lens
            up = eout(seg(t, 11.42, 11.72))
            nia.pose(sit=1.0, head=(0.22 - 0.26 * up, 0, -0.18 * up), look=(-0.2 * up, -0.12 + 0.15 * up), brows=0.5 + 0.25 * up, brow_tilt=-0.45,
                     mouth='neutral', blink=1.0 if 12.9 < t < 12.96 else 0.0, **mouse)
    # ---------------- CHLOE (behind Nia's chair)
    chloe.root.location = (CO[0], CO[1], 0)
    if t < 6.4:                                   # watching the playback; her face falls when it shows the truth
        chloe.root.rotation_euler = (0, 0, math.pi - 0.15)
        st = ease(seg(t, 3.3, 3.8))
        chloe.pose(head=(0.18 + 0.12 * st, 0, -0.06), look=(0, -0.05), brows=0.5 + 0.3 * st, brow_tilt=-0.4 - 0.3 * st,
                   mouth='sad', arm_r=(-0.25, -0.1, 0), elbow_r=-1.3, arm_l=(-0.25, 0.1, 0), elbow_l=-1.3, blink=1.0 if 4.4 < t < 4.46 else 0.0)
    elif t < 9.4:                                 # turns to Pell, terrified ('Please. I'll lose everything.')
        k = ease(seg(t, 6.45, 6.85))
        chloe.root.rotation_euler = (0, 0, (math.pi - 0.15) + (face_dir(CO, P2) - (math.pi - 0.15)) * k)
        beg = ease(seg(t, 7.9, 8.3))
        chloe.pose(head=(0.12, 0, 0), look=(0, -0.02), brows=0.85, brow_tilt=-0.85, mouth=talk(t, 8.0, 9.2, 6.5) or 'sad',
                   arm_r=(-0.2 - 0.5 * beg, -0.1, 0), elbow_r=-1.2 - 0.4 * beg, arm_l=(-0.2 - 0.5 * beg, 0.1, 0), elbow_l=-1.2 - 0.4 * beg,
                   blink=1.0 if 7.4 < t < 7.46 else 0.0)
    elif t < 11.4:                                # looks at Nia, then down
        chloe.root.rotation_euler = (0, 0, face_dir(CO, NSEAT3))
        chloe.pose(head=(0.3 * ease(seg(t, 10.2, 10.8)), 0, 0), look=(0, -0.1), brows=0.6, brow_tilt=-0.8,
                   mouth='sad', arm_r=(0.0, -0.1, 0), elbow_r=-1.25, arm_l=(0.0, 0.1, 0), elbow_l=-1.25, blink=1.0 if 10.0 < t < 10.06 else 0.0)
    else:                                         # (off camera for the face shot: by the rota board)
        chloe.root.location = (OX + 1.3, -0.2, 0); chloe.root.rotation_euler = (0, 0, face_dir((OX + 1.3, -0.2), NSEAT3))
        chloe.pose(head=(0.3, 0, 0), brows=0.4, brow_tilt=-0.7, mouth='sad')
    # ---------------- PELL (in the office from the start, beside Nia)
    HINGE.rotation_euler = (0, 0, math.radians(100))
    if t < 1.5:
        pell.root.location = AWAY; pell.root.rotation_euler = (0, 0, 0); pell.pose()
    elif t < 11.4:
        pell.root.location = (P2[0], P2[1], 0); pell.root.rotation_euler = (0, 0, pell_rot(t))
        lean = ease(seg(t, 2.9, 3.4)) * (1 - ease(seg(t, 4.8, 5.1)))      # bends toward the monitor
        pell.pose(chest=(0.22 * lean, 0, 0), head=(0.12 + 0.1 * lean, 0, 0), look=(0, -0.02),
                  brows=0.15 + 0.7 * ease(seg(t, 3.5, 3.9)) * (1 - ease(seg(t, 6.3, 6.5))),
                  brow_tilt=(0.55 if (t < 3.4 or t > 6.3) else -0.1),
                  mouth=talk(t, 3.3, 4.7, 6.0) or talk(t, 4.95, 6.3, 6.0) or talk(t, 6.5, 7.8, 6.0) or talk(t, 9.5, 11.0, 6.0) or 'neutral',
                  arm_l=(-0.1, 0.12, 0), elbow_l=-0.3, arm_r=(-0.1, -0.12, 0), elbow_r=-0.25, blink=1.0 if 8.9 < t < 8.96 else 0.0)
    else:
        pell.root.location = (PF[0], PF[1], 0); pell.root.rotation_euler = (0, 0, face_dir(PF, NSEAT3))
        pell.pose(head=(0.1, 0, 0), brows=0.15, brow_tilt=0.4)
    bpy.context.view_layer.update()
    # ---------------- PROPS
    WOPEN.location = AWAY; WCLOSED.location = AWAY
    if t < 1.5:
        hr = wpos(nia.hand['r'])
        KEYS.location = hr + Vector((0.0, -0.02, -0.03)); KEYS.rotation_euler = (0.25, 0, 0.1 * math.sin(7 * t))
    else:
        KEYS.location = AWAY
    if t >= 1.5:                                  # the incident report lies on the desk by the keyboard
        CLIP.location = Vector((OX - 0.55, 1.45, 0.77)); CLIP.rotation_euler = (math.radians(-90), 0, 0.25)
    else:
        CLIP.location = AWAY
    SCR_SEND.location = Vector(AWAY)
    SCR_SAVED.location = Vector(SAVED_AT) if 1.5 <= t < 2.9 else Vector(AWAY)
    SCR_PLAY.location = Vector((MON[0], MON[1] - 0.026, MON[2])) if (t >= 2.9 or t < 1.5) else Vector(AWAY)
    bpy.context.view_layer.update()
    # ---------------- CAMERAS (+ the soft key light that follows the shot on screen)
    nh, ch, ph = wpos(nia.head), wpos(chloe.head), wpos(pell.head)
    if t < 1.5:
        push = eout(seg(t, 0.15, 1.2))
        aimcam(cam_hook, Vector((LX + 0.02 + nz(t, 1) * 0.006, 1.75 - 0.3 * push, 1.3 + nz(t, 2) * 0.006)), nh + Vector((0, 0, 0.0)), 0.0)
        keylight(Vector((LX - 0.5, 1.2, 1.9)), nh, 40)
    elif t < 3.2:
        aimcam(cam_nia, nh + Vector((0.6 + nz(t, 4) * 0.003, 1.08 - 0.08 * ease(seg(t, 1.5, 3.2)), 0.0)), nh + Vector((0, 0, -0.1)), 0.04)
        keylight(nh + Vector((0.5, 0.9, 0.45)), nh, 22)
    elif t < 4.9:                                 # PELL lit by the monitor, from the desk's left end
        aimcam(cam_pell, ph + Vector((-0.38 + nz(t, 5) * 0.003, 1.25 - 0.08 * ease(seg(t, 3.2, 4.9)), -0.08)), ph + Vector((0, 0, -0.1)), 0.04)
        keylight(ph + Vector((-0.3, 0.9, 0.4)), ph, 20)
    elif t < 6.4:                                 # CLEARED: Nia turned to Pell
        f = fwd(R_PELL); side = Vector((-f.y, f.x, 0))
        aimcam(cam_cleared, nh + f * 0.85 - side * (0.6 + nz(t, 6) * 0.003) + Vector((0, 0, -0.03)), nh + Vector((0, 0, -0.08)), 0.04)
        keylight(nh + f * 0.7 - side * 0.5 + Vector((0, 0, 0.45)), nh, 24)
    elif t < 7.9:                                 # TURN: wide from the doorway
        tgt = ph * 0.65 + ch * 0.35 + Vector((0, 0, -0.2))
        aimcam(cam_turn, Vector((OX + 0.35 + nz(t, 7) * 0.004, -1.15 + 0.12 * ease(seg(t, 6.4, 7.9)), 1.7)), tgt, 0.0)
        cam_turn.data.dof.focus_distance = max(0.5, (ph - cam_turn.location).length)
        keylight(Vector((OX - 0.2, -0.6, 2.0)), tgt, 25)
    elif t < 9.4:                                 # CHLOE close, facing Pell
        f = fwd(face_dir(CO, P2)); side = Vector((-f.y, f.x, 0))
        aimcam(cam_chloe, ch + f * 0.95 - side * (0.45 + nz(t, 8) * 0.003) + Vector((0, 0, -0.06)), ch + Vector((0, 0, -0.12)), 0.04)
        keylight(ch + f * 0.9 - side * 0.4 + Vector((0, 0, 0.4)), ch, 26)
    elif t < 11.4:                                # ASK: Pell turned back to Nia
        f = fwd(R_P_NIA); side = Vector((-f.y, f.x, 0))
        aimcam(cam_ask, ph + f * 1.2 + side * (0.5 + nz(t, 9) * 0.003) + Vector((0, 0, -0.05)), ph + Vector((0, 0, -0.13)), 0.04)
        keylight(ph + f * 0.9 + side * 0.4 + Vector((0, 0, 0.45)), ph, 26)
    elif t < 13.6:
        aimcam(cam_face, nh + Vector((-0.46 + nz(t, 9) * 0.003, 1.12 - 0.1 * ease(seg(t, 11.4, 13.6)), -0.03)), nh + Vector((0, 0, -0.07)), 0.05)
        keylight(nh + Vector((-0.5, 0.9, 0.4)), nh, 24)
    else:                                         # CLUE: Chloe's phone on the desk
        tgt = Vector((PHONE[0], PHONE[1], PHONE[2]))
        aimcam(cam_clue, Vector((PHONE[0] - 0.03, PHONE[1] - 0.2, PHONE[2] + 0.3)), tgt, 0.0)
        keylight(Vector((OX + 0.6, 1.0, 1.5)), tgt, 8)


ANIMATED = [cam_hook, cam_nia, cam_pell, cam_cleared, cam_turn, cam_chloe, cam_ask, cam_face, cam_clue, WCLOSED, WOPEN, KEY,
            SCR_SEND, SCR_SAVED, SCR_PLAY, HINGE, CLIP, ch_o, KEYS]
ENERGY = [KEY]
HIDE_KEYED = []
