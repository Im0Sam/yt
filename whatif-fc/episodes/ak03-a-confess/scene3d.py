"""Answer Key, Episode 3 (ak02 tied 0-0, tie-break A: CONFESS) - Blender scene. NEW set: Prof. Marsh's office by day (x = 520):
a big walnut desk (nameplate, green banker lamp, exam stack, the PRINT ROOM slip = the clue), bookcases and his diploma on the back
wall (y = -2.2), a tall window on the left, the open door in the front wall (y = +2.6) onto a lit corridor with a notice board.
Zara always faces -Y (rot 0) toward Marsh, who stands behind the desk facing +Y (rot pi).
Shots (t in seconds, 30 fps):
  0.0-1.5   HOOK    Zara alone walks in at the camera with her 100% exam, looks into the lens at 0.25 s
  1.5-3.2   CONFESS over Marsh's shoulder: she slaps the exam on his desk ("It wasn't Owen. I took a photo of the key.")
  3.2-4.8   TEAR    Marsh tears the 100% in two ("Zero. There goes your scholarship.")
  4.8-6.4   OWEN    Owen in the doorway with his box ("My job's back? Because of you?")
  6.4-7.9   TWIST   low on Marsh, the results sheet raised ("Two perfect scores. Did Jules see your photo?")
  7.9-9.4   JULES   Jules in the doorway ("Zara, don't. They'll expel me.")
  9.4-11.4  TRUTH   over Zara's shoulder on Marsh ("The truth, Zara. Did he cheat?")
  11.4-13.6 FACE    Zara looks into the lens; Jules in the doorway behind her (peak)
  still @18.4 CLUE  the PRINT ROOM slip on the desk: COPIES: 2, 1 FOR OWEN, 1 FOR ?"""
import sys, math, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent / 'engine3d'))
import bpy
from mathutils import Vector, Matrix, Euler
from lib3d import *

TEX = HERE / 'build' / 'tex'
S = setup(res=(540, 960), samples=10, exposure=-0.85)
world((0.6, 0.7, 0.85), 0.2)

SHOTS = [  # (name, start, end, frame step)
    ('hook', 0.0, 0.7, 1), ('hook', 0.7, 1.5, 2), ('confess', 1.5, 3.2, 2), ('tear', 3.2, 3.8, 2), ('tear', 3.8, 4.2, 1),
    ('tear', 4.2, 4.8, 2), ('owen', 4.8, 6.4, 2), ('twist', 6.4, 7.9, 2), ('jules', 7.9, 9.4, 2), ('truth', 9.4, 11.4, 2),
    ('face', 11.4, 11.7, 1), ('face', 11.7, 13.6, 2)]
STILLS = [('clue', 18.4)]

ZARA = dict(skin=(0.48, 0.28, 0.17), hair='short', hair_col=(0.025, 0.02, 0.018), top=(0.08, 0.42, 0.45), top_kind='hoodie',
            pants=(0.55, 0.56, 0.6), shoes=(0.75, 0.1, 0.1), height=0.97, width=0.9, seed=41, eye_col=(0.12, 0.06, 0.03))
JULES = dict(skin='light', hair='buzz', hair_col=(0.22, 0.13, 0.07), top=(0.3, 0.35, 0.18), top_kind='jacket',
             pants=(0.05, 0.05, 0.06), shoes=(0.92, 0.92, 0.9), height=1.03, width=1.0, seed=42, eye_col=(0.2, 0.35, 0.2))
OWEN = dict(skin='pale', hair='short', hair_col=(0.55, 0.22, 0.08), top=(0.45, 0.1, 0.15), top_kind='sweater',
            pants=(0.6, 0.52, 0.38), shoes=(0.25, 0.15, 0.08), height=1.04, width=0.98, seed=43, eye_col=(0.2, 0.3, 0.15))
AWAY = (400, -60, 0)
_PREV_ROT = {}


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


def fwd(rz):
    return Vector((math.sin(rz), -math.cos(rz), 0))


# =========================================================================================== PROF. MARSH'S OFFICE (x = 520), day
MX = 520.0
YB, YF = -2.2, 2.6                       # back wall (behind Marsh) and front wall (door)
woodM = mat('oFloor', (0.4, 0.25, 0.14), 0.35, coat=0.3, bump=0.12, bump_scale=14)
box('m_floor', (5.0, 5.0, 0.1), (MX, 0.2, -0.05), woodM)
for k in range(-12, 13):                                                     # plank seams
    box('m_seam', (0.012, 5.0, 0.004), (MX + k * 0.2, 0.2, 0.001), mat('seam', (0.2, 0.12, 0.06), 0.6))
rug = box('m_rug', (2.2, 1.6, 0.008), (MX - 0.1, 0.35, 0.004), mat('rug', (0.42, 0.1, 0.1), 0.95, bump=0.2, bump_scale=200))
box('m_ceil', (5.0, 5.0, 0.1), (MX, 0.2, 3.05), mat('mCeil', (0.88, 0.87, 0.84), 0.9))
wallM = mat('mWall', (0.62, 0.66, 0.6), 0.85)            # sage green
trimM = mat('mTrim', (0.3, 0.18, 0.1), 0.45, coat=0.3)
caseM = mat('mCase', (0.33, 0.2, 0.11), 0.5, coat=0.2)
brassM = mat('brass', (0.8, 0.6, 0.25), 0.25, metal=1.0)
box('m_back', (5.0, 0.2, 3.1), (MX, YB - 0.1, 1.5), wallM)
box('m_backPanel', (4.9, 0.04, 0.9), (MX, YB + 0.02, 0.45), trimM)
box('m_left', (0.2, 5.0, 3.1), (MX - 2.5, 0.2, 1.5), wallM)
box('m_right', (0.2, 5.0, 3.1), (MX + 2.5, 0.2, 1.5), wallM)
DOOR_X0, DOOR_X1 = MX - 0.8, MX + 0.1                                      # doorway in the front wall
for (cx, wdt) in (((MX - 2.5 + DOOR_X0) / 2, DOOR_X0 - (MX - 2.5)), ((DOOR_X1 + MX + 2.5) / 2, MX + 2.5 - DOOR_X1)):
    box('m_front', (wdt, 0.2, 3.1), (cx, YF + 0.1, 1.5), wallM)
box('m_frontTop', (DOOR_X1 - DOOR_X0, 0.2, 0.95), ((DOOR_X0 + DOOR_X1) / 2, YF + 0.1, 2.6), wallM)
for x in (DOOR_X0, DOOR_X1):
    box('m_jamb', (0.06, 0.24, 2.15), (x, YF + 0.1, 1.075), trimM)
box('m_lintel', (DOOR_X1 - DOOR_X0 + 0.12, 0.24, 0.06), ((DOOR_X0 + DOOR_X1) / 2, YF + 0.1, 2.15), trimM)
HINGE = empty('m_hinge', (DOOR_X0 + 0.02, YF - 0.02, 0))                  # the door is swung open into the room, against the wall
box('m_door', (0.88, 0.04, 2.1), (0.44, 0, 1.05), mat('mDoor', (0.42, 0.26, 0.14), 0.45, coat=0.3), bevel=0.01, parent=HINGE)
cyl('m_handle', 0.025, 0.12, (0.78, -0.05, 1.0), brassM, rot=(0, math.pi / 2, 0), parent=HINGE)
HINGE.rotation_euler = (0, 0, math.radians(-100))
# the corridor outside (y 2.8 .. 5.4): warm wall with a notice board and a window light
box('c_floor', (4.0, 2.8, 0.1), (MX - 0.35, YF + 1.4, -0.05), mat('cFloor', (0.5, 0.48, 0.45), 0.45, coat=0.2))
box('c_ceil', (4.0, 2.8, 0.1), (MX - 0.35, YF + 1.4, 3.05), mat('cCeil', (0.88, 0.87, 0.84), 0.9))
box('c_back', (4.0, 0.2, 3.1), (MX - 0.35, YF + 2.6, 1.5), mat('cWall', (0.85, 0.8, 0.68), 0.85))
box('c_wains', (4.0, 0.04, 1.0), (MX - 0.35, YF + 2.48, 0.5), trimM)
plane_img('c_notice', str(TEX / 'notice.png'), 1.2, 0.84, (MX - 0.45, YF + 2.47, 1.6), rot=(math.pi / 2, 0, math.pi), strength=0.7)
for sx in (-1, 1):
    box('c_side', (0.2, 2.8, 3.1), (MX - 0.35 + sx * 2.0, YF + 1.4, 1.5), wallM)
light('c_light', 'AREA', 70, (MX - 0.35, YF + 1.3, 2.9), (1.0, 0.95, 0.86), size=1.6)
plane_img('c_plate', str(TEX / 'doorplate.png'), 0.36, 0.12, (DOOR_X1 + 0.3, YF + 0.205, 1.6), rot=(math.pi / 2, 0, math.pi), strength=0.6)
# the left wall: a tall bright window
for wy in (-0.6,):
    plane_img('m_win', str(TEX / 'window.png'), 1.2, 1.9, (MX - 2.39, wy, 1.6), rot=(math.pi / 2, 0, math.pi / 2), strength=2.0)
    box('m_winBar', (0.05, 0.05, 1.9), (MX - 2.37, wy, 1.6), trimM)
    box('m_winH', (0.05, 1.2, 0.05), (MX - 2.37, wy, 1.95), trimM)
    box('m_winF', (0.01, 1.36, 2.06), (MX - 2.395, wy, 1.6), trimM)
    box('m_sill', (0.22, 1.4, 0.05), (MX - 2.32, wy, 0.63), trimM)


def bookcase(name, x, y, length, h=2.3):
    """A bookcase along X against the back wall, books facing +Y (into the room)."""
    d = 0.42
    box(name, (length, d, h), (x, y, h / 2), caseM, bevel=0.01)
    box(name + 'Top', (length + 0.06, d + 0.06, 0.06), (x, y, h + 0.03), trimM)
    n = max(1, round(length / 1.0)); w = length / n
    for i in range(n):
        plane_img(name + 'B', str(TEX / 'books.png'), w * 0.98, h - 0.12, (x - length / 2 + w * (i + 0.5), y + d / 2 + 0.004, h / 2),
                  rot=(math.pi / 2, 0, math.pi), emit=False)


bookcase('m_caseL', MX - 1.45, YB + 0.22, 1.8)
bookcase('m_caseR', MX + 1.45, YB + 0.22, 1.8)
box('m_dipF', (0.62, 0.03, 0.48), (MX, YB + 0.02, 1.85), mat('dipF', (0.12, 0.08, 0.05), 0.4, coat=0.4), bevel=0.006)
plane_img('m_dip', str(TEX / 'diploma.png'), 0.54, 0.4, (MX, YB + 0.04, 1.85), rot=(math.pi / 2, 0, math.pi), strength=0.5)
# the desk (walnut, front modesty panel toward Zara), Marsh's leather chair
DESK = (MX, -0.95)
deskM = mat('mDesk', (0.3, 0.17, 0.08), 0.3, coat=0.5)
box('m_desk', (1.7, 0.8, 0.06), (DESK[0], DESK[1], 0.73), deskM, bevel=0.01)
box('m_deskF', (1.66, 0.04, 0.66), (DESK[0], DESK[1] + 0.37, 0.37), deskM, bevel=0.005)
for sx in (-1, 1):
    box('m_deskS', (0.4, 0.76, 0.68), (DESK[0] + sx * 0.62, DESK[1], 0.36), deskM, bevel=0.006)
    for k in range(3):
        box('m_drawer', (0.36, 0.01, 0.18), (DESK[0] + sx * 0.62, DESK[1] - 0.385, 0.14 + 0.21 * k), trimM, bevel=0.003)
leatherM = mat('leather', (0.12, 0.05, 0.04), 0.35, coat=0.4)
box('m_chairS', (0.55, 0.5, 0.1), (MX + 0.05, -1.85, 0.48), leatherM, bevel=0.03)
box('m_chairB', (0.55, 0.1, 0.75), (MX + 0.05, -2.08, 0.9), leatherM, bevel=0.04)
# on the desk: nameplate (faces Zara), green banker lamp, exam stack, pen cup, the PRINT ROOM slip (the clue)
plane_img('m_name', str(TEX / 'nameplate.png'), 0.34, 0.077, (MX + 0.05, DESK[1] + 0.33, 0.81), rot=(math.pi / 2 - 0.35, 0, 0), strength=0.55)
box('m_nameB', (0.36, 0.05, 0.06), (MX + 0.05, DESK[1] + 0.355, 0.79), trimM, bevel=0.005)
lampM = mat('lampGreen', (0.05, 0.3, 0.12), 0.2, coat=0.8)
LP = (MX + 0.62, DESK[1] - 0.15)
cyl('lampBase', 0.07, 0.03, (LP[0], LP[1], 0.775), brassM)
cyl('lampStem', 0.012, 0.32, (LP[0], LP[1], 0.93), brassM)
cyl('lampShade', 0.11, 0.07, (LP[0], LP[1] + 0.03, 1.1), lampM, rot=(0, math.pi / 2, 0), verts=16)
box('lampGlow', (0.18, 0.04, 0.01), (LP[0], LP[1] + 0.03, 1.06), emissive('lampE', (1.0, 0.85, 0.55), 6.0))
light('lampL', 'POINT', 10, (LP[0], LP[1] + 0.03, 0.99), (1.0, 0.8, 0.5), size=0.05)
paperM = mat('paper', (0.92, 0.91, 0.88), 0.8)
STACK = empty('stack', (MX - 0.6, DESK[1] - 0.12, 0.83))
box('stP', (0.32, 0.24, 0.1), (0, 0, 0), paperM, bevel=0.005, parent=STACK)
for k in range(4):
    box('stLine', (0.322, 0.242, 0.003), (0, 0, -0.04 + 0.025 * k), mat('paperL', (0.78, 0.77, 0.74), 0.8), parent=STACK)
STACK.rotation_euler = (0, 0, 0.12)
cyl('penCup', 0.035, 0.1, (MX - 0.25, DESK[1] - 0.28, 0.81), mat('cupM', (0.15, 0.2, 0.35), 0.3, coat=0.5))
for k in range(3):
    cyl('pen', 0.005, 0.15, (MX - 0.25 + 0.01 * (k - 1), DESK[1] - 0.28, 0.88), mat(f'pen{k}', [(0.8, 0.1, 0.1), (0.1, 0.1, 0.1), (0.1, 0.2, 0.7)][k], 0.3),
        rot=(0.12 * (k - 1), 0.1, 0))
SLIP_AT = (MX + 0.3, DESK[1] + 0.15, 0.7625)
plane_img('m_slip', str(TEX / 'slip.png'), 0.17, 0.119, SLIP_AT, rot=(0, 0, math.pi + 0.1), strength=0.55)
# lights: ceiling panels, the window, a soft key that follows the active camera
for (px, py) in ((0.0, -0.9), (0.0, 1.2)):
    box('m_panel', (1.2, 0.5, 0.02), (MX + px, py, 2.99), emissive('panelE', (1.0, 0.97, 0.92), 3.0))
    light('m_panelL', 'AREA', 45, (MX + px, py, 2.9), (1.0, 0.96, 0.9), size=1.2)
light('m_sun', 'AREA', 150, (MX - 2.0, -0.6, 1.7), (1.0, 0.97, 0.92), size=2.6, rot=(0, math.radians(-90), 0))
light('m_fill', 'AREA', 35, (MX + 2.2, 0.3, 2.0), (0.9, 0.95, 1.0), size=3.0, rot=(0, math.radians(90), 0))
KEY = light('key', 'AREA', 30, (MX, 0, 1.5), (1.0, 0.95, 0.88), size=1.0)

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
PAPER = empty('paper100')                                          # Zara's exam: 100% in huge red type
box('p100B', (0.25, 0.006, 0.325), (0, 0, 0), paperM, parent=PAPER)
plane_img('p100', str(TEX / 'paper100.png'), 0.25, 0.325, (0, -0.0045, 0), strength=0.62, parent=PAPER)
HALF_L = plane_img('paperL', str(TEX / 'paper_l.png'), 0.125, 0.325, AWAY, strength=0.62)     # torn in two (TEAR)
HALF_R = plane_img('paperR', str(TEX / 'paper_r.png'), 0.125, 0.325, AWAY, strength=0.62)
SHEET = empty('sheet')                                             # the printed results Marsh holds up (TWIST)
box('shB', (0.26, 0.004, 0.26), (0, 0, 0), paperM, parent=SHEET)
plane_img('shR', str(TEX / 'results_sheet.png'), 0.25, 0.25, (0, -0.003, 0), strength=0.6, parent=SHEET)
CARTON = empty('carton')                                          # Owen's things in a cardboard box
cbM = mat('cbM', (0.6, 0.42, 0.24), 0.85)
box('cbB', (0.4, 0.3, 0.26), (0, 0, 0), cbM, bevel=0.006, parent=CARTON)
box('cbP', (0.1, 0.1, 0.16), (0.08, 0.02, 0.18), mat('plantP', (0.12, 0.42, 0.14), 0.7), bevel=0.04, subsurf=1, parent=CARTON)
box('cbF', (0.16, 0.02, 0.2), (-0.09, 0.0, 0.16), mat('frameM', (0.85, 0.65, 0.25), 0.4), bevel=0.004, parent=CARTON)

CAMS = {n: camera('cam_' + n, l, fs) for n, l, fs in (('hook', 36, 2.2), ('confess', 34, 2.6), ('tear', 36, 2.6), ('owen', 36, 2.4),
        ('twist', 22, 2.6), ('jules', 42, 2.2), ('truth', 32, 2.8), ('face', 34, 2.4), ('clue', 40, 5.6))}
CHARS = [zara, jules, owen, marsh]


def aimcam(cam, loc, target, dof_off=0.0):
    cam.location = Vector(loc)
    aim(cam, target)
    if cam.name in _PREV_ROT:
        e = cam.rotation_euler.copy(); e.make_compatible(_PREV_ROT[cam.name]); cam.rotation_euler = e
    _PREV_ROT[cam.name] = cam.rotation_euler.copy()
    cam.data.dof.focus_distance = max(0.25, (Vector(target) - cam.location).length - dof_off)


def keylight(loc, target, energy):
    KEY.location = Vector(loc); aim(KEY, target); KEY.data.energy = energy


def put(ch, x, y, rz=0.0, z=0.0):
    ch.root.location = (x, y, z); ch.root.rotation_euler = (0, 0, rz)


HOLD = dict(arm_l=(-0.45, 0.22, 0), elbow_l=-0.9, arm_r=(-0.45, -0.22, 0), elbow_r=-0.9)      # box held low, face clear
ZD = (MX - 0.15, -0.12)              # Zara standing at the desk, facing Marsh (-Y)
MD = (MX + 0.05, -1.6)               # Marsh behind the desk, facing Zara (+Y)
DOORP = (MX - 0.35, YF + 0.2)        # standing in the doorway, facing into the room (-Y)
OWEN_IN = (MX + 0.5, YF - 0.45)      # Owen steps inside, right of the door, from 7.9


def state(t):
    # ---------------- ZARA
    if t < 1.5:                                   # HOOK: walks in at the camera, the 100% paper in her right hand
        k = eout(seg(t, 0.0, 0.9))
        put(zara, MX - 0.3, 1.75 - 0.8 * k, 0, 0.012 * abs(math.sin(2 * math.pi * 1.8 * t)) * (1 - k))
        wp = walk_pose(t, 1.8, 0.32 * (1 - k)); lift = ease(seg(t, 0.05, 0.5))
        wp.update(arm_r=(-0.25 - 0.62 * lift, -0.35 * lift, 0), elbow_r=-0.3 - 0.8 * lift)
        up = eout(seg(t, 0.2, 0.45))
        zara.pose(head=(0.35 - 0.4 * up, 0, 0.1 * (1 - up)), look=(0, -0.2 + 0.24 * up), brows=0.5 + 0.3 * up, brow_tilt=-0.35,
                  mouth='neutral', blink=1.0 if 1.15 < t < 1.21 else 0.0, **wp)
    else:
        put(zara, ZD[0], ZD[1], 0)
        if t < 3.2:                               # CONFESS: slaps the paper down (1.55-1.8), straightens, speaks
            dn = ease(seg(t, 1.5, 1.72)) * (1 - ease(seg(t, 1.95, 2.3)))
            zara.pose(chest=(0.28 * dn, 0, 0), head=(0.05 - 0.1 * (1 - dn), 0, 0), look=(0, 0.04), brows=0.4, brow_tilt=-0.1,
                      mouth=talk(t, 1.6, 3.1, 6.5) or 'sad', blink=1.0 if 2.7 < t < 2.76 else 0.0,
                      arm_r=(-0.25 - 0.75 * dn, -0.1, 0), elbow_r=-0.2 - 0.2 * dn, arm_l=(0, 0.12, 0), elbow_l=0.1)
        elif t < 11.4:
            turn = 0.0
            if 7.9 <= t < 9.4:                    # looks back over her shoulder at Jules in the doorway
                turn = ease(seg(t, 7.95, 8.3))
            elif 9.4 <= t < 11.4:
                turn = 1.0 - ease(seg(t, 9.4, 9.75))
            zara.pose(head=(0.04, 0, 0.9 * turn), chest=(0, 0, 0.25 * turn), look=(0.35 * turn, 0), brows=0.6, brow_tilt=-0.7,
                      mouth='sad', blink=1.0 if (5.2 < t < 5.26 or 10.3 < t < 10.36) else 0.0,
                      arm_l=(0.05, 0.1, 0), arm_r=(0.05, -0.1, 0), elbow_l=-0.2, elbow_r=-0.2)
        else:                                     # FACE: looks up into the lens
            up = eout(seg(t, 11.42, 11.72))
            zara.pose(head=(0.28 - 0.32 * up, 0, 0.12 * (1 - up)), look=(0.02, -0.15 + 0.18 * up), brows=0.55 + 0.25 * up,
                      brow_tilt=-0.7, mouth='sad', blink=1.0 if 12.9 < t < 12.96 else 0.0,
                      arm_l=(0.05, 0.1, 0), arm_r=(0.05, -0.1, 0), elbow_l=-0.2, elbow_r=-0.2)
    # ---------------- PROF. MARSH (behind the desk)
    if t < 1.5:
        marsh.root.location = AWAY; marsh.pose()
    else:
        put(marsh, MD[0], MD[1], math.pi)
        if t < 3.2:                               # listens, shocked
            s = eout(seg(t, 2.2, 2.5))
            marsh.pose(head=(0.08, 0, 0), look=(0, -0.03), brows=0.2 + 0.6 * s, brow_tilt=-0.1, mouth='open' if s > 0.5 else 'neutral',
                       arm_l=(-0.1, 0.12, 0), arm_r=(-0.1, -0.12, 0), elbow_l=-0.3, elbow_r=-0.3)
        elif t < 4.8:                             # raises the exam (3.2), tears it (3.85-4.15), the halves apart
            tr = ease(seg(t, 3.85, 4.15)); up = ease(seg(t, 3.2, 3.45))
            marsh.pose(head=(0.12, 0, 0), look=(0, -0.02), brows=-0.2, brow_tilt=0.6, mouth=talk(t, 3.3, 4.7, 6.0) or 'sad',
                       arm_l=(-0.05 - 0.6 * up, 0.12 + 0.3 * tr, 0), elbow_l=-0.3 - 0.8 * up, arm_r=(-0.05 - 0.6 * up, -0.12 - 0.3 * tr, 0),
                       elbow_r=-0.3 - 0.8 * up, blink=1.0 if 4.5 < t < 4.56 else 0.0)
        elif t < 6.4:                             # looks to Owen at the door
            marsh.pose(head=(0.04, 0, 0.12), look=(0.05, 0), brows=0.1, brow_tilt=0.2, mouth='neutral',
                       arm_l=(-0.05, 0.12, 0), arm_r=(-0.05, -0.12, 0), elbow_l=-0.25, elbow_r=-0.25)
        elif t < 7.9:                             # TWIST: the results sheet raised in his right hand
            up = eout(seg(t, 6.45, 6.75))
            marsh.pose(head=(0.1, 0, 0.12 * math.sin((t - 6.4) * 2.0)), look=(0, -0.02), brows=-0.25, brow_tilt=0.75,
                       mouth=talk(t, 6.5, 7.85) or 'sad', arm_r=(-0.2 - 0.45 * up, -0.1 * up, 0), elbow_r=-0.3 - 0.75 * up,
                       arm_l=(-0.05, 0.12, 0), elbow_l=-0.3, blink=1.0 if 7.3 < t < 7.36 else 0.0)
        else:                                     # leans on the desk, demands the truth
            lean = ease(seg(t, 9.4, 9.8))
            marsh.pose(chest=(0.22 * lean, 0, 0), head=(0.02 - 0.1 * lean, 0, 0), look=(0, 0), brows=-0.2, brow_tilt=0.6,
                       mouth=talk(t, 9.5, 11.2) or 'sad', arm_l=(-0.55 * lean, 0.2, 0), arm_r=(-0.55 * lean, -0.2, 0),
                       elbow_l=-0.1, elbow_r=-0.1, blink=1.0 if 10.6 < t < 10.66 else 0.0)
    # ---------------- OWEN (doorway with his box, then inside by the door)
    if 4.8 <= t < 7.9:
        put(owen, DOORP[0], DOORP[1], 0)
        hope = ease(seg(t, 4.85, 5.3))
        owen.pose(head=(0.05, 0, 0.05), look=(0, 0.02), brows=0.8, brow_tilt=-0.9 + 0.6 * hope, mouth=talk(t, 4.9, 6.3, 6.5) or 'smile',
                  blink=1.0 if 6.0 < t < 6.06 else 0.0, **HOLD)
    elif 7.9 <= t < 13.6:
        put(owen, OWEN_IN[0], OWEN_IN[1], 0.35)
        owen.pose(head=(0.05, 0, 0.4), brows=0.6, brow_tilt=-0.6, mouth='neutral', **HOLD)
    else:
        owen.root.location = AWAY; owen.pose()
    # ---------------- JULES (in the doorway from 7.9)
    if 7.9 <= t < 13.6:
        put(jules, DOORP[0] - 0.05, DOORP[1] + 0.05, 0)
        g = ease(seg(t, 7.9, 8.2))
        jules.pose(head=(0.06, 0, 0.08), look=(0.02, 0), brows=0.9, brow_tilt=-1.0, mouth=talk(t, 8.0, 9.3, 6.5) or 'sad',
                   arm_l=(-0.35 * g, 0, 0.2 * g), arm_r=(-0.5 * g, 0, -0.25 * g), elbow_l=-1.1 * g, elbow_r=-1.0 * g,
                   blink=1.0 if 8.9 < t < 8.96 else 0.0)
    else:
        jules.root.location = AWAY; jules.pose()
    bpy.context.view_layer.update()
    # ---------------- PROPS
    for o in (PAPER, HALF_L, HALF_R, SHEET, CARTON): o.location = AWAY
    if t < 1.5:                                   # held out toward the lens in her right hand
        hr = wpos(zara.hand['r'])
        PAPER.location = hr + Vector((-0.135, -0.03, -0.07)); PAPER.rotation_euler = (-0.2, 0, -0.08 + 0.05 * math.sin(7 * t))
    elif t < 3.2:                                 # slapped down on the desk, facing Marsh
        if t < 1.68:
            hr = wpos(zara.hand['r'])
            PAPER.location = hr + Vector((0, -0.1, -0.03)); PAPER.rotation_euler = (-math.pi / 2 * ease(seg(t, 1.5, 1.68)), 0, math.pi)
        else:
            PAPER.location = (ZD[0] + 0.02, DESK[1] + 0.2, 0.7635); PAPER.rotation_euler = (-math.pi / 2, 0, math.pi - 0.08)
    elif t < 4.8:                                 # in Marsh's hands, then torn in two
        rz = math.pi; f = fwd(rz); side = Vector((-f.y, f.x, 0))       # side = Marsh's left
        up = ease(seg(t, 3.2, 3.45))
        mid = wpos(marsh.head) + f * (0.3 + 0.08 * up) + Vector((0, 0, -0.62 + 0.3 * up))
        tr = ease(seg(t, 3.85, 4.15)); gap = 0.0625 + 0.07 * tr
        # the viewer facing Marsh sees his left on their right: the image's left half sits on his right side
        HALF_L.location = mid - side * gap + Vector((0, 0, 0.02 * tr)); HALF_L.rotation_euler = (math.pi / 2 - 0.15 * tr, 0, rz - 0.35 * tr)
        HALF_R.location = mid + side * gap - Vector((0, 0, 0.02 * tr)); HALF_R.rotation_euler = (math.pi / 2 + 0.1 * tr, 0, rz + 0.35 * tr)
    else:                                         # the halves lie on the desk
        HALF_L.location = (MX - 0.12, DESK[1] + 0.05, 0.7635); HALF_L.rotation_euler = (0, 0, 0.3)
        HALF_R.location = (MX + 0.06, DESK[1] + 0.1, 0.7638); HALF_R.rotation_euler = (0, 0, -0.25)
    if 6.4 <= t < 7.9:
        hr = wpos(marsh.hand['r'])
        SHEET.location = hr + Vector((-0.06, 0.05, 0.04)); SHEET.rotation_euler = (-0.1, -0.05, math.pi + 0.12)
    if 4.8 <= t < 13.6:
        CARTON.location = (wpos(owen.hand['l']) + wpos(owen.hand['r'])) / 2 + Vector((0, 0, -0.02)); CARTON.rotation_euler = owen.root.rotation_euler
    bpy.context.view_layer.update()
    # ---------------- CAMERAS
    zh, jh, oh, mh = (wpos(c.head) for c in CHARS)
    if t < 1.5:
        c = CAMS['hook']; push = eout(seg(t, 0.15, 1.2))
        aimcam(c, Vector((MX - 0.24 + nz(t, 1) * 0.006, -0.95 + 0.3 * push, 1.3 + nz(t, 2) * 0.006)), zh + Vector((0, 0, -0.07)))
        keylight(Vector((MX + 0.2, -0.1, 1.9)), zh, 34)
    elif t < 3.2:                                 # over Marsh's right shoulder (+X), on Zara
        c = CAMS['confess']
        aimcam(c, mh + Vector((0.46 + nz(t, 3) * 0.004, -0.5 + 0.08 * ease(seg(t, 1.5, 3.2)), 0.06)), zh + Vector((-0.02, 0, -0.2)), 0.05)
        keylight(Vector((MX + 0.4, -0.9, 1.8)), zh, 30)
    elif t < 4.8:                                 # from Zara's side on Marsh tearing it
        c = CAMS['tear']
        aimcam(c, Vector((MX + 0.42 + nz(t, 4) * 0.004, 0.15 - 0.12 * ease(seg(t, 3.2, 4.8)), 1.5)), mh + Vector((-0.02, 0, -0.3)))
        c.data.dof.focus_distance = (mh - c.location).length
        keylight(Vector((MX + 0.3, -0.3, 2.0)), mh, 34)
    elif t < 6.4:                                 # inside the room, on Owen in the doorway
        c = CAMS['owen']
        aimcam(c, oh + Vector((0.12 + nz(t, 5) * 0.004, -1.75 + 0.15 * ease(seg(t, 4.8, 6.4)), 0.04)), oh + Vector((0, 0, -0.12)))
        keylight(oh + Vector((0.6, -1.0, 0.5)), oh, 30)
    elif t < 7.9:                                 # low on Marsh with the results sheet
        c = CAMS['twist']
        aimcam(c, Vector((MX - 0.3 + nz(t, 6) * 0.004, -0.4 - 0.06 * ease(seg(t, 6.4, 7.9)), 1.22)), mh + Vector((0.0, 0, -0.18)))
        keylight(Vector((MX - 0.6, -0.6, 1.9)), mh, 36)
    elif t < 9.4:                                 # close on Jules in the doorway
        c = CAMS['jules']
        aimcam(c, jh + Vector((0.3 + nz(t, 7) * 0.004, -1.35 + 0.15 * ease(seg(t, 7.9, 9.4)), 0.0)), jh + Vector((0, 0, -0.14)), 0.03)
        keylight(jh + Vector((0.6, -0.9, 0.4)), jh, 28)
    elif t < 11.4:                                # over Zara's left shoulder (-X) on Marsh
        c = CAMS['truth']
        aimcam(c, zh + Vector((-0.46 + nz(t, 8) * 0.004, 0.62 - 0.1 * ease(seg(t, 9.4, 11.4)), 0.08)), mh + Vector((-0.05, 0, -0.15)))
        c.data.dof.focus_distance = (mh - c.location).length
        keylight(Vector((MX - 0.5, -0.5, 2.0)), mh, 34)
    elif t < 13.6:                                # Zara into the lens, Jules in the doorway behind her
        c = CAMS['face']
        aimcam(c, zh + Vector((-0.16 + nz(t, 9) * 0.003, -1.05 + 0.1 * ease(seg(t, 11.4, 13.6)), 0.06)), zh + Vector((0.06, 0, -0.03)), 0.05)
        keylight(zh + Vector((0.4, -1.0, 0.5)), zh, 26)
    else:                                         # CLUE: the slip on the desk, read from Zara's side
        aimcam(CAMS["clue"], Vector((SLIP_AT[0] - 0.02, SLIP_AT[1] + 0.24, 1.08)), Vector(SLIP_AT))
        keylight(Vector((SLIP_AT[0], SLIP_AT[1] + 0.5, 1.4)), Vector(SLIP_AT), 6)


ANIMATED = list(CAMS.values()) + [PAPER, HALF_L, HALF_R, SHEET, CARTON, KEY]
ENERGY = [KEY]
HIDE_KEYED = []
