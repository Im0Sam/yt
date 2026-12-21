"""Answer Key, Episode 2 (ak01 tied 0-0, tie-break B: TAKE A PHOTO) - Blender scene. Sets: the Halden library by day (x = 400,
ak01) for the photo, and a NEW set: Lecture Hall 2 by day (x = 460): a big results screen on the front wall, tall windows on the
left, a central aisle between long tables, a door at the back. New character: Prof. Marsh.
Shots (t in seconds, 30 fps):
  0.0-1.5   HOOK    Zara alone walks up the lecture-hall aisle at the camera with her 100% exam, looks into the lens at 0.25 s
  1.5-3.0   PHOTO   library table: she photographs the open ANSWER KEY folder, flash at 2.3 s ("One photo. Just this once.")
  3.0-4.7   SCORE   over Zara's shoulder: Marsh hands her the 100% ("Perfect score, Zara. Your scholarship is safe.")
  4.7-6.3   LEAK    Marsh before the results screen, red folder raised ("But someone leaked my answers."); clue: JULES 50/50
  6.3-7.9   FIRED   Marsh points at Owen ("You lost the folder, Owen. You're fired.")
  7.9-9.4   PLEA    close on Owen ("Please. I have a little girl at home.")
  9.4-11.4  WHISPER Zara and Jules at their table ("Say nothing. He takes the blame.")
  11.4-13.6 FACE    Zara looks into the lens; Owen carries his box out of the hall behind her (peak)
  still @18.4 CLUE  the results screen: ZARA 50/50, JULES 50/50"""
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
    ('hook', 0.0, 0.7, 1), ('hook', 0.7, 1.5, 2), ('photo', 1.5, 3.0, 2), ('score', 3.0, 4.7, 2), ('leak', 4.7, 6.3, 2),
    ('fired', 6.3, 6.7, 1), ('fired', 6.7, 7.9, 2), ('plea', 7.9, 9.4, 2), ('whisper', 9.4, 11.4, 2), ('face', 11.4, 11.7, 1),
    ('face', 11.7, 13.6, 2)]
STILLS = [('clue', 18.4)]

ZARA = dict(skin=(0.48, 0.28, 0.17), hair='short', hair_col=(0.025, 0.02, 0.018), top=(0.08, 0.42, 0.45), top_kind='hoodie',
            pants=(0.55, 0.56, 0.6), shoes=(0.75, 0.1, 0.1), height=0.97, width=0.9, seed=41, eye_col=(0.12, 0.06, 0.03))
JULES = dict(skin='light', hair='buzz', hair_col=(0.22, 0.13, 0.07), top=(0.3, 0.35, 0.18), top_kind='jacket',
             pants=(0.05, 0.05, 0.06), shoes=(0.92, 0.92, 0.9), height=1.03, width=1.0, seed=42, eye_col=(0.2, 0.35, 0.2))
OWEN = dict(skin='pale', hair='short', hair_col=(0.55, 0.22, 0.08), top=(0.45, 0.1, 0.15), top_kind='sweater',
            pants=(0.6, 0.52, 0.38), shoes=(0.25, 0.15, 0.08), height=1.04, width=0.98, seed=43, eye_col=(0.2, 0.3, 0.15))
AWAY = (400, -60, 0)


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
LX = 400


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


# =========================================================================================== LECTURE HALL 2 (x = 460), day
RX = 460
box('r_floor', (9.4, 11.4, 0.1), (RX, 0, -0.05), mat('rFloor', (0.3, 0.34, 0.4), 0.55, coat=0.15))
box('r_aisle', (1.05, 11.0, 0.006), (RX, 0, 0.003), mat('rAisle', (0.42, 0.12, 0.12), 0.9))                 # a red aisle runner
box('r_ceil', (9.4, 11.4, 0.1), (RX, 0, 3.65), mat('rCeil', (0.88, 0.87, 0.84), 0.9))
rwM = mat('rWall', (0.85, 0.8, 0.68), 0.85); rtM = mat('rTrim', (0.34, 0.22, 0.13), 0.45, coat=0.3)
FW, BK, LW = 5.0, -5.0, RX - 4.5
box('r_front', (9.4, 0.2, 3.7), (RX, FW + 0.1, 1.85), rwM)
box('r_frontPanel', (9.2, 0.04, 1.05), (RX, FW - 0.02, 0.52), rtM)                                           # wood wainscot
box('r_back', (9.4, 0.2, 3.7), (RX, BK - 0.1, 1.85), rwM)
box('r_backPanel', (9.2, 0.04, 1.05), (RX, BK + 0.02, 0.52), rtM)
box('r_left', (0.2, 11.4, 3.7), (LW - 0.1, 0, 1.85), rwM)
box('r_right', (0.2, 11.4, 3.7), (RX + 4.6, 0, 1.85), rwM)
for wy in (-2.6, 0.2, 3.0):
    plane_img('r_win', str(TEX / 'window.png'), 1.4, 2.3, (LW + 0.012, wy, 1.85), rot=(math.pi / 2, 0, math.pi / 2), strength=2.0)
    box('r_winBar', (0.05, 0.05, 2.3), (LW + 0.03, wy, 1.85), rtM)
    box('r_winH', (0.05, 1.4, 0.05), (LW + 0.03, wy, 2.3), rtM)
    box('r_winF', (0.01, 1.56, 2.46), (LW + 0.004, wy, 1.85), rtM)
SCR = (RX - 0.3, FW - 0.07, 2.15)                                                                            # the results screen (the clue)
box('r_scrF', (2.08, 0.05, 2.08), (SCR[0], FW - 0.03, SCR[2]), mat('scrF', (0.03, 0.03, 0.035), 0.4), bevel=0.01)
plane_img('r_scr', str(TEX / 'results.png'), 1.96, 1.96, SCR, strength=0.95)
plane_img('r_sign', str(TEX / 'hallsign.png'), 0.9, 0.225, (RX + 0.0, BK + 0.03, 2.5), rot=(math.pi / 2, 0, math.pi), strength=0.9, emit=False)
box('r_door', (0.95, 0.05, 2.1), (RX, BK + 0.04, 1.05), mat('rDoor', (0.5, 0.3, 0.16), 0.4, coat=0.3), bevel=0.01)
box('r_doorWin', (0.3, 0.02, 0.6), (RX + 0.15, BK + 0.075, 1.5), emissive('rDoorW', (0.9, 0.95, 1.0), 1.6))
box('r_lect', (0.6, 0.45, 1.05), (RX + 1.75, 3.9, 0.53), rtM, bevel=0.02)                                     # lectern
box('r_lectT', (0.7, 0.55, 0.05), (RX + 1.75, 3.88, 1.08), rtM, bevel=0.01, rot=(0.25, 0, 0))
rtabM = mat('rTab', (0.62, 0.44, 0.27), 0.35, coat=0.4)
rchM = mat('rCh', (0.1, 0.22, 0.38), 0.5, coat=0.2)
ROWS = (1.2, -0.7, -2.6)
SEATX = (-1.0, -1.72, -2.44, 1.0, 1.72, 2.44)
for ry in ROWS:
    for sx in (-1, 1):
        box('r_tab', (2.4, 0.5, 0.05), (RX + sx * 1.75, ry, 0.74), rtabM, bevel=0.01)
        box('r_tabF', (2.3, 0.03, 0.5), (RX + sx * 1.75, ry + 0.2, 0.47), rtM)
        for ex in (0.62, 2.88):
            box('r_tabL', (0.05, 0.45, 0.72), (RX + sx * ex, ry, 0.36), rtM)
    for sx in SEATX:
        box('r_seat', (0.42, 0.4, 0.05), (RX + sx, ry - 0.58, 0.45), rchM, bevel=0.015)
        box('r_sback', (0.42, 0.04, 0.3), (RX + sx, ry - 0.8, 0.72), rchM, bevel=0.015)
        cyl('r_sleg', 0.025, 0.44, (RX + sx, ry - 0.58, 0.22), mat('rLeg', (0.5, 0.5, 0.52), 0.3, metal=0.9))
for px in (-2.2, 2.2):
    for py in (-3.2, 0.0, 3.0):
        box('r_panel', (1.2, 0.5, 0.02), (RX + px, py, 3.59), emissive('rPanelE', (1.0, 0.98, 0.94), 3.0))
        light('r_pl', 'AREA', 58, (RX + px, py, 3.5), (1.0, 0.97, 0.92), size=1.2)
light('r_sun', 'AREA', 230, (LW + 0.4, 0.4, 1.9), (1.0, 0.97, 0.91), size=6.5, rot=(0, math.radians(-90), 0))
light('r_fill', 'AREA', 45, (RX + 4.2, 0.4, 2.2), (0.9, 0.95, 1.0), size=5.0, rot=(0, math.radians(90), 0))


# ---------------- people
zara = Char('zara', **ZARA)
hairZ = bpy.data.materials['zara_hair']
_p = hairZ.node_tree.nodes['Principled BSDF']; _p.inputs['Sheen Weight'].default_value = 0.08; _p.inputs['Roughness'].default_value = 0.6
sphere('zaraBun', 0.05, (0, 0.105, 0.105), hairZ, scale=(1.0, 0.9, 0.9), parent=zara.head)            # high ponytail
capsule('zaraTail', 0.042, 0.2, hairZ, parent=zara.head, loc=(0, 0.14, 0.1), r2=0.018, rot=(0.45, 0, 0))
cyl('zaraTie', 0.032, 0.025, (0, 0.125, 0.105), mat('tieRed', (0.8, 0.1, 0.12), 0.5), rot=(0.9, 0, 0), parent=zara.head)
goldM = mat('gold', (0.9, 0.7, 0.3), 0.2, metal=1.0)
for sx in (-1, 1):                                                                       # long side locks so the cap reads as hair
    box('zaraSide', (0.03, 0.075, 0.2), (sx * 0.118, 0.025, -0.07), hairZ, bevel=0.014, subsurf=1, parent=zara.head)
for i in range(4):                                                                       # a side-swept fringe
    sphere('zaraFringe', 0.048, (-0.06 + i * 0.03, -0.084 + 0.004 * i, 0.09 - 0.012 * i), hairZ, scale=(1.25, 0.7, 0.55), rot=(0.5, 0.0, -0.3), parent=zara.head)
for sx in (-1, 1):
    sphere('zaraStud', 0.009, (sx * 0.115, -0.005, -0.045), goldM, parent=zara.head)
jules = Char('jules', **JULES)
owen = Char('owen', **OWEN)
box('owenCollar', (0.2, 0.1, 0.05), (0, -0.04, 0.55), mat('collarW', (0.92, 0.92, 0.9), 0.6), bevel=0.02, parent=owen.chest)



# Prof. Marsh: sixties, bald, white beard and moustache, round brass glasses, brown tweed jacket, white shirt, mustard bow tie
marsh = Char('marsh', skin=(0.3, 0.17, 0.1), hair='none', hair_col=(0.42, 0.41, 0.4), top=(0.3, 0.19, 0.1), top_kind='jacket',
             pants=(0.2, 0.2, 0.22), shoes=(0.08, 0.05, 0.03), height=1.05, width=1.08, seed=51, eye_col=(0.1, 0.06, 0.03))
beardM = bpy.data.materials['marsh_hair']
for i in range(17):                                                                      # a jaw beard, ear to ear, clear of the mouth
    a = math.radians(-172 + i * 164 / 16); low = math.sin(-a)
    for r in range(2):
        sphere('marshBeard', 0.026, (0.1 * math.cos(a) * (1 - 0.12 * r), 0.0 + 0.094 * math.sin(a), -0.045 - 0.062 * low - 0.026 * r), beardM,
               parent=marsh.head, seg=(10, 7))
for sx in (-1, 1):
    sphere('marshMo', 0.02, (sx * 0.02, -0.113, -0.046), beardM, scale=(1.35, 0.6, 0.55), rot=(0, sx * 0.25, 0), parent=marsh.head)
    cu = bpy.data.curves.new('glass', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = 0.0028
    sp = cu.splines.new('NURBS'); sp.points.add(11)
    for i in range(12):
        a = i * math.pi / 6; sp.points[i].co = (0.034 * math.cos(a), 0, 0.034 * math.sin(a), 1)
    sp.use_cyclic_u = True
    g = link(bpy.data.objects.new('marshGlass', cu)); cu.materials.append(goldM); g.parent = marsh.head; g.location = (sx * 0.043, -0.127, 0.012)
    box('marshArm', (0.003, 0.12, 0.004), (sx * 0.104, -0.065, 0.016), goldM, parent=marsh.head, rot=(0, 0, -sx * 0.28))
box('marshBr', (0.02, 0.003, 0.004), (0, -0.129, 0.018), goldM, parent=marsh.head)
box('marshShirt', (0.13, 0.03, 0.26), (0, -0.112, 0.42), mat('shirtW', (0.9, 0.9, 0.88), 0.7), bevel=0.02, parent=marsh.chest)
bowM = mat('bowM', (0.8, 0.5, 0.08), 0.5)
for sx in (-1, 1):
    sphere('marshBow', 0.03, (sx * 0.034, -0.135, 0.535), bowM, scale=(1.2, 0.5, 0.85), parent=marsh.chest)
sphere('marshBowK', 0.014, (0, -0.145, 0.535), bowM, parent=marsh.chest)

# students in the other seats (extras): (seat x, row, look)
EXTRAS = []
for i, (sx, ry, kw) in enumerate((
        (1.0, 0, dict(skin='tan', hair='short', hair_col=(0.03, 0.02, 0.02), top=(0.75, 0.55, 0.15), top_kind='hoodie')),
        (1.72, 0, dict(skin='pale', hair='curly', hair_col=(0.3, 0.12, 0.04), top=(0.2, 0.3, 0.55), top_kind='sweater')),
        (-2.44, 0, dict(skin='light', hair='short', hair_col=(0.12, 0.07, 0.04), top=(0.55, 0.2, 0.3), top_kind='hoodie')),
        (1.0, 1, dict(skin=(0.27, 0.15, 0.09), hair='buzz', top=(0.15, 0.4, 0.25), top_kind='jacket')),
        (-2.44, 1, dict(skin='light', hair='curly', hair_col=(0.45, 0.3, 0.12), top=(0.8, 0.8, 0.76), top_kind='sweater')),
        (2.44, 1, dict(skin='brown', hair='short', top=(0.4, 0.25, 0.5), top_kind='hoodie')))):
    ex = Char(f'ex{i}', pants=(0.12, 0.14, 0.2), width=0.93, height=0.98, seed=60 + i, **kw)
    ex.home = (RX + sx, ROWS[ry] - 0.56, 0); ex.root.location = ex.home; ex.root.rotation_euler = (0, 0, math.pi)
    ex.pose(sit=1.0, head=(0.02, 0, 0.25 - 0.1 * i), arm_l=(-0.7, 0.1, 0), arm_r=(-0.7, -0.1, 0), elbow_l=-0.8, elbow_r=-0.8, brows=0.5)
    EXTRAS.append(ex)


def add_smile(ch):
    cu = bpy.data.curves.new(ch.name + '_m_smile', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = 0.0034; cu.bevel_resolution = 2
    sp = cu.splines.new('BEZIER'); sp.bezier_points.add(2)
    for i, (x, z) in enumerate(((-0.032, 0.009), (0, -0.007), (0.032, 0.009))):
        bp = sp.bezier_points[i]; bp.co = (x, 0, z); bp.handle_left_type = bp.handle_right_type = 'AUTO'
    o = link(bpy.data.objects.new(ch.name + '_mouth_smile', cu)); cu.materials.append(bpy.data.materials[ch.name + '_lip'])
    o.parent = ch.head; o.location = (0, -0.112, -0.068)
    o.scale = (0.0001, 0.0001, 0.0001)
    ch.mouths['smile'] = o


for _c in (zara, jules, owen, marsh):
    add_smile(_c)

# ---------------- props
redM = mat('folderRed', (0.7, 0.05, 0.06), 0.4, coat=0.4)


def folder(name, parent=None):
    o = empty(name)
    if parent: o.parent = parent
    box(name + 'B', (0.23, 0.016, 0.31), (0, 0, 0), redM, bevel=0.004, parent=o)
    plane_img(name + 'L', str(TEX / 'folder.png'), 0.19, 0.247, (0, -0.0095, 0.0), strength=0.55, parent=o)
    return o


FCLOSED = folder('folderC')
FOPEN = empty('folderO')                                          # open: inside cover left, answer sheet right
box('foL', (0.22, 0.008, 0.3), (-0.115, 0.004, 0), redM, bevel=0.003, parent=FOPEN, rot=(0, 0, 0.2))
box('foR', (0.22, 0.008, 0.3), (0.115, 0.004, 0), redM, bevel=0.003, parent=FOPEN, rot=(0, 0, -0.2))
plane_img('foKey', str(TEX / 'key.png'), 0.2, 0.26, (0.113, -0.002, 0.0), rot=(math.pi / 2, 0, -0.2), parent=FOPEN, strength=0.6)
paperM = mat('paper', (0.92, 0.91, 0.88), 0.8)
STACK = empty('stack')                                            # Owen's stack of exam papers
box('stP', (0.32, 0.24, 0.13), (0, 0, 0), paperM, bevel=0.005, parent=STACK)
for k in range(5):
    box('stLine', (0.322, 0.242, 0.003), (0, 0, -0.05 + 0.025 * k), mat('paperL', (0.78, 0.77, 0.74), 0.8), parent=STACK)
box('stManila', (0.3, 0.23, 0.012), (0.0, 0.0, 0.072), mat('manila', (0.85, 0.7, 0.45), 0.7), bevel=0.003, parent=STACK)
# Zara's things on the table: the scholarship letter, a pencil, a textbook
# (ak01's scholarship letter is replaced by the open folder on the table)
if False: plane_img('letter', str(TEX / 'letter.png'), 0.2, 0.26, (NSEAT[0] + 0.05, 2.12, 0.782), rot=(0, 0, math.pi + 0.12), strength=0.5, emit=True)
box('book1', (0.2, 0.28, 0.05), (NSEAT[0] - 0.4, 2.3, 0.805), mat('bookG', (0.1, 0.35, 0.2), 0.6), bevel=0.004)
# Jules's bag on the table beside her: a second red ANSWER KEY folder sticks out of it (the clue)
BAGP = (NSEAT[0] + 0.42, 2.05)
bagM = mat('bagM', (0.07, 0.075, 0.085), 0.7, bump=0.2, bump_scale=90)
box('bag', (0.3, 0.15, 0.32), (BAGP[0], BAGP[1], 0.78 + 0.16), bagM, bevel=0.035, subsurf=1)
box('bagPocket', (0.22, 0.03, 0.12), (BAGP[0], BAGP[1] + 0.08, 0.78 + 0.1), bagM, bevel=0.015)
cyl('bagStrap', 0.012, 0.3, (BAGP[0], BAGP[1], 0.78 + 0.33), bagM, rot=(0, math.pi / 2, 0))
FBAG = folder('folderBag')
FBAG.location = (BAGP[0] - 0.02, BAGP[1] + 0.01, 0.78 + 0.27); FBAG.rotation_euler = (0.08, 0, math.pi - 0.08)
plane_img('jtag', str(TEX / 'jtag.png'), 0.09, 0.045, (BAGP[0] + 0.1, BAGP[1] + 0.098, 0.78 + 0.2), rot=(math.pi / 2, 0, math.pi + 0.15),
          strength=0.45)

PAPER = empty('paper100')                                          # Zara's exam: 100% in huge red type
box('p100B', (0.25, 0.006, 0.325), (0, 0, 0), paperM, parent=PAPER)
plane_img('p100', str(TEX / 'paper100.png'), 0.25, 0.325, (0, -0.0045, 0), strength=0.62, parent=PAPER)
PHONE = empty('phone')                                            # its back faces the camera, lens dot + flash
box('phB', (0.078, 0.01, 0.158), (0, 0, 0), mat('phM', (0.75, 0.12, 0.4), 0.25, coat=0.8), bevel=0.004, parent=PHONE)
box('phC', (0.032, 0.006, 0.04), (0.016, 0.007, 0.052), mat('phC', (0.02, 0.02, 0.025), 0.2, coat=1.0), bevel=0.004, parent=PHONE)
sphere('phL', 0.0065, (0.016, 0.011, 0.06), emissive('phLE', (1, 1, 0.95), 9.0), parent=PHONE)
FLASH = light('flash', 'POINT', 0.0, AWAY, (1.0, 0.98, 0.95), size=0.03)
CARTON = empty('carton')                                          # Owen's things in a cardboard box
cbM = mat('cbM', (0.6, 0.42, 0.24), 0.85)
box('cbB', (0.4, 0.3, 0.26), (0, 0, 0), cbM, bevel=0.006, parent=CARTON)
box('cbP', (0.1, 0.1, 0.16), (0.08, 0.02, 0.18), mat('plantP', (0.12, 0.42, 0.14), 0.7), bevel=0.04, subsurf=1, parent=CARTON)
box('cbF', (0.16, 0.02, 0.2), (-0.09, 0.0, 0.16), mat('frameM', (0.85, 0.65, 0.25), 0.4), bevel=0.004, parent=CARTON)

CAMS = {n: camera('cam_' + n, l, fs) for n, l, fs in (('hook', 36, 2.2), ('photo', 28, 2.6), ('score', 34, 2.8), ('leak', 27, 3.2),
        ('fired', 27, 3.2), ('plea', 40, 2.2), ('whisper', 28, 2.8), ('face', 30, 2.6), ('clue', 30, 5.6))}
CHARS = [zara, jules, owen, marsh]


def aimcam(cam, loc, target, dof_off=0.0):
    cam.location = Vector(loc)
    aim(cam, target)
    cam.data.dof.focus_distance = max(0.25, (Vector(target) - cam.location).length - dof_off)


def keylight(loc, target, energy):
    KEY.location = Vector(loc); aim(KEY, target); KEY.data.energy = energy


HOLD = dict(arm_l=(-0.95, 0.18, 0), elbow_l=-0.95, arm_r=(-0.95, -0.18, 0), elbow_r=-0.95)
ZS = (RX - 1.0, ROWS[0] - 0.56)      # Zara's seat (front row, by the aisle)
JS = (RX - 1.52, ROWS[0] - 0.56)     # Jules beside her
TYPE = dict(arm_l=(-0.72, 0.1, 0), elbow_l=-0.8, arm_r=(-0.72, -0.1, 0), elbow_r=-0.8)


def put(ch, x, y, rz=0.0, z=0.0):
    ch.root.location = (x, y, z); ch.root.rotation_euler = (0, 0, rz)


def state(t):
    hall = t >= 3.0
    for ex in EXTRAS:
        ex.root.location = ex.home if 3.0 <= t < 13.6 else AWAY
    # ---------------- ZARA
    if t < 1.5:                                   # HOOK: up the aisle at the camera, the 100% paper in her right hand
        k = eout(seg(t, 0.0, 0.9))
        put(zara, RX, 1.75 - 0.8 * k, 0, 0.012 * abs(math.sin(2 * math.pi * 1.8 * t)) * (1 - k))
        wp = walk_pose(t, 1.8, 0.32 * (1 - k)); lift = ease(seg(t, 0.05, 0.5))
        wp.update(arm_r=(-0.25 - 0.62 * lift, -0.35 * lift, 0), elbow_r=-0.3 - 0.8 * lift)
        up = eout(seg(t, 0.2, 0.45))
        zara.pose(head=(0.35 - 0.4 * up, 0, 0.1 * (1 - up)), look=(0, -0.2 + 0.24 * up), brows=0.3 + 0.4 * up, brow_tilt=-0.65,
                  mouth='sad', blink=1.0 if 1.15 < t < 1.21 else 0.0, **wp)
    elif t < 3.0:                                 # PHOTO: at the library table, phone raised over the open folder
        put(zara, NSEAT[0], NSEAT[1], math.pi)
        r = ease(seg(t, 1.5, 1.8))
        zara.pose(sit=1.0, head=(0.3, 0, 0), look=(0.12 * math.sin(t * 9) if t < 2.1 else 0, -0.15), brows=0.6, brow_tilt=-0.65,
                  mouth=talk(t, 1.6, 2.9, 6.5) or 'sad', blink=1.0 if 2.36 < t < 2.44 else 0.0,
                  arm_r=(-0.72, -0.1, 0), elbow_r=-0.8, arm_l=(-0.72 - 0.25 * r, 0.25, 0), elbow_l=-0.9 - 0.35 * r)
    else:                                         # seated in the front row, facing the screen (+Y)
        put(zara, ZS[0], ZS[1], math.pi)
        if t < 4.7:
            zara.pose(sit=1.0, head=(-0.1, 0, 0), look=(0, 0.05), brows=0.6, brow_tilt=-0.2, mouth='open', **TYPE)
        elif t < 9.4:
            zara.pose(sit=1.0, head=(0, 0, 0), look=(0, 0), brows=0.6, brow_tilt=-0.6, mouth='sad', **TYPE)
        elif t < 11.4:                            # WHISPER: listens, eyes going to Jules, then down
            g = ease(seg(t, 9.6, 9.9)) * (1 - ease(seg(t, 10.8, 11.1)))
            zara.pose(sit=1.0, head=(0.08 + 0.14 * (1 - g), 0, 0.2 * g), look=(0.3 * g, -0.12 * (1 - g)), brows=0.6, brow_tilt=-0.75,
                      mouth='sad', blink=1.0 if (10.35 < t < 10.41 or 11.1 < t < 11.16) else 0.0, **TYPE)
        else:                                     # FACE: looks up into the lens
            up = eout(seg(t, 11.42, 11.72))
            zara.pose(sit=1.0, head=(0.28 - 0.32 * up, 0, 0.1 * (1 - up)), look=(0.02, -0.15 + 0.18 * up), brows=0.5 + 0.25 * up,
                      brow_tilt=-0.65, mouth='sad', blink=1.0 if 12.9 < t < 12.96 else 0.0, **TYPE)
    # ---------------- JULES (beside her)
    if hall and t < 13.6:
        put(jules, JS[0], JS[1], math.pi)
        if 9.4 <= t < 11.4:
            lean = ease(seg(t, 9.4, 9.8))
            jules.pose(sit=1.0, chest=(0.12 * lean, 0.1 * lean, 0), head=(0.04, 0, -0.45 * lean), look=(-0.18 * lean, 0), brows=0.5, brow_tilt=0.0,
                       mouth='open' if talk(t, 9.55, 10.95) == 'open' else 'smirk', blink=1.0 if 10.7 < t < 10.76 else 0.0, **TYPE)
        else:
            jules.pose(sit=1.0, brows=0.2, mouth='smirk', head=(0, 0, 0.1), **TYPE)
    else:
        jules.root.location = AWAY; jules.pose()
    # ---------------- PROF. MARSH
    if 3.0 <= t < 4.7:                            # SCORE: leans over her table with the paper
        put(marsh, ZS[0] + 0.05, 1.95, 0)
        g = eout(seg(t, 3.0, 3.35))
        marsh.pose(chest=(0.16, 0, 0), head=(0.12, 0, 0.0), look=(0, -0.12), brows=0.75, brow_tilt=-0.1, mouth=talk(t, 3.1, 4.65) or 'smile',
                   arm_r=(-0.6 - 0.55 * g, -0.42, 0), elbow_r=-0.55, blink=1.0 if 4.0 < t < 4.06 else 0.0)
    elif 4.7 <= t < 6.3:                          # LEAK: before the screen, folder raised
        put(marsh, RX + 0.12, 3.45, -0.05)
        up = eout(seg(t, 4.75, 5.05))
        marsh.pose(head=(0.04, 0, 0.18 * math.sin((t - 4.7) * 2.2)), look=(0, 0), brows=-0.2, brow_tilt=0.7, mouth=talk(t, 4.8, 6.1) or 'sad',
                   arm_r=(-0.35 - 0.75 * up, -0.05, 0), elbow_r=-0.4 - 1.05 * up, blink=1.0 if 5.6 < t < 5.66 else 0.0)
    elif 6.3 <= t < 7.9:                          # FIRED: points at Owen
        put(marsh, RX - 0.47, 3.4, 1.1)
        p = eout(seg(t, 6.35, 6.6))
        marsh.pose(chest=(0.05 * p, 0, 0), head=(0.05, 0, -0.25), look=(0, 0), brows=-0.3, brow_tilt=0.85, mouth=talk(t, 6.4, 7.8) or 'sad',
                   arm_r=(-0.2 - 1.2 * p, 0.0, 0), elbow_r=-0.9 + 0.75 * p, blink=1.0 if 7.3 < t < 7.36 else 0.0)
    elif 9.4 <= t < 13.6:
        put(marsh, RX + 1.75, 4.3, 0); marsh.pose(brows=-0.2, brow_tilt=0.5, mouth='sad')
    else:
        marsh.root.location = AWAY; marsh.pose()
    # ---------------- OWEN
    if 4.7 <= t < 7.9:                            # beside the screen, shocked
        put(owen, RX + (1.15 if t < 6.3 else 0.5), 3.5, -0.75)
        s = eout(seg(t, 6.45, 6.7))
        owen.pose(chest=(-0.08 * s, 0, 0), head=(-0.04 * s, 0, 0.1), look=(0.05, 0), brows=0.4 + 0.6 * s, brow_tilt=-0.75, mouth='open' if s > 0.3 else 'neutral',
                  arm_l=(-0.35 * s, 0.15, 0), arm_r=(-0.35 * s, -0.15, 0), elbow_l=-0.3 - 0.9 * s, elbow_r=-0.3 - 0.9 * s)
    elif 7.9 <= t < 9.4:                          # PLEA: hands clasped
        put(owen, RX + 0.42, 3.5, -0.55)
        owen.pose(chest=(0.06, 0, 0), head=(0.06, 0, 0.12 + 0.04 * math.sin(t * 5)), look=(0, 0.02), brows=0.8, brow_tilt=-1.0,
                  mouth='open' if talk(t, 8.0, 9.3, 6.0) == 'open' else 'sad', arm_l=(-0.7, 0, 0.36), arm_r=(-0.7, 0, -0.36), elbow_l=-1.25, elbow_r=-1.25,
                  blink=1.0 if 8.6 < t < 8.68 else 0.0)
    elif 11.4 <= t < 13.6:                        # FACE: walks out down the aisle behind her with his box
        put(owen, RX - 0.05, -0.9 - 0.95 * (t - 11.4), 0, 0.012 * abs(math.sin(2 * math.pi * 1.5 * t)))
        wp = walk_pose(t, 1.5, 0.3); wp.update(HOLD); owen.pose(head=(0.35, 0, 0), brow_tilt=-0.8, mouth='sad', **wp)
    else:
        owen.root.location = AWAY; owen.pose()
    bpy.context.view_layer.update()
    # ---------------- PROPS
    for o in (FOPEN, FCLOSED, STACK, PAPER, PHONE, CARTON, FLASH): o.location = AWAY
    FLASH.data.energy = 0.0
    if t < 1.5:
        hr = wpos(zara.hand['r'])
        PAPER.location = hr + Vector((-0.135, -0.03, -0.07)); PAPER.rotation_euler = (-0.2, 0, -0.08 + 0.05 * math.sin(7 * t))
    elif t < 3.0:
        FOPEN.location = (NSEAT[0], 2.12, 0.8); FOPEN.rotation_euler = (-math.pi / 2, 0, math.pi)
        palm = zara.hand['l'].matrix_world @ Vector((0, 0, -0.045))         # held up in one hand, tilted at the page
        PHONE.location = palm + Vector((-0.03, 0.022, 0.045)); PHONE.rotation_euler = (-0.35, 0.12, 0)
        FLASH.location = PHONE.location + Vector((0, 0.08, 0.02))
        FLASH.data.energy = 16.0 * math.exp(-(t - 2.3) * 14) if t >= 2.3 else 0.0
    elif t < 4.7:
        hr = wpos(marsh.hand['r'])
        PAPER.location = hr + Vector((-0.135, -0.04, -0.02)); PAPER.rotation_euler = (-0.1, 0, 0.12)
    else:
        PAPER.location = (ZS[0] + 0.02, ROWS[0] - 0.02, 0.771); PAPER.rotation_euler = (-math.pi / 2, 0, math.pi - 0.1)
    if 4.7 <= t < 6.3:
        hr = wpos(marsh.hand['r'])
        FCLOSED.location = hr + Vector((0.0, -0.04, 0.1)); FCLOSED.rotation_euler = (0.0, 0.08, 0.05)
    if t >= 11.4:
        CARTON.location = (wpos(owen.hand['l']) + wpos(owen.hand['r'])) / 2 + Vector((0, -0.04, 0.06)); CARTON.rotation_euler = (0, 0, 0)
    bpy.context.view_layer.update()
    # ---------------- CAMERAS
    zh, jh, oh, mh = (wpos(c.head) for c in CHARS)
    if t < 1.5:
        c = CAMS['hook']; push = eout(seg(t, 0.15, 1.2))
        aimcam(c, Vector((RX + 0.06 + nz(t, 1) * 0.006, -0.95 + 0.3 * push, 1.3 + nz(t, 2) * 0.006)), zh + Vector((0, 0, -0.07)))
        keylight(Vector((RX + 0.5, -0.1, 1.9)), zh, 34)
    elif t < 3.0:
        c = CAMS['photo']
        aimcam(c, Vector((NSEAT[0] + 0.16 + nz(t, 4) * 0.004, 3.05 - 0.14 * ease(seg(t, 1.5, 3.0)), 1.5)), zh + Vector((0.08, 0, -0.2)), 0.1)
        keylight(Vector((NSEAT[0] + 0.5, 3.0, 1.6)), zh, 30)
    elif t < 4.7:
        c = CAMS['score']
        aimcam(c, zh + Vector((0.46 + nz(t, 3) * 0.004, -0.5 + 0.06 * ease(seg(t, 3.0, 4.7)), 0.12)), mh + Vector((0.06, 0, -0.2)), 0.05)
        keylight(zh + Vector((0.6, 0.0, 0.7)), mh, 30)
    elif t < 6.3:
        c = CAMS['leak']
        aimcam(c, Vector((RX - 0.02 + nz(t, 5) * 0.004, 0.45 + 0.15 * ease(seg(t, 4.7, 6.3)), 1.42)), Vector((RX - 0.03, 3.45, 1.66)))
        c.data.dof.focus_distance = (mh - c.location).length + 0.15
        keylight(Vector((RX + 0.8, 1.9, 2.0)), mh, 40)
    elif t < 7.9:
        c = CAMS['fired']
        aimcam(c, Vector((RX + 0.02 + nz(t, 6) * 0.004, 0.35 + 0.12 * ease(seg(t, 6.3, 7.9)), 1.5)), (mh + oh) / 2 + Vector((0, 0, -0.12)))
        keylight(Vector((RX - 0.2, 1.6, 2.1)), (mh + oh) / 2, 45)
    elif t < 9.4:
        c = CAMS['plea']
        aimcam(c, oh + Vector((-0.45 + nz(t, 7) * 0.004, -1.3 + 0.18 * ease(seg(t, 7.9, 9.4)), 0.02)), oh + Vector((0, 0, -0.17)), 0.04)
        keylight(oh + Vector((-0.8, -0.9, 0.5)), oh, 28)
    elif t < 11.4:
        c = CAMS['whisper']
        aimcam(c, Vector((RX - 1.24 + nz(t, 8) * 0.004, 2.75 - 0.15 * ease(seg(t, 9.4, 11.4)), 1.32)), zh * 0.5 + jh * 0.5 + Vector((-0.015, 0, -0.06)))
        c.data.dof.focus_distance = (zh - c.location).length - 0.05
        keylight(Vector((RX - 0.7, 2.2, 1.8)), zh, 26)
    elif t < 13.6:
        c = CAMS['face']
        aimcam(c, zh + Vector((-0.16 + nz(t, 9) * 0.003, 1.1 - 0.1 * ease(seg(t, 11.4, 13.6)), 0.06)), zh + Vector((0.07, 0, -0.01)), 0.05)
        keylight(zh + Vector((0.4, 1.0, 0.5)), zh, 24)
    else:
        aimcam(CAMS['clue'], Vector((SCR[0], -0.1, 1.95)), Vector(SCR))
        keylight(Vector((RX, 2.0, 1.9)), Vector(SCR), 4)


ANIMATED = list(CAMS.values()) + [FCLOSED, FOPEN, PAPER, PHONE, CARTON, FLASH, KEY] + [e.root for e in EXTRAS]
ENERGY = [KEY, FLASH]
HIDE_KEYED = []
