"""Finders Keepers, Episode 1 (new story) — Blender scene. New set: the Halden College library by day (x = 400):
a long aisle between tall bookcases opening onto a bright reading room (back wall of tall windows, two more on the left
wall), long tables with green lamps, a ceiling camera dome over the reading room (the clue).
Shots (t in seconds, 30 fps):
  0.0-1.5   HOOK    the aisle: Nia walks at the camera with a pink wallet in her hand, looks up into the lens at 0.25 s
  1.5-3.2   SNEER   earlier, at her table, over Nia's shoulder: Chloe leans in ("Is that jacket from the lost and found?")
  3.2-5.0   RENT    across the table: Nia alone, the FINAL NOTICE on the table ("Rent's due Friday. I'm four hundred short.")
  5.0-6.4   DROP    floor level: Chloe walks off, her wallet slips out of her coat pocket onto the floor
  6.4-7.9   OPEN    Nia holds it open: five fictional $100 notes and Chloe's student ID ("Five hundred. Cash.")
  7.9-9.4   SEARCH  down the aisle (long lens): Chloe pats her pockets ("My wallet! Where's my wallet?"), Nia small behind her
  9.4-11.4  TORN    close on Nia, wallet hidden behind her back, eyes darting
  11.4-13.6 FACE    Nia looks up into the lens (peak)
  still @18.4 CLUE  the ceiling camera dome over the reading room, red light on"""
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
    ('hook', 0.0, 0.7, 1), ('hook', 0.7, 1.5, 2), ('sneer', 1.5, 3.2, 2), ('rent', 3.2, 5.0, 2), ('drop', 5.0, 5.7, 1),
    ('drop', 5.7, 6.4, 2), ('open', 6.4, 7.9, 2), ('search', 7.9, 9.4, 2), ('torn', 9.4, 11.4, 2), ('face', 11.4, 11.7, 1),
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
for k in range(5):                                     # five fictional $100 notes fanned out of the right side
    plane_img('woBill', str(TEX / 'bill.png'), 0.15, 0.065, (0.075 + 0.004 * k, -0.006 - 0.001 * k, 0.022 + 0.011 * k),
              rot=(math.pi / 2, 0, -0.18 + 0.06 * (k - 2)), parent=WOPEN, strength=0.55)

cam_hook = camera('cam_hook', 36, 2.2)
cam_sneer = camera('cam_sneer', 36, 2.8)
cam_rent = camera('cam_rent', 40, 2.2)
cam_drop = camera('cam_drop', 22, 2.0)
cam_open = camera('cam_open', 32, 2.4)
cam_search = camera('cam_search', 40, 2.4)
cam_torn = camera('cam_torn', 40, 2.2)
cam_face = camera('cam_face', 42, 2.0)
cam_clue = camera('cam_clue', 30, 4.0)
CAMS = {'hook': cam_hook, 'sneer': cam_sneer, 'rent': cam_rent, 'drop': cam_drop, 'open': cam_open, 'search': cam_search,
        'torn': cam_torn, 'face': cam_face, 'clue': cam_clue}
CHARS = [nia, chloe]


def aimcam(cam, loc, target, dof_off=0.0):
    cam.location = Vector(loc)
    aim(cam, target)
    cam.data.dof.focus_distance = max(0.25, (Vector(target) - cam.location).length - dof_off)


def keylight(loc, target, energy):
    KEY.location = Vector(loc); aim(KEY, target); KEY.data.energy = energy


CSTAND = (LX - 1.85, 3.05)        # Chloe across Nia's table
CX = LX + 0.2                   # Chloe's walk line toward the aisle
NSTAND = (LX - 0.85, 1.6)      # Nia standing where the wallet fell
DROP_T = 5.2                    # the wallet slips out
Y0 = 3.45                       # Chloe walks round behind Nia's table at this y


def chloe_xy(t):
    if t < 3.2:
        return CSTAND[0], CSTAND[1], 0.0, False
    if t < 5.0:
        k = seg(t, 3.2, 5.0)
        return lerp(CSTAND[0], CX, k), lerp(CSTAND[1], Y0, min(1.0, k * 3)), math.pi / 2, True
    y = Y0 - 1.5 * (t - 5.0)
    if y > -1.5:
        return CX, y, 0.0, True
    return CX - 0.1, -1.5, 0.0, False


def state(t):
    # ---------------- NIA
    if t < 1.5:                                   # HOOK: walks down the aisle at the camera, looks up into the lens
        k = eout(seg(t, 0.0, 0.9))
        nia.root.location = (LX, -0.55 - 0.8 * k, 0.012 * abs(math.sin(2 * math.pi * 1.8 * t)) * (1 - k))
        nia.root.rotation_euler = (0, 0, 0)
        wp = walk_pose(t, 1.8, 0.32 * (1 - k))
        up = eout(seg(t, 0.2, 0.45))
        wp.update(arm_r=(-0.8, 0.55, 0), elbow_r=-1.4)
        nia.pose(head=(0.35 - 0.4 * up, 0, 0.1 * (1 - up)), look=(0, -0.2 + 0.24 * up), brows=0.3 + 0.4 * up, brow_tilt=-0.4,
                 mouth='neutral', blink=1.0 if 1.15 < t < 1.21 else 0.0, **wp)
    elif t < 6.4:                                 # SNEER / RENT / (DROP): sitting at her table, facing +Y
        nia.root.location = (NSEAT[0], NSEAT[1], 0); nia.root.rotation_euler = (0, 0, math.pi)
        arms = dict(arm_r=(-0.72, -0.1, 0), elbow_r=-0.8, arm_l=(-0.72, 0.1, 0), elbow_l=-0.8)
        if t < 3.2:                               # looking up at Chloe, hurt
            head = (-0.2, 0, 0.05); look = (0, 0.12); mouth = 'sad'; brows, tilt = 0.3, -0.5
        else:                                     # looks down at the notice, then up as she says it
            lift = ease(seg(t, 3.5, 3.9))
            head = (0.38 - 0.3 * lift, 0, 0); look = (0, -0.2 + 0.15 * lift); mouth = talk(t, 3.28, 4.95, 6.5) or 'sad'
            brows, tilt = 0.4, -0.6
        nia.pose(sit=1.0, head=head, look=look, brows=brows, brow_tilt=tilt, mouth=mouth,
                 blink=1.0 if (2.6 < t < 2.66 or 4.4 < t < 4.46) else 0.0, **arms)
    else:                                         # standing where the wallet fell, facing the aisle (-Y)
        nia.root.location = (NSTAND[0], NSTAND[1], 0); nia.root.rotation_euler = (0, 0, 0)
        if t < 7.9:                               # OPEN: holds it open at her chest, stunned
            nia.pose(head=(0.48, 0, 0), look=(0, -0.25), brows=0.75, brow_tilt=-0.2, mouth=talk(t, 6.55, 7.6, 6.0) or 'open',
                     arm_r=(-0.6, -0.3, 0), elbow_r=-1.0, arm_l=(-0.6, 0.3, 0), elbow_l=-1.0,
                     blink=1.0 if 7.3 < t < 7.36 else 0.0)
        elif t < 11.4:                            # SEARCH (background) / TORN: wallet hidden behind her back, eyes darting
            dart = math.sin(t * 3.3) if t >= 9.4 else 0.0
            nia.pose(head=(0.06, 0, 0.12 * dart), look=(0.16 * (1 if math.sin(t * 2.1) > 0 else -1), 0.0), brows=0.45, brow_tilt=-0.65,
                     mouth='sad', arm_r=(0.42, -0.12, 0), elbow_r=-0.35, arm_l=(0.42, 0.12, 0), elbow_l=-0.35,
                     blink=1.0 if (9.9 < t < 9.96 or 10.9 < t < 10.96) else 0.0)
        else:                                     # FACE: looks up into the lens
            up = eout(seg(t, 11.42, 11.72))
            nia.pose(head=(0.26 - 0.3 * up, 0, 0.08 * (1 - up)), look=(0, -0.15 + 0.18 * up), brows=0.5 + 0.25 * up, brow_tilt=-0.5,
                     mouth='neutral', arm_r=(0.42, -0.12, 0), elbow_r=-0.35, arm_l=(0.42, 0.12, 0), elbow_l=-0.35,
                     blink=1.0 if 12.9 < t < 12.96 else 0.0)
    # ---------------- CHLOE
    if t < 1.5:
        chloe.root.location = AWAY; chloe.pose()
    else:
        x, y, rz, walking = chloe_xy(t)
        chloe.root.location = (x, y, 0.012 * abs(math.sin(2 * math.pi * 1.9 * t)) if walking else 0.0)
        chloe.root.rotation_euler = (0, 0, rz)
        if t < 3.2:                               # SNEER: leans over the table, points at Nia's jacket, smirks, laughs
            lean = ease(seg(t, 1.5, 1.9))
            chloe.pose(chest=(0.16 * lean, 0, 0), head=(0.28, 0, -0.08), look=(0, -0.15), brows=0.2, brow_tilt=0.35,
                       mouth=talk(t, 1.62, 3.0) or 'smirk', arm_r=(-0.75 * lean, -0.08, 0), elbow_r=-0.25,
                       arm_l=(-0.1, 0.35, 0), elbow_l=-1.4, blink=1.0 if 3.5 < t < 3.56 else 0.0)
        elif walking:
            wp = walk_pose(t, 1.9, 0.38)
            chloe.pose(head=(0.0, 0, 0), brows=0.2, mouth='smirk', **wp)
        else:                                     # SEARCH: stops in the aisle, pats her pockets, panicking
            pat = math.sin(t * 9)
            chloe.pose(head=(0.1, 0, 0.3 * math.sin(t * 3.0)), look=(0.1 * math.sin(t * 3.0), -0.05), brows=0.8, brow_tilt=-0.6,
                       mouth=talk(t, 8.0, 9.3) or 'open', arm_r=(0.12 + 0.1 * pat, -0.32, 0), elbow_r=-0.95, arm_l=(0.12 - 0.1 * pat, 0.32, 0),
                       elbow_l=-0.95, blink=1.0 if 8.7 < t < 8.76 else 0.0)
    bpy.context.view_layer.update()
    # ---------------- THE WALLET
    WOPEN.location = AWAY; WCLOSED.location = AWAY
    pocket = chloe.hips.matrix_world @ Vector((0.215, 0.01, -0.02))
    if t < 1.5:                                   # in Nia's right hand
        WCLOSED.location = wpos(nia.hand['r']) + Vector((0, -0.035, -0.06)); WCLOSED.rotation_euler = (0.2, 0, math.radians(80))
    elif t < DROP_T:                              # in Chloe's coat pocket, sticking out
        WCLOSED.location = pocket; WCLOSED.rotation_euler = (0, 0, chloe.root.rotation_euler.z + math.pi / 2)
    elif t < 6.4:                                 # slips out and lands flat on the floor, a little bounce
        p0 = chloe.hips.matrix_world @ Vector((0.215, 0.01, -0.02)) if t < DROP_T else None
        land = Vector((CX + 0.22, Y0 - 1.5 * (DROP_T - 5.0) + 0.05, 0.012))
        top = Vector((CX + 0.215, Y0 - 1.5 * (DROP_T - 5.0), 0.9))
        k = ein(seg(t, DROP_T, DROP_T + 0.38))
        pos = top.lerp(land, k)
        if t > DROP_T + 0.38:
            pos.z = 0.012 + 0.03 * abs(math.sin((t - DROP_T - 0.38) * 14)) * math.exp(-(t - DROP_T - 0.38) * 9)
        WCLOSED.location = pos
        WCLOSED.rotation_euler = (math.radians(-90) * eout(seg(t, DROP_T, DROP_T + 0.38)), 0.4 * k, math.pi / 2 + 0.5 * k)
    elif t < 7.9:                                 # open in Nia's hands, tilted up toward her
        WOPEN.location = (wpos(nia.hand['l']) + wpos(nia.hand['r'])) / 2 + Vector((0, -0.04, 0.03))
        WOPEN.rotation_euler = (math.radians(-55), 0, 0)
    bpy.context.view_layer.update()
    # ---------------- CAMERAS (+ the soft key light that follows the shot on screen)
    nh, ch = wpos(nia.head), wpos(chloe.head)
    if t < 1.5:
        push = eout(seg(t, 0.15, 1.2))
        aimcam(cam_hook, Vector((LX + 0.06 + nz(t, 1) * 0.006, -3.25 + 0.3 * push, 1.3 + nz(t, 2) * 0.006)), nh + Vector((0, 0, 0.03)), 0.0)
        keylight(Vector((LX + 0.5, -2.4, 1.9)), nh, 40)
    elif t < 3.2:
        aimcam(cam_sneer, nh + Vector((0.3 + nz(t, 3) * 0.004, -0.3, 0.06)), ch + Vector((0.08, 0, -0.2)), 0.02)
        keylight(nh + Vector((0.6, -0.4, 0.6)), ch, 35)
    elif t < 5.0:
        aimcam(cam_rent, Vector((NSEAT[0] + 0.45 + nz(t, 4) * 0.004, 2.75 - 0.12 * ease(seg(t, 3.2, 5.0)), 1.12)), nh + Vector((0, 0, -0.08)), 0.03)
        keylight(Vector((NSEAT[0] + 0.5, 2.9, 1.6)), nh, 30)
    elif t < 6.4:
        aimcam(cam_drop, Vector((CX + 0.8 + nz(t, 5) * 0.003, 2.1, 0.12)), Vector((CX + 0.05, 3.35, 0.42)))
        cam_drop.data.dof.focus_distance = max(0.4, (Vector((CX + 0.22, Y0 - 0.25, 0.05)) - cam_drop.location).length)
        keylight(Vector((CX - 0.4, 1.0, 0.9)), Vector((CX + 0.2, 2.2, 0.2)), 30)
    elif t < 7.9:
        wl = WOPEN.location
        aimcam(cam_open, Vector((NSTAND[0] + 0.12 + nz(t, 6) * 0.004, NSTAND[1] - 1.15 + 0.12 * ease(seg(t, 6.4, 7.9)), nh.z - 0.02)),
               (Vector(wl) * 0.55 + nh * 0.45))
        cam_open.data.dof.focus_distance = max(0.4, (nh - cam_open.location).length - 0.1)
        keylight(Vector((NSTAND[0] + 0.5, NSTAND[1] - 1.1, 1.7)), nh, 30)
    elif t < 9.4:
        aimcam(cam_search, Vector((LX + 0.3 + nz(t, 7) * 0.004, -3.85 + 0.15 * ease(seg(t, 7.9, 9.4)), 1.5)), ch * 0.48 + nh * 0.52 + Vector((0, 0, -0.1)))
        cam_search.data.dof.focus_distance = max(0.5, (ch - cam_search.location).length)
        keylight(Vector((LX + 0.4, -3.0, 2.0)), ch, 40)
    elif t < 11.4:
        aimcam(cam_torn, nh + Vector((0.3 + nz(t, 8) * 0.004, -1.1 + 0.18 * ease(seg(t, 9.4, 11.4)), -0.06)), nh + Vector((0.02, 0, -0.06)), 0.03)
        keylight(nh + Vector((0.7, -1.0, 0.5)), nh, 30)
    elif t < 13.6:
        aimcam(cam_face, nh + Vector((0.06 + nz(t, 9) * 0.003, -0.92 + 0.1 * ease(seg(t, 11.4, 13.6)), -0.04)), nh + Vector((0, 0, -0.04)), 0.05)
        keylight(nh + Vector((0.5, -0.9, 0.4)), nh, 30)
    else:
        aimcam(cam_clue, Vector((DOME[0] - 0.55, DOME[1] - 1.1, 2.35)), Vector((DOME[0], DOME[1], DOME[2] - 0.06)))
        keylight(Vector((DOME[0] - 0.6, DOME[1] - 0.8, 2.6)), Vector(DOME), 10)


ANIMATED = [cam_hook, cam_sneer, cam_rent, cam_drop, cam_open, cam_search, cam_torn, cam_face, cam_clue, WCLOSED, WOPEN, KEY]
ENERGY = [KEY]
HIDE_KEYED = []
