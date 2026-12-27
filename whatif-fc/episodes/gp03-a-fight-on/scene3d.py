"""Group Project, Episode 3 (A: FIGHT ON, gp02's vote tied 0-0, tie-break A) — Blender scene. Set: Lecture Hall 2 (gp01/gp02, x = 460),
same moment: Kyle, Maya and Ben are standing (end of gp02). New: Kyle's phone on his table (the clue: a FINAL WARNING from the Dean's
office, Kyle's secret), and four new angles.
Shots (t in seconds, 30 fps):
  0.0-1.5   HOOK     Dev alone walks at the camera holding his SOLAR WATER FILTER board, looks into the lens at 0.25 s
  1.5-3.2   STAKE    over Marsh's shoulder on Dev at the front: "I'm not dropping it. Ask him what's inside."
  3.2-4.8   TEST     low angle on Marsh turned to Kyle: "Kyle. One question. What's inside your filter?"
  4.8-6.4   FREEZE   NEW high angle over Kyle's table (phone + cue card in the foreground): Kyle stares down: "It's, uh, sand. And solar stuff."
  6.4-8.1   ANSWER   NEW front single on Dev turned to Kyle, board in hand: "Charcoal, sand, and a UV lamp. I wired it."
  8.1-9.95  VERDICT  NEW reverse from behind Kyle: Marsh points at Group 4: "So Group 4 lied to me. All three of you fail."
  9.95-11.4 PLEA     NEW close on Maya in row 2, Ben behind: "Dev, please. If I fail, I'm out of college."
  11.4-13.6 FACE     Dev looks up into the lens (peak)
  still @18.4 CLUE   Kyle's phone on his table: DEAN'S OFFICE · FINAL WARNING: ONE MORE FAIL AND YOU'RE OUT."""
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
    ('hook', 0.0, 0.7, 1), ('hook', 0.7, 1.5, 2), ('stake', 1.5, 3.2, 2), ('test', 3.2, 4.8, 2), ('freeze', 4.8, 5.4, 1),
    ('freeze', 5.4, 6.4, 2), ('answer', 6.4, 8.1, 2), ('verdict', 8.1, 8.7, 1), ('verdict', 8.7, 9.95, 2), ('plea', 9.95, 11.4, 2),
    ('face', 11.4, 11.7, 1), ('face', 11.7, 13.6, 2)]
STILLS = [('clue', 18.4)]

DEV = dict(skin=(0.42, 0.25, 0.15), hair='short', hair_col=(0.02, 0.015, 0.012), top=(0.9, 0.28, 0.02), top_kind='hoodie',
           pants=(0.1, 0.14, 0.26), shoes=(0.93, 0.93, 0.9), height=0.98, width=0.93, seed=71, eye_col=(0.1, 0.05, 0.02))
KYLE = dict(skin='light', hair='short', hair_col=(0.28, 0.17, 0.08), top=(0.08, 0.17, 0.55), top_kind='jacket',
            pants=(0.05, 0.05, 0.06), shoes=(0.93, 0.93, 0.9), height=1.05, width=1.02, seed=72, eye_col=(0.15, 0.3, 0.45))
# Group 4's other two members (new in gp02)
MAYA = dict(skin='pale', hair='curly', hair_col=(0.42, 0.13, 0.05), top=(0.2, 0.3, 0.55), top_kind='sweater',
            pants=(0.12, 0.14, 0.2), shoes=(0.92, 0.92, 0.9), height=0.95, width=0.9, seed=73, eye_col=(0.2, 0.35, 0.2))
BEN = dict(skin='light', hair='short', hair_col=(0.12, 0.07, 0.04), top=(0.55, 0.2, 0.3), top_kind='hoodie',
           pants=(0.12, 0.14, 0.2), shoes=(0.92, 0.92, 0.9), height=1.0, width=0.98, seed=74, eye_col=(0.12, 0.08, 0.05))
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


goldM = mat('gold', (0.9, 0.7, 0.3), 0.2, metal=1.0)
paperM = mat('paper', (0.92, 0.91, 0.88), 0.8)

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
plane_img('r_scr', str(TEX / 'showscr.png'), 1.96, 1.96, SCR, strength=0.95)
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



KEY = light('key', 'AREA', 30, (RX, 0, 1.5), (1.0, 0.95, 0.88), size=1.0)
# ---------------- final-project day additions: an easel at the front for the boards
E = (RX + 1.2, 3.55)
easM = mat('easel', (0.45, 0.3, 0.16), 0.5, coat=0.2)
for (lx, ly, ry_, rx_) in ((-0.28, -0.05, 0.16, -0.12), (0.28, -0.05, -0.16, -0.12), (0.0, 0.3, 0.0, 0.3)):
    box('easLeg', (0.035, 0.035, 1.75), (E[0] + lx, E[1] + ly, 0.86), easM, rot=(rx_, ry_, 0))
box('easLedge', (0.7, 0.08, 0.03), (E[0], E[1] - 0.12, 1.02), easM)
BOARD_EASEL = (Vector((E[0], E[1] - 0.12, 1.255)), (-0.12, 0, 0))

# ---------------- people
dev = Char('dev', **DEV)
hairD = bpy.data.materials['dev_hair']
_p = hairD.node_tree.nodes['Principled BSDF']; _p.inputs['Sheen Weight'].default_value = 0.08; _p.inputs['Roughness'].default_value = 0.6
blackM = mat('glassBlk', (0.02, 0.02, 0.025), 0.3, coat=0.5)
for sx in (-1, 1):                                                                       # round black glasses
    cu = bpy.data.curves.new('dglass', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = 0.0034
    sp = cu.splines.new('NURBS'); sp.points.add(11)
    for i in range(12):
        a = i * math.pi / 6; sp.points[i].co = (0.033 * math.cos(a), 0, 0.03 * math.sin(a), 1)
    sp.use_cyclic_u = True
    g = link(bpy.data.objects.new('devGlass', cu)); cu.materials.append(blackM); g.parent = dev.head; g.location = (sx * 0.043, -0.127, 0.012)
    box('devArm', (0.004, 0.12, 0.005), (sx * 0.104, -0.065, 0.016), blackM, parent=dev.head, rot=(0, 0, -sx * 0.28))
box('devBr', (0.02, 0.004, 0.005), (0, -0.129, 0.018), blackM, parent=dev.head)

kyle = Char('kyle', **KYLE)
hairK = bpy.data.materials['kyle_hair']
for i in range(4):                                                                       # a combed-up front
    sphere('kyleQuiff', 0.045, (-0.04 + i * 0.027, -0.07 + 0.004 * i, 0.112 + 0.008 * math.sin(i)), hairK, scale=(1.2, 0.9, 0.62), rot=(0.35, 0, 0), parent=kyle.head)
box('kyleShirt', (0.13, 0.03, 0.26), (0, -0.112, 0.42), mat('kShirt', (0.92, 0.92, 0.9), 0.7), bevel=0.02, parent=kyle.chest)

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


maya = Char('maya', **MAYA)
ben = Char('ben', **BEN)

# students in the other seats (extras): (seat x, row, look); row 2's aisle seats belong to Maya and Ben
EXTRAS = []
for i, (sx, ry, kw) in enumerate((
        (2.44, 0, dict(skin='tan', hair='short', hair_col=(0.03, 0.02, 0.02), top=(0.75, 0.55, 0.15), top_kind='hoodie')),
        (1.0, 1, dict(skin='light', hair='short', hair_col=(0.5, 0.35, 0.15), top=(0.25, 0.45, 0.4), top_kind='jacket')),
        (1.0, 2, dict(skin=(0.6, 0.4, 0.28), hair='curly', hair_col=(0.08, 0.05, 0.03), top=(0.7, 0.7, 0.66), top_kind='sweater')),
        (-0.95, 2, dict(skin=(0.27, 0.15, 0.09), hair='buzz', top=(0.15, 0.4, 0.25), top_kind='jacket')),
        (-2.44, 1, dict(skin='light', hair='curly', hair_col=(0.45, 0.3, 0.12), top=(0.8, 0.8, 0.76), top_kind='sweater')),
        (1.72, 2, dict(skin='brown', hair='short', top=(0.4, 0.25, 0.5), top_kind='hoodie')))):
    ex = Char(f'ex{i}', pants=(0.12, 0.14, 0.2), width=0.93, height=0.98, seed=60 + i, **kw)
    ex.home = (RX + sx, ROWS[ry] - 0.56, 0); ex.root.location = ex.home; ex.root.rotation_euler = (0, 0, math.pi)
    ex.pose(sit=1.0, head=(0.02, 0, 0.2 - 0.08 * i), arm_l=(-0.7, 0.1, 0), arm_r=(-0.7, -0.1, 0), elbow_l=-0.8, elbow_r=-0.8, brows=0.5)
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




for _c in (dev, kyle, marsh, maya, ben):
    add_smile(_c)

# ---------------- props
BOARD = empty('board')                                            # Dev's project board (the frame-1 prop)
box('bdB', (0.6, 0.014, 0.45), (0, 0, 0), mat('foam', (0.95, 0.95, 0.93), 0.7), bevel=0.003, parent=BOARD)
plane_img('bdP', str(TEX / 'poster.png'), 0.58, 0.435, (0, -0.0078, 0), strength=0.55, parent=BOARD)
ZS = (RX - 1.0, ROWS[0] - 0.56)      # Dev's seat (front row, by the aisle)
KS = (RX - 1.72, ROWS[0] - 0.56)     # Kyle's seat beside him
MS = (RX - 1.0, ROWS[1] - 0.56)      # Maya's seat (row 2, behind Dev's)
BS = (RX - 1.72, ROWS[1] - 0.56)     # Ben's seat (row 2, behind Kyle's)
CARD_T = Vector((KS[0] + 0.12, ROWS[0] - 0.1, 0.7695))           # gp01's cue card still on Kyle's table
plane_img('cardT', str(TEX / 'card.png'), 0.15, 0.0986, tuple(CARD_T), rot=(0, 0, 0.18), strength=0.6)
STICKY_T = Vector((MS[0] - 0.14, ROWS[1] - 0.06, 0.7905))          # on top of Maya's red book          # THE CLUE: Kyle's sticky note on Maya's table
plane_img('stickyT', str(TEX / 'sticky.png'), 0.1, 0.1, tuple(STICKY_T), rot=(0, 0, -0.12), strength=0.6)
cyl('pencil', 0.005, 0.17, (ZS[0] + 0.3, ROWS[0] - 0.08, 0.773), mat('pencilY', (0.95, 0.75, 0.1), 0.4), rot=(0, math.pi / 2, 0.4))
box('devNotebook', (0.2, 0.27, 0.02), (ZS[0] - 0.05, ROWS[0] - 0.02, 0.775), mat('nbM', (0.1, 0.25, 0.45), 0.6), bevel=0.004, rot=(0, 0, -0.1))
box('mayaBook', (0.2, 0.27, 0.02), (MS[0] - 0.12, ROWS[1] - 0.02, 0.775), mat('mbM', (0.55, 0.12, 0.15), 0.6), bevel=0.004, rot=(0, 0, 0.15))
PHONE_T = Vector((KS[0] - 0.13, ROWS[0] - 0.08, 0.7735))         # THE CLUE (gp03): Kyle's phone, face up on his table
box('phoneB', (0.078, 0.158, 0.008), (PHONE_T.x, PHONE_T.y, 0.769), mat('phoneM', (0.04, 0.04, 0.05), 0.3, coat=0.6), bevel=0.003, rot=(0, 0, -0.1))
plane_img('phoneS', str(TEX / 'phone.png'), 0.07, 0.146, tuple(PHONE_T), rot=(0, 0, -0.1), strength=1.1)


CAMS = {n: camera('cam_' + n, l, fs) for n, l, fs in (('hook', 36, 2.2), ('stake', 34, 2.6), ('test', 26, 3.0), ('freeze', 22, 4.0),
        ('answer', 34, 2.6), ('verdict', 40, 3.0), ('plea', 34, 2.6), ('face', 42, 2.2), ('clue', 50, 5.6))}
CHARS = [dev, kyle, marsh, maya, ben]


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


HOLDB = dict(arm_l=(-0.45, 0.28, 0), elbow_l=-0.7, arm_r=(-0.45, -0.28, 0), elbow_r=-0.7)   # board held at the waist
SEATARMS = dict(arm_l=(-0.72, 0.1, 0), elbow_l=-0.8, arm_r=(-0.72, -0.1, 0), elbow_r=-0.8)
FOLDED = dict(arm_l=(-0.7, 0, 0.36), elbow_l=-1.4, arm_r=(-0.7, 0, -0.36), elbow_r=-1.4)
DOWN = dict(arm_l=(0.02, 0.12, 0), arm_r=(0.02, -0.12, 0), elbow_l=-0.2, elbow_r=-0.2)
D1 = (RX + 0.15, 2.7)                # Dev at the front with his board
M1 = (RX + 0.92, 2.7)                # Marsh facing him (-X)
M2 = (RX - 0.5, 3.3)                 # Marsh turned to Kyle / Group 4
KST = (KS[0], KS[1] + 0.14)          # Kyle standing in front of his chair (end of gp02)
MST = (MS[0], MS[1] + 0.14)          # Maya standing (row 2)
BST = (BS[0], BS[1] + 0.14)          # Ben standing
RZ_DEV_TO_KYLE = -0.73               # Dev at D1 facing Kyle
RZ_KYLE_TO_FRONT = math.pi - 0.45    # Kyle facing Marsh / Dev at the front
RZ_MARSH_TO_KYLE = -0.43
RZ_MARSH_TO_GROUP = -0.2
RZ_MAYA_TO_DEV = math.pi - 0.29


def board_at(holder, rz, out=0.06, up=0.1, tilt=0.0):
    mid = (wpos(holder.hand['l']) + wpos(holder.hand['r'])) / 2
    BOARD.location = mid + fwd(rz) * out + Vector((0, 0, up)); BOARD.rotation_euler = (tilt, 0, rz)


def dev_rz(t):
    if t < 1.5:
        return 0.0
    if t < 3.2:
        return math.pi / 2
    if t < 8.1:
        return RZ_DEV_TO_KYLE
    return 0.0


def state(t):
    for ex in EXTRAS:
        ex.root.location = ex.home if t < 13.6 else AWAY
    # ---------------- DEV (holds his board all the way through)
    if t < 1.5:                                   # HOOK: at the camera with the board in both hands
        k = eout(seg(t, 0.0, 0.9))
        put(dev, RX, 1.75 - 0.8 * k, 0, 0.012 * abs(math.sin(2 * math.pi * 1.8 * t)) * (1 - k))
        wp = walk_pose(t, 1.8, 0.3 * (1 - k)); wp.update(HOLDB)
        up = eout(seg(t, 0.2, 0.45))
        dev.pose(head=(0.35 - 0.4 * up, 0, 0.1 * (1 - up)), look=(0, -0.2 + 0.24 * up), brows=0.2 + 0.1 * up, brow_tilt=0.3,
                 mouth='neutral', blink=1.0 if 1.15 < t < 1.21 else 0.0, **wp)
    elif t < 3.2:                                 # STAKE: to Marsh, determined
        put(dev, D1[0], D1[1], dev_rz(t))
        dev.pose(head=(0.0, 0, 0), look=(0, 0.02), brows=0.15, brow_tilt=0.4, mouth=talk(t, 1.6, 3.1, 6.5) or 'neutral',
                 blink=1.0 if 2.7 < t < 2.76 else 0.0, **HOLDB)
    elif t < 8.1:                                 # turned to Kyle (TEST/FREEZE/ANSWER)
        put(dev, D1[0], D1[1], dev_rz(t))
        dev.pose(head=(0.02, 0, 0), look=(0, 0), brows=0.2, brow_tilt=0.45, mouth=talk(t, 6.5, 8.05, 6.5) or 'neutral',
                 blink=1.0 if (5.5 < t < 5.56 or 7.2 < t < 7.26) else 0.0, **HOLDB)
    elif t < 13.6:                                # VERDICT / PLEA / FACE: turned to the room, shaken
        put(dev, D1[0], D1[1], 0.0)
        if t < 11.4:
            dart = 1 if math.sin((t - 9.95) * 3.2) > 0 else -1
            dev.pose(head=(0.06, 0, 0.12 * dart if t > 9.95 else -0.2), look=(0.16 * dart if t > 9.95 else -0.1, 0.02), brows=0.55,
                     brow_tilt=-0.55, mouth='sad', blink=1.0 if (10.05 < t < 10.11 or 10.95 < t < 11.01) else 0.0, **HOLDB)
        else:
            up = eout(seg(t, 11.42, 11.72))
            dev.pose(head=(0.25 - 0.3 * up, 0, 0.08 * (1 - up)), look=(0.0, -0.12 + 0.15 * up), brows=0.5,
                     brow_tilt=-0.3, mouth='neutral', blink=1.0 if 12.9 < t < 12.96 else 0.0, **HOLDB)
    else:
        dev.root.location = AWAY; dev.pose()
    # ---------------- KYLE (standing at his seat, end of gp02)
    if t < 1.5 or t >= 13.6:
        kyle.root.location = AWAY; kyle.pose()
    elif t < 3.2:                                 # arms folded, smirking at Dev
        put(kyle, KST[0], KST[1], RZ_KYLE_TO_FRONT)
        kyle.pose(head=(0.04, 0, 0), look=(0, 0), brows=0.2, brow_tilt=0.3, mouth='smirk', **FOLDED)
    elif t < 4.8:                                 # TEST: put on the spot, the smirk drops
        put(kyle, KST[0], KST[1], RZ_KYLE_TO_FRONT)
        k = ease(seg(t, 3.5, 4.0))
        kyle.pose(head=(0.0, 0, 0), look=(0, 0), brows=0.2 + 0.4 * k, brow_tilt=0.3 * (1 - k) - 0.3 * k, mouth='smirk' if k < 0.5 else 'neutral',
                  arm_l=(-0.7 * (1 - k) + 0.02 * k, 0.12 * k, 0.36 * (1 - k)), elbow_l=-1.4 * (1 - k) - 0.2 * k,
                  arm_r=(-0.7 * (1 - k) + 0.02 * k, -0.12 * k, -0.36 * (1 - k)), elbow_r=-1.4 * (1 - k) - 0.2 * k)
    elif t < 6.4:                                 # FREEZE: stares down at his table (phone + cue card), stammers
        k = ease(seg(t, 4.8, 5.1))
        put(kyle, KST[0], KST[1], RZ_KYLE_TO_FRONT + (math.pi - RZ_KYLE_TO_FRONT) * k)
        g = ease(seg(t, 5.9, 6.3))
        kyle.pose(head=(0.45 * k - 0.3 * g, 0, 0.0), look=(0, -0.15 * k + 0.12 * g), brows=0.65, brow_tilt=-0.55, mouth=talk(t, 4.95, 6.3, 5.5) or 'neutral',
                  arm_l=(0.02, 0.12, 0), elbow_l=-0.2, arm_r=(-0.5 * g, -0.12, 0), elbow_r=-0.9 * g - 0.2,
                  blink=1.0 if 5.9 < t < 5.96 else 0.0)
    else:                                         # ANSWER / VERDICT / PLEA: facing the front, face falling
        put(kyle, KST[0], KST[1], RZ_KYLE_TO_FRONT)
        kyle.pose(head=(0.1 if t > 8.6 else 0.03, 0, 0), look=(0, 0), brows=0.55, brow_tilt=-0.6, mouth='sad' if t > 8.6 else 'neutral', **DOWN)
    # ---------------- MAYA and BEN (row 2, standing since gp02)
    for ch, st, i in ((maya, MST, 0), (ben, BST, 1)):
        if t < 1.5 or t >= 13.6:
            ch.root.location = AWAY; ch.pose(); continue
        if i == 0:
            if t < 9.95:                          # guilty, eyes down
                put(ch, st[0], st[1], math.pi)
                ch.pose(head=(0.14, 0, 0.05), look=(0, -0.06), brows=0.45, brow_tilt=-0.6, mouth='sad', **DOWN)
            else:                                 # PLEA: looks up at Dev, begging
                k = ease(seg(t, 9.95, 10.2))
                put(ch, st[0], st[1], math.pi + (RZ_MAYA_TO_DEV - math.pi) * k)
                ch.pose(head=(0.14 * (1 - k) - 0.03 * k, 0, 0), look=(0, 0.02), brows=0.75, brow_tilt=-0.9,
                        mouth=talk(t, 10.02, 11.55, 6.0) or 'sad', arm_l=(-0.5 * k, 0.15, 0.25 * k), elbow_l=-0.9 * k - 0.2,
                        arm_r=(-0.5 * k, -0.15, -0.25 * k), elbow_r=-0.9 * k - 0.2, blink=1.0 if 10.6 < t < 10.66 else 0.0)
        else:                                     # Ben: arms folded, then head down after the verdict
            put(ch, st[0], st[1], math.pi)
            ch.pose(head=(0.05 if t < 8.6 else 0.3, 0, -0.08), look=(0, -0.02), brows=0.35, brow_tilt=-0.4 if t > 8.6 else 0.2,
                    mouth='neutral' if t < 8.6 else 'sad', **(FOLDED if t < 8.6 else DOWN))
    # ---------------- PROF. MARSH
    if 1.5 <= t < 3.2:                            # STAKE: facing Dev
        put(marsh, M1[0], M1[1], -math.pi / 2)
        marsh.pose(head=(0.04, 0, 0), look=(0, 0), brows=0.35, mouth='neutral', blink=1.0 if 2.3 < t < 2.36 else 0.0, **DOWN)
    elif 3.2 <= t < 8.1:                          # TEST / FREEZE / ANSWER: turned to Kyle, one hand out ('one question')
        put(marsh, M2[0], M2[1], RZ_MARSH_TO_KYLE)
        g = ease(seg(t, 3.3, 3.65)) * (1 - ease(seg(t, 4.8, 5.2)))
        marsh.pose(head=(0.06, 0, 0), look=(0, 0), brows=0.5, brow_tilt=0.0, mouth=talk(t, 3.3, 4.7, 6.0) or 'neutral',
                   arm_r=(-0.55 * g, -0.1, 0), elbow_r=-0.7 * g - 0.2, arm_l=(0.02, 0.12, 0), elbow_l=-0.2,
                   blink=1.0 if 4.2 < t < 4.26 else 0.0)
    elif 8.1 <= t < 13.6:                         # VERDICT: points at Group 4
        put(marsh, M2[0], M2[1], RZ_MARSH_TO_GROUP)
        g = ease(seg(t, 8.15, 8.45)) * (1 - ease(seg(t, 9.9, 10.3)))
        marsh.pose(head=(0.08, 0, 0), look=(0, 0), brows=0.05, brow_tilt=0.45, mouth=talk(t, 8.2, 9.9, 6.0) or 'neutral',
                   arm_r=(-1.3 * g, -0.1, 0), elbow_r=-0.08 * g - 0.2 * (1 - g), arm_l=(0.02, 0.12, 0), elbow_l=-0.2,
                   blink=1.0 if 9.0 < t < 9.06 else 0.0)
    else:
        marsh.root.location = AWAY; marsh.pose()
    bpy.context.view_layer.update()
    # ---------------- PROPS
    if t < 13.6:
        board_at(dev, dev_rz(t), 0.08, -0.04, 0.1 if t < 1.5 else 0.0)
    else:
        BOARD.location = AWAY
    bpy.context.view_layer.update()
    # ---------------- CAMERAS
    dh, kh, mh, yh, bh = (wpos(c.head) for c in CHARS)
    if t < 1.5:
        c = CAMS['hook']; push = eout(seg(t, 0.15, 1.2))
        aimcam(c, Vector((RX + 0.06 + nz(t, 1) * 0.006, -0.95 + 0.3 * push, 1.3 + nz(t, 2) * 0.006)), dh + Vector((0, 0, -0.14)))
        keylight(Vector((RX + 0.5, -0.1, 1.9)), dh, 34)
    elif t < 3.2:                                 # over Marsh's shoulder (audience side) on Dev
        c = CAMS['stake']
        aimcam(c, mh + Vector((0.45 - 0.06 * ease(seg(t, 1.5, 3.2)), -0.46 + nz(t, 3) * 0.004, 0.02)), dh + Vector((0, 0, -0.12)), 0.05)
        keylight(dh + Vector((0.8, -0.7, 0.5)), dh, 30)
    elif t < 4.8:                                 # low angle on Marsh, turned to Kyle
        c = CAMS['test']
        aimcam(c, mh + Vector((-0.38 + nz(t, 5) * 0.004, -1.15 + 0.1 * ease(seg(t, 3.2, 4.8)), -0.42)), mh + Vector((0.05, 0, -0.08)))
        keylight(mh + Vector((-0.6, -1.0, 0.4)), mh, 30)
    elif t < 6.4:                                 # NEW: high over Kyle's table, the phone and the cue card in the foreground
        c = CAMS['freeze']; tg = Vector((KST[0] - 0.05, 0.95, 1.32))
        aimcam(c, Vector((KST[0] + 0.22 + nz(t, 6) * 0.004, 1.95 - 0.08 * ease(seg(t, 4.8, 6.4)), 2.05)), tg)
        c.data.dof.focus_distance = max(0.5, (kh - c.location).length)
        keylight(kh + Vector((0.5, 0.9, 0.6)), kh, 30)
    elif t < 8.1:                                 # NEW: front single on Dev turned to Kyle, board in hand
        c = CAMS['answer']; f = fwd(RZ_DEV_TO_KYLE); side = Vector((-f.y, f.x, 0))
        aimcam(c, dh + f * (1.2 - 0.1 * ease(seg(t, 6.4, 8.1))) + side * 0.22 + Vector((nz(t, 7) * 0.004, 0, -0.1)), dh + Vector((0, 0, -0.16)), 0.04)
        keylight(dh + f * 0.9 + side * 0.6 + Vector((0, 0, 0.5)), dh, 30)
    elif t < 9.95:                                # NEW: reverse from behind Kyle, Marsh points at Group 4
        c = CAMS['verdict']
        aimcam(c, Vector((RX - 1.12 + nz(t, 8) * 0.004, 0.3 + 0.15 * ease(seg(t, 8.1, 9.95)), 1.6)), mh + Vector((0.05, 0, -0.22)))
        keylight(mh + Vector((-0.4, -1.0, 0.5)), mh, 32)
    elif t < 11.4:                                # NEW: close on Maya begging, Ben behind
        c = CAMS['plea']; f = fwd(RZ_MAYA_TO_DEV); side = Vector((-f.y, f.x, 0))
        aimcam(c, yh + f * (1.35 - 0.15 * ease(seg(t, 9.95, 11.4))) + side * 0.18 + Vector((nz(t, 9) * 0.004, 0, -0.06)), yh + Vector((0, 0, -0.18)), 0.03)
        keylight(yh + f * 0.8 + side * 0.5 + Vector((0, 0, 0.5)), yh, 26)
    elif t < 13.6:                                # Dev into the lens
        c = CAMS['face']
        aimcam(c, dh + Vector((0.08 + nz(t, 10) * 0.003, -0.95 + 0.1 * ease(seg(t, 11.4, 13.6)), -0.04)), dh + Vector((0, 0, -0.05)), 0.05)
        keylight(dh + Vector((0.45, -0.9, 0.45)), dh, 28)
    else:                                         # CLUE: Kyle's phone on his table, from where he stood
        st = PHONE_T
        aimcam(CAMS['clue'], st + Vector((0.02, -0.3, 0.42)), st + Vector((0.008, 0.0, 0)))
        keylight(st + Vector((0.0, -0.3, 0.45)), st, 4)


ANIMATED = list(CAMS.values()) + [BOARD, KEY] + [e.root for e in EXTRAS]
ENERGY = [KEY]
HIDE_KEYED = []
