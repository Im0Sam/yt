"""Answer Key, Episode 1 (new story) — Blender scene. Set: the Halden College library by day (x = 400), same as Finders
Keepers (fk01): an aisle between tall bookcases opening onto a sunlit reading room with long tables and green lamps.
New: Zara, Jules, Owen (the professor's assistant), the red ANSWER KEY folder, Owen's stack of exam papers, Zara's
scholarship warning letter, Jules's bag on the table with a second red folder sticking out (the clue).
Shots (t in seconds, 30 fps):
  0.0-1.5   HOOK    the aisle: Zara walks at the camera holding the red ANSWER KEY folder, looks up into the lens at 0.25 s
  1.5-3.2   STAKE   across the table: Zara at her table with the scholarship letter ("If I fail tomorrow, I lose my scholarship.")
                    Jules's bag beside her with a red folder corner sticking out (the clue)
  3.2-5.0   DROP    floor level: Owen rushes past with a stack of exam papers, the red folder slides off onto the floor
  5.0-6.4   OPEN    Zara holds it open: the answer sheet ("Every answer. All fifty.")
  6.4-7.9   TEMPT   over Zara's shoulder: Jules leans in ("Take a photo. Nobody will know.")
  7.9-9.4   SEARCH  down the aisle (long lens): Owen with his stack ("Has anyone seen a red folder?"), Zara small behind him
  9.4-11.4  TORN    close on Zara, folder hidden behind her back, eyes darting
  11.4-13.6 FACE    Zara looks up into the lens (peak)
  still @18.4 CLUE  Jules's bag on the table: JULES tag, a red folder labelled ANSWER KEY sticking out"""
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
    ('hook', 0.0, 0.7, 1), ('hook', 0.7, 1.5, 2), ('stake', 1.5, 3.2, 2), ('drop', 3.2, 3.9, 1), ('drop', 3.9, 5.0, 2),
    ('open', 5.0, 6.4, 2), ('tempt', 6.4, 7.9, 2), ('search', 7.9, 9.4, 2), ('torn', 9.4, 11.4, 2), ('face', 11.4, 11.7, 1),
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


def add_smile(ch):
    cu = bpy.data.curves.new(ch.name + '_m_smile', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = 0.0034; cu.bevel_resolution = 2
    sp = cu.splines.new('BEZIER'); sp.bezier_points.add(2)
    for i, (x, z) in enumerate(((-0.032, 0.009), (0, -0.007), (0.032, 0.009))):
        bp = sp.bezier_points[i]; bp.co = (x, 0, z); bp.handle_left_type = bp.handle_right_type = 'AUTO'
    o = link(bpy.data.objects.new(ch.name + '_mouth_smile', cu)); cu.materials.append(bpy.data.materials[ch.name + '_lip'])
    o.parent = ch.head; o.location = (0, -0.112, -0.068)
    o.scale = (0.0001, 0.0001, 0.0001)
    ch.mouths['smile'] = o


for _c in (zara, jules, owen):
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
plane_img('letter', str(TEX / 'letter.png'), 0.2, 0.26, (NSEAT[0] + 0.05, 2.12, 0.782), rot=(0, 0, math.pi + 0.12), strength=0.5, emit=True)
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

cam_hook = camera('cam_hook', 36, 2.2)
cam_stake = camera('cam_stake', 30, 2.4)
cam_drop = camera('cam_drop', 22, 2.0)
cam_open = camera('cam_open', 32, 2.4)
cam_tempt = camera('cam_tempt', 36, 2.8)
cam_search = camera('cam_search', 40, 2.4)
cam_torn = camera('cam_torn', 40, 2.2)
cam_face = camera('cam_face', 42, 2.0)
cam_clue = camera('cam_clue', 34, 3.2)
CAMS = {'hook': cam_hook, 'stake': cam_stake, 'drop': cam_drop, 'open': cam_open, 'tempt': cam_tempt, 'search': cam_search,
        'torn': cam_torn, 'face': cam_face, 'clue': cam_clue}
CHARS = [zara, jules, owen]


def aimcam(cam, loc, target, dof_off=0.0):
    cam.location = Vector(loc)
    aim(cam, target)
    cam.data.dof.focus_distance = max(0.25, (Vector(target) - cam.location).length - dof_off)


def keylight(loc, target, energy):
    KEY.location = Vector(loc); aim(KEY, target); KEY.data.energy = energy


CX = LX + 0.2                   # Owen's walk line toward the aisle
NSTAND = (LX - 0.85, 1.6)      # Zara standing where the folder fell
JSTAND = (LX - 0.8, 0.78)      # Jules in front of her (aisle side), facing her
DROP_T = 3.45                   # the folder slides off the stack
Y0 = 3.75                       # Owen's y at 3.2 s
SPD = 1.5
HOLD = dict(arm_l=(-0.95, 0.18, 0), elbow_l=-0.95, arm_r=(-0.95, -0.18, 0), elbow_r=-0.95)
LAND = Vector((CX + 0.26, Y0 - SPD * (DROP_T - 3.2) + 0.02, 0.009))


def owen_y(t):
    return Y0 - SPD * (t - 3.2)


def state(t):
    # ---------------- ZARA
    if t < 1.5:                                   # HOOK: walks down the aisle at the camera, the folder in her right hand
        k = eout(seg(t, 0.0, 0.9))
        zara.root.location = (LX, -0.55 - 0.8 * k, 0.012 * abs(math.sin(2 * math.pi * 1.8 * t)) * (1 - k))
        zara.root.rotation_euler = (0, 0, 0)
        wp = walk_pose(t, 1.8, 0.32 * (1 - k))
        lift = ease(seg(t, 0.05, 0.5))
        wp.update(arm_r=(-0.25 - 0.62 * lift, -0.35 * lift, 0), elbow_r=-0.3 - 0.8 * lift)
        up = eout(seg(t, 0.2, 0.45))
        zara.pose(head=(0.35 - 0.4 * up, 0, 0.1 * (1 - up)), look=(0, -0.2 + 0.24 * up), brows=0.3 + 0.4 * up, brow_tilt=-0.4,
                  mouth='neutral', blink=1.0 if 1.15 < t < 1.21 else 0.0, **wp)
    elif t < 5.0:                                 # STAKE / (DROP): sitting at her table, facing +Y
        zara.root.location = (NSEAT[0], NSEAT[1], 0); zara.root.rotation_euler = (0, 0, math.pi)
        arms = dict(arm_r=(-0.72, -0.1, 0), elbow_r=-0.8, arm_l=(-0.72, 0.1, 0), elbow_l=-0.8)
        lift = ease(seg(t, 1.75, 2.1))
        head = (0.38 - 0.32 * lift, 0, 0); look = (0, -0.2 + 0.17 * lift); mouth = talk(t, 1.6, 3.15, 6.5) or 'sad'
        if t >= 3.2:
            head = (0.0, 0, -0.5 * ease(seg(t, 3.4, 3.9))); look = (0.2, 0); mouth = 'neutral'
        zara.pose(sit=1.0, head=head, look=look, brows=0.45, brow_tilt=-0.65, mouth=mouth,
                  blink=1.0 if (2.6 < t < 2.66) else 0.0, **arms)
    else:                                         # standing where the folder fell, facing the aisle (-Y)
        zara.root.location = (NSTAND[0], NSTAND[1], 0); zara.root.rotation_euler = (0, 0, 0)
        if t < 6.4:                               # OPEN: holds it open at her chest, stunned
            zara.pose(head=(0.48, 0, 0), look=(0, -0.25), brows=0.75, brow_tilt=-0.2, mouth=talk(t, 5.12, 6.45, 6.0) or 'open',
                      arm_r=(-0.6, -0.3, 0), elbow_r=-1.0, arm_l=(-0.6, 0.3, 0), elbow_l=-1.0,
                      blink=1.0 if 5.9 < t < 5.96 else 0.0)
        elif t < 7.9:                             # TEMPT: folder hugged closed at her chest, looking at Jules, unsure
            zara.pose(head=(0.05, 0, 0.05), look=(0, 0.02), brows=0.5, brow_tilt=-0.6, mouth='sad',
                      arm_r=(-0.3, -0.3, 0), elbow_r=-0.9, arm_l=(-0.3, 0.3, 0), elbow_l=-0.9,
                      blink=1.0 if 7.2 < t < 7.26 else 0.0)
        elif t < 11.4:                            # SEARCH (background) / TORN: folder hidden behind her back, eyes darting
            dart = math.sin(t * 3.3) if t >= 9.4 else 0.0
            zara.pose(head=(0.06, 0, 0.12 * dart), look=(0.16 * (1 if math.sin(t * 2.1) > 0 else -1), 0.0), brows=0.45, brow_tilt=-0.65,
                      mouth='sad', arm_r=(0.42, -0.12, 0), elbow_r=-0.35, arm_l=(0.42, 0.12, 0), elbow_l=-0.35,
                      blink=1.0 if (9.9 < t < 9.96 or 10.9 < t < 10.96) else 0.0)
        else:                                     # FACE: looks up into the lens
            up = eout(seg(t, 11.42, 11.72))
            zara.pose(head=(0.26 - 0.3 * up, 0, 0.08 * (1 - up)), look=(0, -0.15 + 0.18 * up), brows=0.5 + 0.25 * up, brow_tilt=-0.5,
                      mouth='neutral', arm_r=(0.42, -0.12, 0), elbow_r=-0.35, arm_l=(0.42, 0.12, 0), elbow_l=-0.35,
                      blink=1.0 if 12.9 < t < 12.96 else 0.0)
    # ---------------- JULES (only in TEMPT)
    if 6.4 <= t < 7.9:
        jules.root.location = (JSTAND[0], JSTAND[1], 0); jules.root.rotation_euler = (0, 0, math.pi)
        lean = ease(seg(t, 6.4, 6.8))
        jules.pose(chest=(0.12 * lean, 0, 0.05), head=(0.12, 0, -0.06), look=(0, -0.05), brows=0.35, brow_tilt=0.1,
                   mouth=talk(t, 6.5, 7.75) or 'smirk', arm_r=(-0.55 * lean, -0.2, 0), elbow_r=-1.1,
                   arm_l=(0.05, 0.12, 0), elbow_l=-0.2, blink=1.0 if 7.5 < t < 7.56 else 0.0)
    else:
        jules.root.location = AWAY; jules.pose()
    # ---------------- OWEN
    if 3.2 <= t < 5.0:                            # DROP: rushes past with the stack
        owen.root.location = (CX, owen_y(t), 0.014 * abs(math.sin(2 * math.pi * 2.1 * t)))
        owen.root.rotation_euler = (0, 0, 0)
        wp = walk_pose(t, 2.1, 0.42); wp.update(HOLD)
        owen.pose(head=(0.15, 0, 0), look=(0, -0.1), brows=0.6, brow_tilt=-0.3, mouth='neutral', **wp)
    elif 7.9 <= t < 9.4:                          # SEARCH: back in the aisle, looking round
        owen.root.location = (CX - 0.1, -1.5, 0); owen.root.rotation_euler = (0, 0, 0)
        turn = math.sin((t - 7.9) * 2.6)
        owen.pose(head=(0.05, 0, 0.35 * turn), look=(0.12 * turn, 0), brows=0.85, brow_tilt=-0.6,
                  mouth=talk(t, 8.0, 9.3) or 'open', blink=1.0 if 8.7 < t < 8.76 else 0.0, **HOLD)
    else:
        owen.root.location = AWAY; owen.pose()
    bpy.context.view_layer.update()
    # ---------------- PROPS
    FOPEN.location = AWAY; FCLOSED.location = AWAY; STACK.location = AWAY
    if (3.2 <= t < 5.0) or (7.9 <= t < 9.4):     # the stack between Owen's hands
        STACK.location = (wpos(owen.hand['l']) + wpos(owen.hand['r'])) / 2 + Vector((0, -0.02, 0.09))
        STACK.rotation_euler = (0, 0, 0)
    if t < 1.5:                                   # in Zara's right hand, face toward the lens
        hr = wpos(zara.hand['r'])
        FCLOSED.location = hr + Vector((-0.085, -0.03, 0.0)); FCLOSED.rotation_euler = (-0.22, 0, -0.1 + 0.05 * math.sin(7 * t))
    elif 3.2 <= t < 5.0:                          # on top of the stack, then it slides off and lands face up on the floor
        if t < DROP_T:
            FCLOSED.location = STACK.location + Vector((0.03, 0, 0.085)); FCLOSED.rotation_euler = (-math.pi / 2, 0, 0)
        else:
            top = Vector((CX + 0.05, owen_y(DROP_T) - 0.02, 1.2))
            k = ein(seg(t, DROP_T, DROP_T + 0.42))
            pos = top.lerp(LAND, k)
            pos.x += 0.12 * math.sin(math.pi * k)
            if t > DROP_T + 0.42:
                pos.z = LAND.z + 0.03 * abs(math.sin((t - DROP_T - 0.42) * 14)) * math.exp(-(t - DROP_T - 0.42) * 9)
            FCLOSED.location = pos
            FCLOSED.rotation_euler = (-math.pi / 2 + 0.5 * math.sin(math.pi * k), 0.5 * k, 0.6 * k)
    elif 5.0 <= t < 6.4:                          # open in Zara's hands, tilted up toward her
        FOPEN.location = (wpos(zara.hand['l']) + wpos(zara.hand['r'])) / 2 + Vector((0, -0.05, 0.05))
        FOPEN.rotation_euler = (math.radians(-55), 0, 0)
    elif 6.4 <= t < 7.9:                          # closed, hugged at her chest
        FCLOSED.location = (wpos(zara.hand['l']) + wpos(zara.hand['r'])) / 2 + Vector((0, -0.03, 0.06))
        FCLOSED.rotation_euler = (0.1, 0, 0)
    bpy.context.view_layer.update()
    # ---------------- CAMERAS (+ the soft key light that follows the shot on screen)
    zh, jh, oh = wpos(zara.head), wpos(jules.head), wpos(owen.head)
    if t < 1.5:
        push = eout(seg(t, 0.15, 1.2))
        aimcam(cam_hook, Vector((LX + 0.06 + nz(t, 1) * 0.006, -3.25 + 0.3 * push, 1.3 + nz(t, 2) * 0.006)), zh + Vector((0, 0, -0.05)), 0.0)
        keylight(Vector((LX + 0.5, -2.4, 1.9)), zh, 40)
    elif t < 3.2:
        tgt = zh * 0.6 + Vector((BAGP[0], BAGP[1], 1.05)) * 0.4 + Vector((0, 0, -0.05))
        aimcam(cam_stake, Vector((NSEAT[0] + 0.3 + nz(t, 4) * 0.004, 3.05 - 0.12 * ease(seg(t, 1.5, 3.2)), 1.3)), tgt, 0.0)
        cam_stake.data.dof.focus_distance = max(0.4, (zh - cam_stake.location).length - 0.1)
        keylight(Vector((NSEAT[0] + 0.5, 3.0, 1.6)), zh, 30)
    elif t < 5.0:
        aimcam(cam_drop, Vector((CX + 0.85 + nz(t, 5) * 0.003, 2.3, 0.12)), Vector((CX + 0.05, 3.55, 0.45)))
        cam_drop.data.dof.focus_distance = max(0.4, (LAND - cam_drop.location).length)
        keylight(Vector((CX - 0.4, 1.2, 0.9)), Vector((CX + 0.2, 2.5, 0.2)), 30)
    elif t < 6.4:
        fl = FOPEN.location
        aimcam(cam_open, Vector((NSTAND[0] + 0.12 + nz(t, 6) * 0.004, NSTAND[1] - 1.15 + 0.12 * ease(seg(t, 5.0, 6.4)), zh.z - 0.02)),
               (Vector(fl) * 0.55 + zh * 0.45))
        cam_open.data.dof.focus_distance = max(0.4, (zh - cam_open.location).length - 0.1)
        keylight(Vector((NSTAND[0] + 0.5, NSTAND[1] - 1.1, 1.7)), zh, 30)
    elif t < 7.9:
        aimcam(cam_tempt, zh + Vector((0.44 + nz(t, 3) * 0.004, 0.36, 0.06)), jh + Vector((0.1, 0, -0.16)), 0.02)
        keylight(zh + Vector((0.5, -0.1, 0.6)), jh, 32)
    elif t < 9.4:
        aimcam(cam_search, Vector((LX + 0.3 + nz(t, 7) * 0.004, -3.85 + 0.15 * ease(seg(t, 7.9, 9.4)), 1.5)), oh * 0.48 + zh * 0.52 + Vector((0, 0, -0.1)))
        cam_search.data.dof.focus_distance = max(0.5, (oh - cam_search.location).length)
        keylight(Vector((LX + 0.4, -3.0, 2.0)), oh, 40)
    elif t < 11.4:
        aimcam(cam_torn, zh + Vector((0.3 + nz(t, 8) * 0.004, -1.1 + 0.18 * ease(seg(t, 9.4, 11.4)), -0.06)), zh + Vector((0.02, 0, -0.06)), 0.03)
        keylight(zh + Vector((0.7, -1.0, 0.5)), zh, 30)
    elif t < 13.6:
        aimcam(cam_face, zh + Vector((0.06 + nz(t, 9) * 0.003, -0.92 + 0.1 * ease(seg(t, 11.4, 13.6)), -0.04)), zh + Vector((0, 0, -0.04)), 0.05)
        keylight(zh + Vector((0.5, -0.9, 0.4)), zh, 30)
    else:
        tg = Vector((BAGP[0], BAGP[1], 1.02))
        aimcam(cam_clue, tg + Vector((0.2, 0.75, 0.22)), tg + Vector((0, 0, 0.02)))
        keylight(tg + Vector((0.3, 0.8, 0.6)), tg, 14)


ANIMATED = [cam_hook, cam_stake, cam_drop, cam_open, cam_tempt, cam_search, cam_torn, cam_face, cam_clue, FCLOSED, FOPEN, STACK, KEY]
ENERGY = [KEY]
HIDE_KEYED = []
