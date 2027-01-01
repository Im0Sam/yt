"""Table Four, Ep 3 (A: SAY SORRY; tf02 tied 0-0, tie-break A). Blender scene. Set: Rosa's Diner by day (tf01, x = 300).
Priya says sorry. Marco holds out the ring box to Jess (it's for Friday, her birthday). Jess: sorry's not enough, don't come
Friday. Marco smirks at Priya, the ring box in BOTH hands, and Jade's phone on the table lights up: a new text from "M" + heart
(so M isn't Marco?). Jade, to Priya: "Don't. You already said sorry once."
Shots (t in seconds, 30 fps):
  0.0-1.5   HOOK    Priya ALONE walks down the aisle at the camera with the milkshake tray, looks into the lens at 0.25 s
  1.5-3.2   SORRY   NEW over Jess's shoulder on Priya, hands clasped ("Jess, I'm sorry. I got it all wrong.")
  3.2-4.8   RING    over Jess's shoulder: Marco holds out the open ring box in both hands ("It's for Friday. Your birthday, Jess.")
  4.8-6.4   BAN     NEW low front angle on Jess pointing at Priya ("Sorry's not enough. Don't come Friday.")
  6.4-8.1   BOOTH   wide from the near bench: Marco, ring box in both hands, smirks at Priya ("No hard feelings, Priya."); 7.7 s Jade's phone lights up
  8.1-9.95  TEXT    NEW top-down push-in on Jade's phone: M + heart, 5:31 PM, SHE SAID SORRY? LOL. FRIDAY. JUST US.
  9.95-11.4 HUSH    NEW over Priya's shoulder on Jade, turned to her ("Don't. You already said sorry once.")
  11.4-13.6 FACE    Priya into the lens (peak)
  still @18.4 CLUE  Marco's hands full with the ring box while the phone on the table is lit (so who is M?)"""
import sys, math, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent / 'engine3d'))
import bpy
from mathutils import Vector
from lib3d import *

TEX = HERE / 'build' / 'tex'
S = setup(res=(540, 960), samples=10)
world((0.6, 0.7, 0.85), 0.25)

SHOTS = [  # (name, start, end, frame step)
    ('hook', 0.0, 0.7, 1), ('hook', 0.7, 1.5, 2), ('sorry', 1.5, 3.2, 2), ('ring', 3.2, 4.8, 2), ('ban', 4.8, 6.4, 2),
    ('booth', 6.4, 8.1, 2), ('text', 8.1, 8.5, 1), ('text', 8.5, 9.95, 2), ('hush', 9.95, 11.4, 2), ('face', 11.4, 11.7, 1),
    ('face', 11.7, 13.6, 2)]
STILLS = [('clue', 18.4)]

PRIYA = dict(skin=(0.45, 0.27, 0.17), hair='short', hair_col=(0.02, 0.016, 0.014), top=(0.3, 0.72, 0.6), top_kind='sweater',
             pants=(0.04, 0.04, 0.05), shoes=(0.93, 0.93, 0.9), height=0.96, width=0.9, seed=81, eye_col=(0.12, 0.06, 0.02))
MARCO = dict(skin='tan', hair='short', hair_col=(0.03, 0.025, 0.02), top=(0.05, 0.05, 0.06), top_kind='jacket',
             pants=(0.33, 0.43, 0.6), shoes=(0.93, 0.93, 0.9), height=1.04, width=1.0, seed=82, eye_col=(0.1, 0.06, 0.03))
JADE = dict(skin='light', hair='curly', hair_col=(0.06, 0.04, 0.03), top=(0.75, 0.12, 0.14), top_kind='jacket',
            pants=(0.03, 0.03, 0.04), shoes=(0.92, 0.92, 0.9), height=0.95, width=0.9, seed=83, eye_col=(0.2, 0.35, 0.2))
JESS = dict(skin=(0.24, 0.13, 0.075), hair='short', hair_col=(0.025, 0.018, 0.014), top=(0.95, 0.45, 0.66), top_kind='hoodie',
            pants=(0.72, 0.72, 0.74), shoes=(0.93, 0.93, 0.9), height=0.97, width=0.9, seed=84, eye_col=(0.1, 0.05, 0.02))
ROSA = dict(skin='tan', hair='short', hair_col=(0.3, 0.28, 0.27), top=(0.4, 0.08, 0.1), top_kind='jacket', pants=(0.08, 0.08, 0.09),
            shoes=(0.05, 0.05, 0.05), height=0.95, width=1.12, seed=7, eye_col=(0.12, 0.07, 0.03))
phoneM = mat('phoneBody', (0.02, 0.02, 0.025), 0.25, coat=0.8)
AWAY = (300, -40, 0)
_PREV_ROT = {}


def wpos(o):
    return o.matrix_world.translation.copy()


def track(o, target, axis='-Y'):
    d = Vector(target) - o.location
    o.rotation_euler = d.to_track_quat(axis, 'Z').to_euler()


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


def right(rz):
    return Vector((math.cos(rz), math.sin(rz), 0))


def rz_to(p, q):
    return math.atan2(q[0] - p[0], -(q[1] - p[1]))


def mix(a, b, k):
    out = {}
    for key in a:
        va, vb = a[key], b[key]
        out[key] = tuple(x + (y - x) * k for x, y in zip(va, vb)) if isinstance(va, tuple) else va + (vb - va) * k
    return out


# =========================================================================================== ROSA'S DINER (x = 300), afternoon
RX = 300
box('r_floor', (6.2, 9.4, 0.1), (RX, 0.8, -0.05), checker_mat('rTile', (0.85, 0.84, 0.8), (0.07, 0.07, 0.08), 7, 0.22))
box('r_ceil', (6.2, 9.4, 0.1), (RX, 0.8, 3.05), mat('rCeil', (0.82, 0.78, 0.7), 0.9))
wallM = mat('rWall', (0.6, 0.48, 0.34), 0.85)
stripeM = mat('rStripe', (0.62, 0.1, 0.1), 0.5, coat=0.3)
box('r_back', (6.2, 0.15, 3.1), (RX, 5.5, 1.55), wallM)
box('r_rightA', (0.15, 5.4, 3.1), (RX + 3.05, -1.2, 1.55), wallM)
box('r_rightB', (0.15, 2.8, 3.1), (RX + 3.05, 4.1, 1.55), wallM)
box('r_rightTop', (0.15, 1.2, 1.0), (RX + 3.05, 2.1, 2.6), wallM)
box('r_doorTrim', (0.2, 1.3, 0.08), (RX + 3.0, 2.1, 2.1), stripeM)
for side_x in (RX - 3.05,):   # left wall: windows onto the bright street with posts between them
    box('r_lwLow', (0.15, 9.4, 0.85), (side_x, 0.8, 0.42), wallM)
    box('r_lwTop', (0.15, 9.4, 0.7), (side_x, 0.8, 2.75), wallM)
    for k in range(5):
        box('r_post', (0.16, 0.18, 1.6), (side_x, -3.4 + k * 2.1, 1.65), stripeM)
    plane_img('r_street', str(TEX / 'street.png'), 9.0, 1.6, (side_x - 0.3, 0.8, 1.65), rot=(math.pi / 2, 0, -math.pi / 2), strength=1.5)
box('r_stripe', (6.2, 0.02, 0.12), (RX, 5.42, 1.1), stripeM)
FY = -3.6
box('r_frontL', (3.7, 0.15, 3.1), (RX - 1.25, FY, 1.55), wallM)
box('r_frontR', (1.3, 0.15, 3.1), (RX + 2.4, FY, 1.55), wallM)
box('r_frontTop', (1.1, 0.15, 0.85), (RX + 1.2, FY, 2.65), wallM)
box('r_doorFrame', (1.2, 0.2, 0.08), (RX + 1.2, FY, 2.24), stripeM)
plane_img('r_outside', str(TEX / 'street.png'), 2.6, 2.6, (RX + 1.2, FY - 1.2, 1.3), rot=(math.pi / 2, 0, math.pi), strength=2.6)
plane_img('r_win', str(TEX / 'street.png'), 1.8, 1.1, (RX - 0.6, FY + 0.085, 1.55), rot=(math.pi / 2, 0, math.pi), strength=2.0)
light('r_door', 'AREA', 50, (RX + 1.2, FY - 0.3, 1.6), (1.0, 0.95, 0.85), size=1.2, rot=(math.radians(-90), 0, 0))
CY = 3.2
box('r_counter', (4.2, 0.6, 1.0), (RX + 0.6, CY, 0.5), mat('rCounterB', (0.55, 0.08, 0.09), 0.45, coat=0.4), bevel=0.02)
box('r_counterTop', (4.3, 0.72, 0.06), (RX + 0.6, CY, 1.03), mat('rCounterT', (0.9, 0.88, 0.84), 0.2, coat=0.6), bevel=0.01)
box('r_counterTrim', (4.25, 0.02, 0.05), (RX + 0.6, CY - 0.31, 0.95), mat('chrome', (0.8, 0.8, 0.8), 0.1, metal=1.0))
chromeM = mat('chrome2', (0.8, 0.8, 0.82), 0.12, metal=1.0); seatM = mat('rSeat', (0.6, 0.06, 0.08), 0.4, coat=0.5)
for k in range(5):
    x = RX - 0.9 + k * 0.8
    cyl('stoolP', 0.03, 0.68, (x, CY - 0.62, 0.34), chromeM)
    cyl('stoolS', 0.19, 0.08, (x, CY - 0.62, 0.72), seatM)
box('r_backCounter', (4.2, 0.5, 0.95), (RX + 0.6, 5.15, 0.48), mat('rBackC', (0.45, 0.3, 0.2), 0.6))
plane_img('r_menu', str(TEX / 'menu.png'), 1.9, 0.89, (RX + 0.4, 5.4, 2.25), strength=1.3)
box('r_menuFrame', (2.0, 0.04, 0.98), (RX + 0.4, 5.43, 2.25), mat('rMenuF', (0.2, 0.12, 0.07), 0.6))
box('r_pie', (0.6, 0.4, 0.4), (RX + 2.1, CY, 1.26), mat('glass', (0.9, 0.95, 1.0), 0.05, transmission=0.9), bevel=0.02)
for k in range(2):
    cyl('pieDish', 0.12, 0.05, (RX + 2.0 + 0.2 * k, CY, 1.1 + 0.18 * k), mat('pie', (0.75, 0.48, 0.2), 0.7))
box('r_coffee', (0.45, 0.35, 0.55), (RX - 0.9, 5.15, 1.22), mat('rCoffee', (0.15, 0.15, 0.16), 0.3, metal=0.6), bevel=0.03)
plane_img('r_staff', str(TEX / 'staff.png'), 0.8, 0.64, (RX + 2.96, 4.3, 1.75), rot=(math.pi / 2, 0, -math.pi / 2), strength=1.0)
plane_img('k_plate', str(TEX / 'kitchen.png'), 0.75, 0.18, (RX + 2.96, 2.1, 2.32), rot=(math.pi / 2, 0, -math.pi / 2), strength=1.1)
box('k_floor', (1.6, 1.4, 0.1), (RX + 3.85, 2.1, -0.05), mat('kFloor', (0.6, 0.6, 0.58), 0.3))
box('k_back', (0.1, 1.6, 2.4), (RX + 4.6, 2.1, 1.2), emissive('kBack', (0.95, 0.97, 1.0), 2.2))
light('k_light', 'AREA', 60, (RX + 3.9, 2.1, 2.1), (0.95, 0.97, 1.0), size=1.0)
doorM = mat('kDoor', (0.55, 0.08, 0.09), 0.4, coat=0.4)
portM = emissive('kPort', (0.9, 0.95, 1.0), 2.5)
for hy, sy in ((1.5, 1), (2.7, -1)):
    hg = empty('hinge', (RX + 3.0, hy, 0))
    box('kPanel', (0.05, 0.58, 1.9), (0, sy * 0.3, 1.05), doorM, bevel=0.01, parent=hg)
    box('kKick', (0.06, 0.58, 0.2), (0, sy * 0.3, 0.2), chromeM, parent=hg)
    cyl('kPort', 0.09, 0.07, (0, sy * 0.3, 1.5), portM, rot=(0, math.pi / 2, 0), parent=hg)
# table four: the window booth (table between two red benches)
BX, BY = RX - 2.25, 0.4
box('b_table', (1.0, 0.8, 0.05), (BX, BY, 0.75), mat('bTable', (0.9, 0.88, 0.84), 0.2, coat=0.6), bevel=0.01)
cyl('b_leg', 0.05, 0.72, (BX, BY, 0.37), chromeM)
for sy, nm in ((BY + 0.75, 'bBenchF'), (BY - 0.75, 'bBenchN')):
    box(nm, (1.2, 0.5, 0.45), (BX, sy, 0.225), seatM, bevel=0.04)
    box(nm + 'Back', (1.2, 0.14, 0.55), (BX, sy + (0.27 if sy > BY else -0.27), 0.72), seatM, bevel=0.05)
box('b_num', (0.12, 0.012, 0.09), (BX + 0.42, BY - 0.3, 0.82), mat('numStand', (0.15, 0.15, 0.16), 0.4))
text('b_numT', '4', 0.07, (BX + 0.42, BY - 0.307, 0.8), emissive('numE', (1.0, 0.9, 0.6), 1.2))
mugM = mat('mug', (0.92, 0.9, 0.86), 0.4)
cyl('b_mug', 0.045, 0.1, (BX - 0.3, BY + 0.26, 0.83), mugM)
cyl('b_mug2', 0.045, 0.1, (BX - 0.28, BY - 0.24, 0.83), mugM)
# a two-top by the aisle where Priya puts the tray down
box('t2_top', (0.7, 0.7, 0.04), (RX - 0.05, -0.5, 0.75), mat('t2M', (0.9, 0.88, 0.84), 0.2, coat=0.6), bevel=0.01)
cyl('t2_leg', 0.04, 0.72, (RX - 0.05, -0.5, 0.37), chromeM)
# diner lights: warm pendants + daylight from the window side
for (lx, ly) in ((RX - 1.5, -2.0), (RX + 0.8, -1.0), (RX - 2.2, 0.4), (RX + 0.6, 2.4), (RX - 0.6, 3.8), (RX + 1.9, 3.8)):
    cyl('pend', 0.16, 0.18, (lx, ly, 2.7), emissive('pendE', (1.0, 0.82, 0.55), 6.0), r2=0.06)
    light('r_pend', 'AREA', 38, (lx, ly, 2.6), (1.0, 0.85, 0.65), size=0.6)
SUN = light('r_sun', 'AREA', 110, (RX - 2.7, 0.8, 1.7), (1.0, 0.96, 0.9), size=4.0, rot=(0, math.radians(-90), 0))
light('r_fill', 'AREA', 28, (RX + 2.6, -1.5, 2.0), (0.85, 0.9, 1.0), size=2.0, rot=(math.radians(60), 0, math.radians(135)))
light('r_fill2', 'AREA', 22, (RX + 0.5, 0.2, 2.4), (1.0, 0.95, 0.88), size=2.0, rot=(math.radians(30), 0, 0))
KEY = light('key', 'AREA', 0, (RX, 0, 1.5), (1.0, 0.95, 0.88), size=0.8)

# =========================================================================================== people
apronW = mat('apronM', (0.94, 0.93, 0.9), 0.85, sheen=0.3)
priya = Char('priya', **PRIYA)
hairP = bpy.data.materials['priya_hair']
_p = hairP.node_tree.nodes['Principled BSDF']; _p.inputs['Sheen Weight'].default_value = 0.08; _p.inputs['Roughness'].default_value = 0.6
box('priyaLong', (0.25, 0.08, 0.36), (0, 0.075, -0.13), hairP, bevel=0.04, subsurf=1, parent=priya.head)      # long hair down her back
for sx in (-1, 1):                                                                        # long side locks past the jaw
    box('priyaSide', (0.035, 0.075, 0.27), (sx * 0.117, 0.02, -0.1), hairP, bevel=0.015, subsurf=1, parent=priya.head)
# box('priyaBand', (0.25, 0.03, 0.03), (0, -0.02, 0.118), mat('bandYel', (0.95, 0.75, 0.1), 0.5), bevel=0.012, rot=(-0.5, 0, 0), parent=priya.head)
for i in range(4):                                                                        # a side-swept fringe
    sphere('priyaFringe', 0.048, (0.06 - i * 0.03, -0.084 + 0.004 * i, 0.09 - 0.012 * i), hairP, scale=(1.25, 0.7, 0.55), rot=(0.5, 0.0, 0.3), parent=priya.head)
goldM = mat('gold', (0.9, 0.7, 0.3), 0.2, metal=1.0)
for sx in (-1, 1):
    sphere('priyaStud', 0.009, (sx * 0.115, -0.005, -0.045), goldM, parent=priya.head)
box('priyaApron', (0.4, 0.025, 0.3), (0, -0.13, 0.03), apronW, bevel=0.02, parent=priya.chest)
box('priyaTag', (0.07, 0.008, 0.03), (0.1, -0.142, 0.42), mat('tagM', (0.75, 0.15, 0.15), 0.4), parent=priya.chest)

marco = Char('marco', **MARCO)
hairM = bpy.data.materials['marco_hair']
_p = hairM.node_tree.nodes['Principled BSDF']; _p.inputs['Sheen Weight'].default_value = 0.08; _p.inputs['Roughness'].default_value = 0.6
for i in range(4):                                                                        # a combed-up front
    sphere('marcoQuiff', 0.045, (-0.04 + i * 0.027, -0.07 + 0.004 * i, 0.112 + 0.008 * math.sin(i)), hairM, scale=(1.2, 0.9, 0.62), rot=(0.35, 0, 0), parent=marco.head)
box('marcoTee', (0.13, 0.03, 0.26), (0, -0.112, 0.42), mat('teeW', (0.94, 0.94, 0.92), 0.7), bevel=0.02, parent=marco.chest)

jade = Char('jade', **JADE)
for sx in (-1, 1):                                                                        # gold hoops
    cyl('jadeHoop', 0.02, 0.004, (sx * 0.118, -0.005, -0.06), goldM, rot=(0, math.pi / 2, 0), parent=jade.head, verts=16)

rosa = Char('rosa', **ROSA)
box('apron', (0.4, 0.025, 0.58), (0, -0.13, 0.12), apronW, bevel=0.02, parent=rosa.chest)
box('apronTop', (0.26, 0.022, 0.18), (0, -0.128, 0.45), apronW, bevel=0.01, parent=rosa.chest)
box('rosaTag', (0.08, 0.008, 0.035), (0.1, -0.142, 0.47), mat('tagM2', (0.75, 0.15, 0.15), 0.4), parent=rosa.chest)
sphere('rosaBun', 0.065, (0, 0.11, 0.07), mat('rosaBunM', (0.3, 0.28, 0.27), 0.55, sheen=0.5), parent=rosa.head)


def add_smile(ch):
    cu = bpy.data.curves.new(ch.name + '_m_smile', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = 0.0034; cu.bevel_resolution = 2
    sp = cu.splines.new('BEZIER'); sp.bezier_points.add(2)
    for i, (x, z) in enumerate(((-0.032, 0.009), (0, -0.007), (0.032, 0.009))):
        bp = sp.bezier_points[i]; bp.co = (x, 0, z); bp.handle_left_type = bp.handle_right_type = 'AUTO'
    o = link(bpy.data.objects.new(ch.name + '_mouth_smile', cu)); cu.materials.append(bpy.data.materials[ch.name + '_lip'])
    o.parent = ch.head; o.location = (0, -0.112, -0.068)
    o.scale = (0.0001, 0.0001, 0.0001)
    ch.mouths['smile'] = o


for _c in (priya, marco, jade, rosa):
    add_smile(_c)

# =========================================================================================== props
shakeM = mat('shake', (0.95, 0.5, 0.62), 0.12, coat=1.0, sss=0.15)
creamM = mat('cream', (0.97, 0.96, 0.93), 0.6, sss=0.2)
cherryM = mat('cherry', (0.75, 0.02, 0.04), 0.15, coat=0.8)
glassM = mat('shakeGlass', (0.9, 0.95, 1.0), 0.05, transmission=0.85)
strawM = mat('straw', (0.95, 0.2, 0.25), 0.4)
TRAY = empty('tray')
cyl('trayD', 0.2, 0.014, (0, 0, 0), mat('trayM', (0.72, 0.72, 0.74), 0.2, metal=0.9), parent=TRAY, verts=32)
for k, sx in enumerate((-0.07, 0.07)):
    cyl('shakeIn', 0.042, 0.17, (sx, 0.01 * k, 0.093), shakeM, parent=TRAY, r2=0.03)
    sphere('shakeCr', 0.042, (sx, 0.01 * k, 0.18), creamM, scale=(1, 1, 0.7), parent=TRAY)
    sphere('shakeCh', 0.013, (sx, 0.01 * k, 0.215), cherryM, parent=TRAY)
    cyl('shakeSt', 0.005, 0.16, (sx + 0.015, 0.01 * k, 0.23), strawM, rot=(0, 0.2, 0), parent=TRAY)
T2_TRAY = (RX - 0.1, -0.5, 0.775)


def held_phone(name, tex):
    """A phone whose screen faces local -Y."""
    p = empty(name)
    box(name + 'B', (0.075, 0.009, 0.155), (0, 0, 0), phoneM, bevel=0.008, parent=p)
    plane_img(name + 'Scr', str(TEX / tex), 0.068, 0.147, (0, -0.0056, 0), rot=(math.pi / 2, 0, 0), parent=p, strength=1.3)
    return p


PHONE = held_phone('phoneP', 'call_jess.png')
GLOW = light('glow', 'AREA', 0, (0, 0, 0), (0.85, 0.95, 1.0), size=0.15)
# THE CLUE: a little white gift bag on table four, a red ring box peeking out, a tag FOR J (heart)
BAG = empty('bag', (BX + 0.42, BY + 0.28, 0.775))
BAG.rotation_euler = (0, 0, 0.55)
bagM = mat('bagM', (0.95, 0.94, 0.92), 0.7)
box('bagB', (0.13, 0.08, 0.14), (0, 0, 0.07), bagM, bevel=0.004, parent=BAG)
box('bagStripe', (0.132, 0.082, 0.018), (0, 0, 0.115), mat('bagGold', (0.85, 0.65, 0.25), 0.3, metal=0.6), parent=BAG)
for sx in (-0.035, 0.035):
    box('bagHandle', (0.006, 0.004, 0.06), (sx, 0, 0.165), mat('bagH', (0.85, 0.65, 0.25), 0.5), rot=(0, 0, 0), parent=BAG)
box('bagHandleT', (0.076, 0.004, 0.006), (0, 0, 0.195), mat('bagH2', (0.85, 0.65, 0.25), 0.5), parent=BAG)
velvetM = mat('velvet', (0.6, 0.02, 0.05), 0.55, sheen=0.8)
plane_img('bagTag', str(TEX / 'tag.png'), 0.075, 0.049, (-0.02, -0.0425, 0.06), rot=(math.pi / 2 - 0.05, 0, -0.1), parent=BAG, strength=0.7, emit=False)
cyl('tagString', 0.0015, 0.06, (-0.04, -0.041, 0.11), mat('strG', (0.85, 0.65, 0.25), 0.5), rot=(0.3, 0, 0.4), parent=BAG)


CAMS = {n: camera('cam_' + n, l, fs) for n, l, fs in (('hook', 36, 2.2), ('sorry', 32, 2.4), ('ring', 30, 2.6), ('ban', 26, 2.6),
        ('booth', 20, 2.8), ('text', 40, 4.0), ('hush', 32, 2.4), ('face', 40, 2.2), ('clue', 20, 3.2))}

# Jess: high ponytail + scrunchie, small silver studs
jess = Char('jess', **JESS)
hairJ = bpy.data.materials['jess_hair']
_p = hairJ.node_tree.nodes['Principled BSDF']; _p.inputs['Sheen Weight'].default_value = 0.08; _p.inputs['Roughness'].default_value = 0.6
sphere('jessBunBase', 0.05, (0, 0.09, 0.11), hairJ, scale=(1.0, 0.9, 0.9), parent=jess.head)
cyl('jessScrunch', 0.032, 0.03, (0, 0.115, 0.135), mat('scrunch', (1.0, 0.85, 0.2), 0.6, sheen=0.5), rot=(0.9, 0, 0), parent=jess.head)
box('jessTail', (0.07, 0.06, 0.26), (0, 0.15, 0.02), hairJ, bevel=0.03, subsurf=1, rot=(0.35, 0, 0), parent=jess.head)
for sx in (-1, 1):
    sphere('jessStud', 0.008, (sx * 0.115, -0.005, -0.045), mat('silver', (0.85, 0.85, 0.88), 0.2, metal=1.0), parent=jess.head)
add_smile(jess)

# the open ring box (Marco holds it out), and Jade's phone face up on the table: dark, then lit with M's new text (THE CLUE)
RING = empty('ringbox')
box('rbBase', (0.06, 0.055, 0.03), (0, 0, 0.0), velvetM, bevel=0.008, parent=RING)
box('rbLid', (0.06, 0.012, 0.05), (0, 0.03, 0.035), velvetM, bevel=0.006, rot=(-0.25, 0, 0), parent=RING)
box('rbPad', (0.05, 0.045, 0.006), (0, 0, 0.016), mat('rbPadM', (0.95, 0.93, 0.9), 0.6), parent=RING)
cyl('rbRing', 0.013, 0.005, (0, -0.002, 0.03), goldM, rot=(math.pi / 2, 0, 0), parent=RING, verts=24)
sphere('rbGem', 0.007, (0, -0.002, 0.045), mat('gem', (0.95, 0.97, 1.0), 0.02, coat=1.0, transmission=0.6), parent=RING)
JPH = empty('jadePhone', (BX + 0.1, BY - 0.05, 0.781))
JPH.rotation_euler = (0, 0, 0.35)
box('jpB', (0.075, 0.155, 0.009), (0, 0, 0), phoneM, bevel=0.008, parent=JPH)
SCR_OFF = plane_img('jpScrOff', str(TEX / 'phone_off.png'), 0.068, 0.147, (0, 0, 0.0056), rot=(0, 0, 0), parent=JPH, strength=0.2)
SCR_ON = plane_img('jpScrOn', str(TEX / 'jade_phone2.png'), 0.068, 0.147, (0, 0, 0.0057), rot=(0, 0, 0), parent=JPH, strength=1.4)
PGLOW = light('phoneGlow', 'AREA', 0, (BX + 0.1, BY - 0.05, 0.86), (0.8, 0.85, 1.0), size=0.12)
CHARS = [priya, marco, jade, jess, rosa]
LIT_AT = 7.7


def aimcam(cam, loc, target, dof_off=0.0):
    cam.location = Vector(loc)
    aim(cam, target)
    if cam.name in _PREV_ROT:
        e = cam.rotation_euler.copy(); e.make_compatible(_PREV_ROT[cam.name]); cam.rotation_euler = e
    _PREV_ROT[cam.name] = cam.rotation_euler.copy()
    cam.data.dof.focus_distance = max(0.25, (Vector(target) - cam.location).length - dof_off)


def put(ch, x, y, rz=0.0, z=0.0):
    ch.root.location = (x, y, z); ch.root.rotation_euler = (0, 0, rz)


HOLDT = dict(arm_l=(-0.55, 0.3, 0), elbow_l=-0.85, arm_r=(-0.55, -0.3, 0), elbow_r=-0.85)   # tray at the waist
DOWN = dict(arm_l=(0.02, 0.12, 0), arm_r=(0.02, -0.12, 0), elbow_l=-0.2, elbow_r=-0.2)
CLASP = dict(arm_l=(-0.35, 0, 0.3), elbow_l=-0.9, arm_r=(-0.35, 0, -0.3), elbow_r=-0.9)
TABLE_ARMS = dict(arm_r=(-0.7, -0.1, 0), elbow_r=-0.85, arm_l=(-0.7, 0.1, 0), elbow_l=-0.85)
RINGHOLD = dict(arm_l=(-1.05, 0.0, 0.3), elbow_l=-0.55, arm_r=(-1.05, 0.0, -0.3), elbow_r=-0.55)   # box held out in both hands

SEAT_J = (BX + 0.08, BY - 0.64)       # Jade on the near bench
JB = (BX + 1.02, BY - 0.12)           # Jess at the aisle end of table four
RZ_J_BOOTH = rz_to(JB, (BX, BY + 0.1))
MS = (BX + 0.78, BY + 0.85)           # Marco on his feet at the aisle end of his bench
RZ_M_J = rz_to(MS, JB)
RZ_J_M = rz_to(JB, MS)
PB = (BX + 1.72, BY - 0.98)           # Priya behind Jess
RZ_J_P = rz_to(JB, PB)
RZ_P_J = rz_to(PB, JB)
RZ_M_P = rz_to(MS, PB)
JB2 = (BX + 1.2, BY + 0.62)          # Jess steps over to Marco after the ban
RZ_J2_M = rz_to(JB2, MS)
RZ_P_M = rz_to(PB, MS)
RZ_P_JADE = rz_to(PB, SEAT_J)
RZ_JADE_P = rz_to(SEAT_J, PB)
RZ_TURN = 0.9                         # FACE: she turns from the booth to the lens
RZ_JADE = math.pi - 0.75              # Jade turned towards the aisle


def state(t):
    clue = t >= 18.0
    if clue:
        t = 7.95                          # the clue still: the moment the phone lights, Marco's hands full
    TRAY.location = AWAY; PHONE.location = AWAY; RING.location = AWAY; GLOW.data.energy = 0
    lit = t >= LIT_AT and t < 13.6
    SCR_ON.hide_render = not lit; SCR_OFF.hide_render = lit
    PGLOW.data.energy = 0.6 if lit else 0.0
    booth_shot = 6.4 <= t < 11.4
    SUN.data.energy = 18 if booth_shot else (45 if 1.5 <= t < 6.4 else 110)
    bpy.data.objects['r_door'].data.energy = 50
    # ---------------- PRIYA
    if t < 1.5:                                   # HOOK: walks at the camera with the tray, looks up into the lens
        k = eout(seg(t, 0.0, 0.95))
        put(priya, RX + 0.3, 2.0 - 0.85 * k, 0, 0.012 * abs(math.sin(2 * math.pi * 1.8 * t)) * (1 - k))
        wp = walk_pose(t, 1.8, 0.3 * (1 - k)); wp.update(HOLDT)
        up = eout(seg(t, 0.2, 0.45))
        priya.pose(head=(0.35 - 0.4 * up, 0, 0.1 * (1 - up)), look=(0, -0.2 + 0.24 * up), brows=0.5 + 0.3 * up, brow_tilt=-0.7 * up,
                   mouth='open' if 0.5 < t < 1.2 else 'sad', blink=1.0 if 1.2 < t < 1.26 else 0.0, **wp)
    elif t < 4.8:                                 # SORRY / RING: behind Jess, hands clasped
        put(priya, PB[0], PB[1], RZ_P_J)
        priya.pose(head=(0.12, 0, 0), look=(0, 0.0), brows=0.85, brow_tilt=-0.9, mouth=talk(t, 1.62, 3.1, 6.5) or 'sad',
                   blink=1.0 if 2.95 < t < 3.0 else 0.0, **CLASP)
    elif t < 6.4:                                 # BAN: off screen (low front shot on Jess)
        priya.root.location = AWAY; priya.pose()
    elif t < 11.4:                                # BOOTH / TEXT / HUSH: turns to Jade and the lit phone
        rz = RZ_P_M + (RZ_P_JADE - RZ_P_M) * eout(seg(t, 7.8, 8.3))
        put(priya, PB[0], PB[1], rz)
        priya.pose(head=(0.28, 0, 0), look=(0, -0.05), brows=0.9, brow_tilt=-0.5, mouth='sad',
                   blink=1.0 if 10.7 < t < 10.76 else 0.0, **CLASP)
    elif t < 13.6:                                # FACE: turns from the booth to the lens
        put(priya, PB[0], PB[1], RZ_P_JADE + (RZ_P_J + RZ_TURN - RZ_P_JADE) * eout(seg(t, 11.4, 11.62)))
        up = eout(seg(t, 11.42, 11.72))
        priya.pose(head=(0.18 - 0.2 * up, 0, -0.1 * (1 - up)), look=(0, -0.08 + 0.1 * up), brows=0.85, brow_tilt=-0.9,
                   mouth='sad', blink=1.0 if 12.9 < t < 12.96 else 0.0, **CLASP)
    else:
        priya.root.location = AWAY; priya.pose()
    # ---------------- JESS
    if 1.5 <= t < 3.2:                            # SORRY: facing Priya, arms folded-ish (down), cold
        put(jess, JB[0], JB[1], RZ_J_P)
        jess.pose(head=(0.0, 0, 0), look=(0, 0), brows=0.2, brow_tilt=0.9, mouth='neutral', blink=1.0 if 2.2 < t < 2.26 else 0.0, **DOWN)
    elif 3.2 <= t < 4.8:                          # RING: turned to Marco
        put(jess, JB[0], JB[1], RZ_J_M)
        jess.pose(head=(0.1, 0, 0), look=(0, -0.05), brows=0.7, brow_tilt=-0.2, mouth='open', **DOWN)
    elif 4.8 <= t < 6.4:                          # BAN: turns back on Priya, points
        put(jess, JB[0], JB[1], RZ_J_P)
        jess.pose(head=(0.05, 0, 0), look=(0, 0), brows=0.15, brow_tilt=1.0, mouth=talk(t, 4.9, 6.25, 6.5) or 'neutral',
                  arm_r=(-1.35, 0, 0.12), elbow_r=-0.1, arm_l=(0.02, 0.12, 0), elbow_l=-0.3, blink=1.0 if 5.9 < t < 5.96 else 0.0)
    elif 6.4 <= t < 13.6:                         # BOOTH on: next to Marco, looking at the ring, smiling
        put(jess, JB2[0], JB2[1], RZ_J2_M)
        jess.pose(head=(0.15, 0, 0), look=(0, -0.05), brows=0.6, brow_tilt=-0.1, mouth='smile', blink=1.0 if 9.0 < t < 9.06 else 0.0,
                  **CLASP)
    else:
        jess.root.location = AWAY; jess.pose()
    # ---------------- MARCO and JADE at table four
    if 1.5 <= t < 13.6:
        if t < 3.2:
            put(marco, MS[0], MS[1], RZ_M_J)
            marco.pose(head=(0.1, 0, -0.2), look=(0, -0.05), brows=0.6, brow_tilt=-0.4, mouth='neutral', **DOWN)
        elif t < 6.4:
            put(marco, MS[0], MS[1], RZ_M_J)
            marco.pose(head=(0.12, 0, 0), look=(0, 0), brows=0.7, brow_tilt=-0.5, mouth=talk(t, 3.3, 4.7, 6.5) or 'smile',
                       blink=1.0 if 4.2 < t < 4.26 else 0.0, **RINGHOLD)
        else:
            rz = RZ_M_J + (RZ_M_P - RZ_M_J) * eout(seg(t, 6.4, 6.7))
            put(marco, MS[0], MS[1], rz)
            marco.pose(head=(0.05, 0, 0.1), look=(0.02, 0), brows=0.35, brow_tilt=0.3, mouth=talk(t, 6.5, 7.6, 6.5) or 'smile',
                       blink=1.0 if 7.9 < t < 7.96 else 0.0, **RINGHOLD)
    else:
        marco.root.location = AWAY; marco.pose()
    if 1.5 <= t < 13.6:
        if t < 7.8:
            put(jade, SEAT_J[0], SEAT_J[1], RZ_JADE)
            jade.pose(sit=1.0, head=(0.0, 0, 0.1), look=(0, 0.02), brows=0.6, brow_tilt=0.2, mouth='smile',
                      blink=1.0 if 5.0 < t < 5.06 else 0.0, **TABLE_ARMS)
        else:
            k = eout(seg(t, 7.8, 8.2))
            put(jade, SEAT_J[0], SEAT_J[1], RZ_JADE + (RZ_JADE_P - RZ_JADE) * eout(seg(t, 9.9, 10.2)))
            look_down = 1.0 - eout(seg(t, 9.9, 10.2))
            jade.pose(sit=1.0, head=(0.45 * k * look_down, 0, (-0.5 * k) * look_down), look=(0, -0.1 * k * look_down),
                      brows=0.75, brow_tilt=-0.4 * look_down + 0.6 * (1 - look_down),
                      mouth=talk(t, 10.05, 11.3, 6.5) or 'neutral', blink=1.0 if 11.0 < t < 11.06 else 0.0, **TABLE_ARMS)
    else:
        jade.root.location = AWAY; jade.pose()
    # ---------------- ROSA behind the counter (background)
    if t < 13.6:
        put(rosa, RX + 0.6, CY + 0.62, 0.0)
        rosa.pose(chest=(0.18, 0, 0), head=(0.25, 0, 0.2), look=(0, -0.2), brows=0.4, mouth='neutral',
                  arm_r=(-0.85, -0.15, 0), elbow_r=-0.5, arm_l=(-0.85, 0.15, 0), elbow_l=-0.5)
    else:
        rosa.root.location = AWAY; rosa.pose()
    bpy.context.view_layer.update()
    # ---------------- PROPS
    if t < 1.5:
        mid = (wpos(priya.hand['l']) + wpos(priya.hand['r'])) / 2
        TRAY.location = mid + fwd(0) * 0.07 + Vector((0, 0, -0.02)); TRAY.rotation_euler = (0, 0, 0)
    elif t < 13.6:
        TRAY.location = T2_TRAY; TRAY.rotation_euler = (0, 0, 0.3)
    if 3.2 <= t < 13.6:
        mid = (wpos(marco.hand['l']) + wpos(marco.hand['r'])) / 2
        RING.location = mid + Vector((0, 0, 0.015)); RING.rotation_euler = (0.2, 0, marco.root.rotation_euler[2] + math.pi)
    elif 1.5 <= t < 3.2:
        RING.location = (BX + 0.25, BY - 0.05, 0.79); RING.rotation_euler = (0, 0, -0.8)
    bpy.context.view_layer.update()
    # ---------------- CAMERAS
    ph, mh, jh, sh = wpos(priya.head), wpos(marco.head), wpos(jade.head), wpos(jess.head)
    pl = Vector(JPH.location)
    if clue:                              # the booth shot's framing at 7.95 s: Marco's full hands + the lit phone
        b = fwd(RZ_P_M); r = right(RZ_P_M)
        aimcam(CAMS['clue'], ph - b * 0.45 + r * 0.32 + Vector((0, 0, -0.05)), mh * 0.5 + pl * 0.5 + Vector((0, 0, -0.05)))
        return
    if t < 1.5:
        push = eout(seg(t, 0.1, 1.2))
        aimcam(CAMS['hook'], ph + Vector((0.04 + nz(t, 1) * 0.006, -1.95 + 0.3 * push, -0.12 + nz(t, 2) * 0.006)), ph + Vector((0, 0, -0.04)), 0.03)
    elif t < 3.2:
        b = fwd(RZ_J_P); r = right(RZ_J_P)
        aimcam(CAMS['sorry'], sh - b * 0.55 + r * 0.3 + Vector((nz(t, 3) * 0.004, 0, -0.04)), ph + Vector((0, 0, -0.12)))
    elif t < 4.8:
        b = fwd(RZ_J_M); r = right(RZ_J_M)
        aimcam(CAMS['ring'], sh - b * 0.6 - r * 0.45 + Vector((nz(t, 4) * 0.004, 0, 0.04)), mh * 0.55 + wpos(RING) * 0.45)
        CAMS['ring'].data.dof.focus_distance = (mh - CAMS['ring'].location).length
    elif t < 6.4:
        f = fwd(RZ_J_P); r = right(RZ_J_P)
        aimcam(CAMS['ban'], sh + f * (1.05 - 0.1 * ease(seg(t, 4.8, 6.4))) + r * 0.2 + Vector((nz(t, 5) * 0.004, 0, -0.42)), sh + Vector((0, 0, -0.1)))
    elif t < 8.1:
        b = fwd(RZ_P_M); r = right(RZ_P_M)
        aimcam(CAMS['booth'], ph - b * 0.45 + r * 0.32 + Vector((nz(t, 6) * 0.004, 0, -0.05)), mh * 0.6 + pl * 0.4 + Vector((0, 0, 0.0)))
        CAMS['booth'].data.dof.focus_distance = (mh - CAMS['booth'].location).length
    elif t < 9.95:
        push = eout(seg(t, 8.1, 9.6))
        aimcam(CAMS['text'], pl + Vector((0.07, -0.16 + 0.03 * push, 0.56 - 0.13 * push)), pl + Vector((0.045, -0.07, 0.0)))
    elif t < 11.4:
        b = fwd(RZ_P_JADE); r = right(RZ_P_JADE)
        aimcam(CAMS['hush'], ph - b * 0.5 + r * 0.3 + Vector((nz(t, 9) * 0.004, 0, -0.05)), jh + Vector((0, 0, -0.1)))
    elif t < 13.6:
        f = fwd(RZ_P_J + RZ_TURN)
        aimcam(CAMS['face'], ph + f * (1.2 - 0.1 * ease(seg(t, 11.4, 13.6))) + Vector((nz(t, 10) * 0.003, 0, -0.06)), ph + Vector((0, 0, -0.08)), 0.05)


ANIMATED = list(CAMS.values()) + [TRAY, PHONE, GLOW, RING]
ENERGY = [SUN, GLOW, KEY, PGLOW, bpy.data.objects['r_door']]
HIDE_KEYED = [SCR_ON, SCR_OFF]
