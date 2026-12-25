"""Group Project, Episode 1 (new story) — Blender scene. Set: Lecture Hall 2 (ak02/ak05, x = 460) on final-project day: the screen
reads FINAL PROJECTS · BEST PROJECT WINS THE SUMMER INTERNSHIP; an easel at the front for the project boards; students in the rows.
New: Dev (hero), Kyle (his team leader), Dev's SOLAR WATER FILTER board, Kyle's cue card (the clue). Prof. Marsh returns.
Shots (t in seconds, 30 fps):
  0.0-1.5   HOOK    Dev alone walks up the aisle at the camera holding the project board, looks into the lens at 0.25 s
  1.5-3.2   STAKE   over Kyle's shoulder on Dev: "Best project wins the internship. I built it."
  3.2-4.8   GRAB    NEW low two-shot from the front row: Kyle takes the board out of Dev's hands ("Relax. I'm the leader. I'll present.")
  4.8-6.4   CLAIM   NEW over Dev's shoulder from his seat: Kyle at the easel, cue card in hand ("I designed every part. Myself.")
  6.4-7.9   PRICE   NEW two-shot: Marsh shakes Kyle's hand ("Brilliant, Kyle. The internship is yours.")
  7.9-9.4   THREAT  NEW front two-shot in the front row: Kyle leans to Dev ("Say one word, I'll tell him you did nothing.")
  9.4-11.4  TORN    close on Dev, Marsh off screen: "Anyone else from Group 4?"
  11.4-13.6 FACE    Dev looks up into the lens (peak)
  still @18.4 CLUE  Kyle's cue card on his table: HOW DOES IT WORK?? -> ASK DEV"""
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
    ('hook', 0.0, 0.7, 1), ('hook', 0.7, 1.5, 2), ('stake', 1.5, 3.2, 2), ('grab', 3.2, 4.0, 1), ('grab', 4.0, 4.8, 2),
    ('claim', 4.8, 6.4, 2), ('price', 6.4, 7.9, 2), ('threat', 7.9, 9.4, 2), ('torn', 9.4, 11.4, 2), ('face', 11.4, 11.7, 1),
    ('face', 11.7, 13.6, 2)]
STILLS = [('clue', 18.4)]

DEV = dict(skin=(0.42, 0.25, 0.15), hair='short', hair_col=(0.02, 0.015, 0.012), top=(0.9, 0.28, 0.02), top_kind='hoodie',
           pants=(0.1, 0.14, 0.26), shoes=(0.93, 0.93, 0.9), height=0.98, width=0.93, seed=71, eye_col=(0.1, 0.05, 0.02))
KYLE = dict(skin='light', hair='short', hair_col=(0.28, 0.17, 0.08), top=(0.08, 0.17, 0.55), top_kind='jacket',
            pants=(0.05, 0.05, 0.06), shoes=(0.93, 0.93, 0.9), height=1.05, width=1.02, seed=72, eye_col=(0.15, 0.3, 0.45))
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



# students in the other seats (extras): (seat x, row, look)
EXTRAS = []
for i, (sx, ry, kw) in enumerate((
        (2.44, 0, dict(skin='tan', hair='short', hair_col=(0.03, 0.02, 0.02), top=(0.75, 0.55, 0.15), top_kind='hoodie')),
        (1.0, 1, dict(skin='pale', hair='curly', hair_col=(0.3, 0.12, 0.04), top=(0.2, 0.3, 0.55), top_kind='sweater')),
        (-1.72, 1, dict(skin='light', hair='short', hair_col=(0.12, 0.07, 0.04), top=(0.55, 0.2, 0.3), top_kind='hoodie')),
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


for _c in (dev, kyle, marsh):
    add_smile(_c)

# ---------------- props
BOARD = empty('board')                                            # Dev's project board (the frame-1 prop)
box('bdB', (0.6, 0.014, 0.45), (0, 0, 0), mat('foam', (0.95, 0.95, 0.93), 0.7), bevel=0.003, parent=BOARD)
plane_img('bdP', str(TEX / 'poster.png'), 0.58, 0.435, (0, -0.0078, 0), strength=0.55, parent=BOARD)
CARDH = empty('cardH')                                            # Kyle's cue card in his hand
box('cdB', (0.15, 0.003, 0.0986), (0, 0, 0), paperM, parent=CARDH)
plane_img('cdP', str(TEX / 'card.png'), 0.15, 0.0986, (0, -0.0018, 0), strength=0.6, parent=CARDH)
ZS = (RX - 1.0, ROWS[0] - 0.56)      # Dev's seat (front row, by the aisle), facing the front (+Y)
KS = (RX - 1.72, ROWS[0] - 0.56)     # Kyle's seat beside him
CARD_T = Vector((KS[0] + 0.12, ROWS[0] - 0.1, 0.7695))           # THE CLUE: the cue card left on Kyle's table, readable from his seat
plane_img('cardT', str(TEX / 'card.png'), 0.15, 0.0986, tuple(CARD_T), rot=(0, 0, 0.18), strength=0.6)
cyl('pencil', 0.005, 0.17, (ZS[0] + 0.3, ROWS[0] - 0.08, 0.773), mat('pencilY', (0.95, 0.75, 0.1), 0.4), rot=(0, math.pi / 2, 0.4))
box('devNotebook', (0.2, 0.27, 0.02), (ZS[0] - 0.05, ROWS[0] - 0.02, 0.775), mat('nbM', (0.1, 0.25, 0.45), 0.6), bevel=0.004, rot=(0, 0, -0.1))

CAMS = {n: camera('cam_' + n, l, fs) for n, l, fs in (('hook', 36, 2.2), ('stake', 34, 2.6), ('grab', 24, 3.2), ('claim', 34, 2.8),
        ('price', 24, 3.0), ('threat', 30, 2.8), ('torn', 40, 2.4), ('face', 42, 2.2), ('clue', 50, 5.6))}
CHARS = [dev, kyle, marsh]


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
D1 = (RX + 0.15, 2.7)                # Dev before the presentation, facing Kyle (+X)
K1 = (RX + 0.9, 2.7)                 # Kyle facing Dev (-X)
K2 = (RX + 0.62, 3.3)                # Kyle presenting beside the easel, facing the room (-Y)
M2 = (RX - 0.2, 3.45)                # Marsh watching him
K3 = (RX + 0.05, 3.2)                # the handshake: Kyle facing +X ...
M3 = (RX + 0.88, 3.2)                 # ... Marsh facing -X


def board_at(holder, rz, out=0.06, up=0.1, tilt=0.0):
    mid = (wpos(holder.hand['l']) + wpos(holder.hand['r'])) / 2
    BOARD.location = mid + fwd(rz) * out + Vector((0, 0, up)); BOARD.rotation_euler = (tilt, 0, rz)


def state(t):
    for ex in EXTRAS:
        ex.root.location = ex.home if t < 13.6 else AWAY
    # ---------------- DEV
    if t < 1.5:                                   # HOOK: up the aisle at the camera, the board held in both hands
        k = eout(seg(t, 0.0, 0.9))
        put(dev, RX, 1.75 - 0.8 * k, 0, 0.012 * abs(math.sin(2 * math.pi * 1.8 * t)) * (1 - k))
        wp = walk_pose(t, 1.8, 0.3 * (1 - k)); wp.update(HOLDB)
        up = eout(seg(t, 0.2, 0.45))
        dev.pose(head=(0.35 - 0.4 * up, 0, 0.1 * (1 - up)), look=(0, -0.2 + 0.24 * up), brows=0.35 + 0.2 * up, brow_tilt=-0.35,
                 mouth='neutral', blink=1.0 if 1.15 < t < 1.21 else 0.0, **wp)
    elif t < 4.8:                                 # STAKE / GRAB: facing Kyle with the board; Kyle takes it
        put(dev, D1[0], D1[1], math.pi / 2)
        if t < 3.2:
            dev.pose(head=(0.02, 0, 0), look=(0, 0.02), brows=0.45, brow_tilt=-0.25, mouth=talk(t, 1.6, 3.1, 6.5) or 'neutral',
                     blink=1.0 if 2.7 < t < 2.76 else 0.0, **HOLDB)
        else:
            g = ease(seg(t, 3.5, 3.85))
            dev.pose(head=(0.02 + 0.1 * g, 0, 0), look=(0, -0.04 * g), brows=0.45 + 0.4 * g, brow_tilt=-0.5 * g,
                     mouth='open' if 3.75 < t < 4.2 else ('sad' if t >= 4.2 else 'neutral'), blink=1.0 if 4.5 < t < 4.56 else 0.0,
                     arm_l=(-0.62 * (1 - g), 0.28 - 0.18 * g, 0), elbow_l=-0.85 * (1 - g) - 0.2, arm_r=(-0.62 * (1 - g), -0.28 + 0.18 * g, 0),
                     elbow_r=-0.85 * (1 - g) - 0.2)
    elif t < 13.6:                                # seated in the front row from CLAIM on
        put(dev, ZS[0], ZS[1], math.pi)
        arms = dict(arm_l=(-0.72, 0.1, 0), elbow_l=-0.8, arm_r=(-0.72, -0.1, 0), elbow_r=-0.8)
        if t < 7.9:                               # (CLAIM: back of his head) watching Kyle
            dev.pose(sit=1.0, head=(0.05, 0, -0.2), look=(0.1, 0.05), brows=0.5, brow_tilt=-0.6, mouth='sad', **arms)
        elif t < 9.4:                             # THREAT: Kyle at his ear; hurt, staring ahead
            dev.pose(sit=1.0, head=(0.08, 0, 0.1 * ease(seg(t, 8.3, 8.8))), look=(-0.1, -0.02), brows=0.55, brow_tilt=-0.7, mouth='sad',
                     blink=1.0 if 8.9 < t < 8.96 else 0.0, **arms)
        elif t < 11.4:                            # TORN: eyes darting between Marsh (front) and Kyle (beside him)
            dart = 1 if math.sin((t - 9.4) * 3.2) > 0 else -1
            dev.pose(sit=1.0, head=(0.04, 0, 0.12 * dart), look=(0.18 * dart, 0.04), brows=0.5, brow_tilt=-0.55, mouth='sad',
                     blink=1.0 if (10.05 < t < 10.11 or 10.95 < t < 11.01) else 0.0, **arms)
        else:                                     # FACE: looks up into the lens
            up = eout(seg(t, 11.42, 11.72))
            dev.pose(sit=1.0, head=(0.25 - 0.3 * up, 0, 0.08 * (1 - up)), look=(0.0, -0.12 + 0.15 * up), brows=0.45 + 0.1 * up,
                     brow_tilt=-0.3 + 0.45 * up, mouth='neutral', blink=1.0 if 12.9 < t < 12.96 else 0.0, **arms)
    else:
        dev.root.location = AWAY; dev.pose()
    # ---------------- KYLE
    if 1.5 <= t < 4.8:                            # facing Dev; steps in and takes the board
        st = ease(seg(t, 3.25, 3.6)); back = ease(seg(t, 3.85, 4.35))
        put(kyle, K1[0] - 0.12 * st + 0.22 * back, K1[1], -math.pi / 2)
        if t < 3.2:
            kyle.pose(head=(0.04, 0, 0), look=(0, 0), brows=0.2, brow_tilt=0.1, mouth='smirk', arm_l=(0.0, 0.12, 0), arm_r=(0, -0.12, 0),
                      elbow_l=-0.25, elbow_r=-0.25, blink=1.0 if 2.2 < t < 2.26 else 0.0)
        else:
            g = ease(seg(t, 3.3, 3.7))
            kyle.pose(head=(0.04, 0, 0.05), look=(0, 0), brows=0.3, brow_tilt=0.15, mouth=talk(t, 3.3, 4.7, 6.5) or 'smirk',
                      arm_l=(-0.62 * g + 0.22 * back, 0.28 * g, 0), elbow_l=-0.85 * g - 0.4 * back,
                      arm_r=(-0.62 * g + 0.22 * back, -0.28 * g, 0), elbow_r=-0.85 * g - 0.4 * back,
                      blink=1.0 if 4.3 < t < 4.36 else 0.0)
    elif 4.8 <= t < 6.4:                          # CLAIM: at the easel, cue card in his left hand, right hand toward the board
        put(kyle, K2[0], K2[1], 0.15)
        kyle.pose(head=(0.0, 0, 0.1 * math.sin((t - 4.8) * 2.2)), look=(0, 0), brows=0.35, brow_tilt=0.1, mouth=talk(t, 4.9, 6.3, 6.5) or 'smile',
                  arm_l=(-0.75, 0.1, 0), elbow_l=-0.9, arm_r=(-0.35, -0.55, 0), elbow_r=-0.35, blink=1.0 if 5.9 < t < 5.96 else 0.0)
    elif 6.4 <= t < 7.9:                          # PRICE: the handshake (his left hand, the camera side)
        put(kyle, K3[0], K3[1], math.pi / 2)
        sh = 0.06 * math.sin((t - 6.4) * 16) * (1 - seg(t, 7.2, 7.5))
        kyle.pose(head=(0.0, 0, 0), look=(0, 0), brows=0.4, brow_tilt=0.1, mouth='smile', arm_l=(-0.6 + sh, 0.05, 0), elbow_l=-0.3,
                  arm_r=(0.02, -0.12, 0), elbow_r=-0.2, blink=1.0 if 7.3 < t < 7.36 else 0.0)
    elif 7.9 <= t < 13.6:                         # back in his seat beside Dev
        put(kyle, KS[0], KS[1], math.pi)
        if t < 9.4:                               # THREAT: leans in to Dev's ear
            ln = ease(seg(t, 7.9, 8.25))
            kyle.pose(sit=1.0, chest=(0.08 * ln, -0.28 * ln, -0.15 * ln), head=(0.05, 0, -0.45 * ln), look=(-0.12, -0.02), brows=0.0,
                      brow_tilt=0.55, mouth=talk(t, 8.0, 9.3, 6.5) or 'smirk', arm_l=(-0.72, 0.1, 0), elbow_l=-0.8,
                      arm_r=(-0.72, -0.1, 0), elbow_r=-0.8, blink=1.0 if 9.0 < t < 9.06 else 0.0)
        else:                                     # sits back, smirking at Dev
            kyle.pose(sit=1.0, chest=(0, -0.08, 0), head=(0.04, 0, -0.35), look=(-0.1, 0), brows=0.2, brow_tilt=0.3, mouth='smirk',
                      arm_l=(-0.72, 0.1, 0), elbow_l=-0.8, arm_r=(-0.72, -0.1, 0), elbow_r=-0.8, blink=1.0 if 10.5 < t < 10.56 else 0.0)
    else:
        kyle.root.location = AWAY; kyle.pose()
    # ---------------- PROF. MARSH
    if 4.8 <= t < 6.4:                            # watching Kyle present
        put(marsh, M2[0], M2[1], 0.7)
        marsh.pose(head=(0.05, 0, 0.15), look=(0.08, 0), brows=0.3, brow_tilt=0.0, mouth='neutral',
                   arm_l=(0.05, 0.12, 0), arm_r=(0.05, -0.12, 0), elbow_l=-0.3, elbow_r=-0.3, blink=1.0 if 5.3 < t < 5.36 else 0.0)
    elif 6.4 <= t < 7.9:                          # PRICE: shakes Kyle's hand (his right hand, the camera side)
        put(marsh, M3[0], M3[1], -math.pi / 2)
        sh = 0.06 * math.sin((t - 6.4) * 16) * (1 - seg(t, 7.2, 7.5))
        marsh.pose(head=(0.04, 0, 0), look=(0, 0), brows=0.45, brow_tilt=0.0, mouth=talk(t, 6.5, 7.8, 6.0) or 'smile',
                   arm_r=(-0.6 + sh, -0.05, 0), elbow_r=-0.3, arm_l=(0.02, 0.12, 0), elbow_l=-0.2, blink=1.0 if 6.9 < t < 6.96 else 0.0)
    elif 9.4 <= t < 13.6:                         # at the front, asking the room
        put(marsh, RX + 0.3, 3.5, 0)
        marsh.pose(head=(0.04, 0, 0), brows=0.4, mouth=talk(t, 9.5, 11.2) or 'neutral', arm_l=(-0.5, 0.2, 0), elbow_l=-0.6,
                   arm_r=(0.02, -0.12, 0), elbow_r=-0.2)
    else:
        marsh.root.location = AWAY; marsh.pose()
    bpy.context.view_layer.update()
    # ---------------- PROPS
    CARDH.location = AWAY
    if t < 1.5:
        board_at(dev, 0.0, 0.08, -0.04, 0.1)
    elif t < 3.45:
        board_at(dev, math.pi / 2, 0.08, -0.04)
    elif t < 4.8:                                 # from Dev's hands into Kyle's
        k = ease(seg(t, 3.45, 3.8))
        board_at(dev, math.pi / 2, 0.08, -0.04); a = BOARD.location.copy()
        board_at(kyle, -math.pi / 2, 0.08 - 0.04 * ease(seg(t, 3.85, 4.35)), -0.04); b = BOARD.location.copy()
        BOARD.location = a.lerp(b, k); BOARD.rotation_euler = (0, 0, math.pi / 2 + math.pi * k)
    else:                                         # on the easel from CLAIM on
        BOARD.location = BOARD_EASEL[0]; BOARD.rotation_euler = BOARD_EASEL[1]
    if 4.8 <= t < 6.4:
        CARDH.location = wpos(kyle.hand['l']) + fwd(0.15) * 0.05 + Vector((0, 0, 0.05)); CARDH.rotation_euler = (0.2, 0, 0.15)
    bpy.context.view_layer.update()
    # ---------------- CAMERAS
    dh, kh, mh = (wpos(c.head) for c in CHARS)
    if t < 1.5:
        c = CAMS['hook']; push = eout(seg(t, 0.15, 1.2))
        aimcam(c, Vector((RX + 0.06 + nz(t, 1) * 0.006, -0.95 + 0.3 * push, 1.3 + nz(t, 2) * 0.006)), dh + Vector((0, 0, -0.14)))
        keylight(Vector((RX + 0.5, -0.1, 1.9)), dh, 34)
    elif t < 3.2:                                 # over Kyle's shoulder (audience side) on Dev
        c = CAMS['stake']
        aimcam(c, kh + Vector((0.45 - 0.06 * ease(seg(t, 1.5, 3.2)), -0.46 + nz(t, 3) * 0.004, 0.05)), dh + Vector((0, 0, -0.12)), 0.05)
        keylight(dh + Vector((0.8, -0.7, 0.5)), dh, 30)
    elif t < 4.8:                                 # NEW: low two-shot from the front row as Kyle takes the board
        c = CAMS['grab']; mid = (dh + kh) / 2
        aimcam(c, Vector((mid.x + 0.3 + nz(t, 4) * 0.004, 0.85 + 0.12 * ease(seg(t, 3.2, 4.8)), 1.12)), mid + Vector((0, 0, -0.3)))
        keylight(Vector((mid.x + 0.2, 1.4, 1.8)), mid, 36)
    elif t < 6.4:                                 # NEW: over Dev's shoulder from his seat on Kyle at the easel
        c = CAMS['claim']
        tg = kh * 0.75 + Vector((E[0], E[1], 1.3)) * 0.25 + Vector((-0.15, 0, -0.15))
        aimcam(c, dh + Vector((0.34 + nz(t, 5) * 0.004, -0.5 + 0.08 * ease(seg(t, 4.8, 6.4)), 0.12)), tg)
        c.data.dof.focus_distance = max(0.5, (kh - c.location).length)
        keylight(kh + Vector((0.5, -1.2, 0.5)), kh, 32)
    elif t < 7.9:                                 # NEW: the handshake, from the audience side
        c = CAMS['price']; mid = (kh + mh) / 2
        aimcam(c, Vector((mid.x + nz(t, 6) * 0.004, 1.3 + 0.1 * ease(seg(t, 6.4, 7.9)), 1.25)), mid + Vector((0, 0, -0.12)))
        keylight(Vector((mid.x + 0.3, 2.0, 1.9)), mid, 34)
    elif t < 9.4:                                 # NEW: front two-shot of the front row, Kyle leaning to Dev's ear
        c = CAMS['threat']; mid = (dh + kh) / 2
        aimcam(c, mid + Vector((0.18 + nz(t, 7) * 0.004, 1.55 - 0.1 * ease(seg(t, 7.9, 9.4)), 0.02)), mid + Vector((0, 0, -0.1)), 0.05)
        keylight(mid + Vector((0.5, 1.0, 0.6)), mid, 30)
    elif t < 11.4:                                # close on Dev, Kyle soft beside him
        c = CAMS['torn']
        aimcam(c, dh + Vector((0.32 + nz(t, 8) * 0.004, 1.15 - 0.15 * ease(seg(t, 9.4, 11.4)), -0.04)), dh + Vector((-0.05, 0, -0.08)), 0.03)
        keylight(dh + Vector((0.6, 1.0, 0.5)), dh, 28)
    elif t < 13.6:                                # Dev into the lens
        c = CAMS['face']
        aimcam(c, dh + Vector((0.08 + nz(t, 9) * 0.003, 0.95 - 0.1 * ease(seg(t, 11.4, 13.6)), -0.04)), dh + Vector((0, 0, -0.05)), 0.05)
        keylight(dh + Vector((0.45, 0.9, 0.45)), dh, 28)
    else:                                         # CLUE: the cue card on Kyle's table, from his seat
        st = CARD_T
        aimcam(CAMS['clue'], st + Vector((0.03, -0.5, 0.74)), st + Vector((0.022, -0.01, 0)))
        keylight(st + Vector((0.0, -0.4, 0.5)), st, 6)


ANIMATED = list(CAMS.values()) + [BOARD, CARDH, KEY] + [e.root for e in EXTRAS]
ENERGY = [KEY]
HIDE_KEYED = []
