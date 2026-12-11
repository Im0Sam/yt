"""Last $100, Episode 5 (lh04's vote tied 0-0, tie-break A: SERVE HIM) — Blender scene. Rendered by tools/render3d.py.
All in Rosa's Diner (set copied from lh04, x = 300) plus a new kitchen doorway with swing doors on the right wall.
Shots (t in seconds, 30 fps):
  0.0-1.5   HOOK    Eli (waiter's apron) walks down the aisle at the camera with a plate and the coffee pot; at 0.25 s his
                    head snaps up into the lens while the camera rushes in
  1.5-3.0   ORDER   over Eli's shoulder at the booth: Trent films him, crew laughing ("Smile, waiter. You're viral again.")
  3.0-4.5   SERVE   low front angle: Eli sets the plate down, calm ("Enjoy your meal.")
  4.5-6.0   SPILL   low on the table: Trent flicks his mug over, coffee spreads toward Eli ("Oops. Clean it up.")
  6.0-7.4   JAW     tight on Eli's face, jaw set, saying nothing
  7.4-8.9   KITCHEN the kitchen doors bang open: Jay (white apron + cook cap, towel) strides out at the camera (new)
  8.9-10.3  JAY     Trent's face as Jay wipes the table beside Eli ("Jay? You work here?")
  10.3-11.4 PHONE   the booth empty, Trent's phone left on the bench, red REC light still blinking (new)
  11.4-13.6 FACE    Eli holding Trent's phone (screen to him, its light on his face) looks into the lens (peak)
  still @18.4 CLUE  close on the phone on the bench: the REC light is still on (it filmed the spill)"""
import sys, math, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent / 'engine3d'))
import bpy
from mathutils import Vector
from lib3d import *

TEX = HERE / 'build' / 'tex'
S = setup(res=(540, 960), samples=10)
world((0.008, 0.01, 0.016), 1.0)

SHOTS = [  # (name, start, end, frame step)
    ('hook', 0.0, 0.7, 1), ('hook', 0.7, 1.5, 2), ('order', 1.5, 3.0, 2), ('serve', 3.0, 4.5, 2), ('spill', 4.5, 4.7, 2),
    ('spill', 4.7, 5.0, 1), ('spill', 5.0, 6.0, 2), ('jaw', 6.0, 7.4, 2), ('kitchen', 7.4, 7.67, 1), ('kitchen', 7.67, 8.9, 2),
    ('jay', 8.9, 10.3, 2), ('phone', 10.3, 11.4, 2), ('face', 11.4, 11.7, 1), ('face', 11.7, 13.6, 2)]
STILLS = [('clue', 18.4)]

ELI = dict(skin='brown', hair='curly', top=(0.33, 0.34, 0.36), pants=(0.16, 0.22, 0.34), shoes=(0.42, 0.42, 0.4), worn_shoes=True, seed=3)
TRENT = dict(skin='pale', hair='swoop', hair_col=(0.55, 0.42, 0.18), top=(0.08, 0.16, 0.1), top_kind='jacket', pants=(0.03, 0.03, 0.035),
             shoes=(0.92, 0.92, 0.9), height=1.07, width=1.1, seed=5, eye_col=(0.15, 0.3, 0.35))
ROSA = dict(skin='tan', hair='short', hair_col=(0.3, 0.28, 0.27), top=(0.4, 0.08, 0.1), top_kind='jacket', pants=(0.08, 0.08, 0.09),
            shoes=(0.05, 0.05, 0.05), height=0.95, width=1.12, seed=7, eye_col=(0.12, 0.07, 0.03))
JAY = dict(skin='light', hair='buzz', hair_col=(0.09, 0.05, 0.025), top=(0.05, 0.08, 0.2), sleeves=(0.8, 0.76, 0.66), top_kind='jacket',
           pants=(0.55, 0.47, 0.34), shoes=(0.9, 0.9, 0.88), height=1.03, seed=4, eye_col=(0.1, 0.2, 0.3))
phoneM = mat('phoneBody', (0.02, 0.02, 0.025), 0.25, coat=0.8)
AWAY = (300, -40, 0)


def held_phone(name):
    """A phone whose screen faces local -Y; state() places it at Eli's hands, screen toward his face."""
    p = empty(name)
    box(name + 'B', (0.075, 0.009, 0.155), (0, 0, 0), phoneM, bevel=0.008, parent=p)
    box(name + 'Cam', (0.02, 0.003, 0.02), (-0.022, 0.006, 0.06), mat('camLens', (0.1, 0.1, 0.12), 0.1, coat=1), parent=p)
    plane_img(name + 'Scr', str(TEX / 'app_rec.png'), 0.068, 0.147, (0, -0.0056, 0), rot=(math.pi / 2, 0, 0), parent=p, strength=1.3)
    return p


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
    """Mouth for a line spoken between a and b."""
    if a < t < b:
        return 'open' if (t * rate) % 1 < 0.55 else 'neutral'
    return None


# =========================================================================================== ROSA'S DINER (x = 300), morning
RX = 300
box('r_floor', (6.2, 9.4, 0.1), (RX, 0.8, -0.05), checker_mat('rTile', (0.85, 0.84, 0.8), (0.07, 0.07, 0.08), 7, 0.22))
box('r_ceil', (6.2, 9.4, 0.1), (RX, 0.8, 3.05), mat('rCeil', (0.82, 0.78, 0.7), 0.9))
wallM = mat('rWall', (0.6, 0.48, 0.34), 0.85)
stripeM = mat('rStripe', (0.62, 0.1, 0.1), 0.5, coat=0.3)
box('r_back', (6.2, 0.15, 3.1), (RX, 5.5, 1.55), wallM)
# right wall in three pieces around the kitchen doorway (y 1.5 .. 2.7)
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
plane_img('r_hiring', str(TEX / 'hiring.png'), 0.62, 0.37, (RX - 0.6, FY + 0.1, 1.42), rot=(math.pi / 2, 0, math.pi), strength=1.2)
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
plane_img('r_staff', str(TEX / 'staff.png'), 0.8, 0.6, (RX + 2.96, 4.3, 1.75), rot=(math.pi / 2, 0, -math.pi / 2), strength=1.0)
# ---- kitchen doorway (new): bright steel kitchen behind two swing doors with porthole windows, KITCHEN plate above
plane_img('k_plate', str(TEX / 'kitchen.png'), 0.75, 0.18, (RX + 2.96, 2.1, 2.32), rot=(math.pi / 2, 0, -math.pi / 2), strength=1.1)
box('k_floor', (1.6, 1.4, 0.1), (RX + 3.85, 2.1, -0.05), mat('kFloor', (0.6, 0.6, 0.58), 0.3))
box('k_back', (0.1, 1.6, 2.4), (RX + 4.6, 2.1, 1.2), emissive('kBack', (0.95, 0.97, 1.0), 2.2))
box('k_shelf', (0.5, 1.3, 0.05), (RX + 4.3, 2.1, 1.4), mat('steel', (0.75, 0.76, 0.78), 0.25, metal=0.9))
for k in range(3):
    cyl('k_pot', 0.1, 0.16, (RX + 4.3, 1.7 + 0.4 * k, 1.51), mat('steel2', (0.7, 0.7, 0.72), 0.2, metal=1.0))
light('k_light', 'AREA', 60, (RX + 3.9, 2.1, 2.1), (0.95, 0.97, 1.0), size=1.0, rot=(0, 0, 0))
doorM = mat('kDoor', (0.55, 0.08, 0.09), 0.4, coat=0.4)
portM = emissive('kPort', (0.9, 0.95, 1.0), 2.5)
HINGE_L = empty('hingeL', (RX + 3.0, 1.5, 0))
HINGE_R = empty('hingeR', (RX + 3.0, 2.7, 0))
for hg, sy in ((HINGE_L, 1), (HINGE_R, -1)):
    box('kPanel', (0.05, 0.58, 1.9), (0, sy * 0.3, 1.05), doorM, bevel=0.01, parent=hg)
    box('kKick', (0.06, 0.58, 0.2), (0, sy * 0.3, 0.2), chromeM, parent=hg)
    cyl('kPort', 0.09, 0.07, (0, sy * 0.3, 1.5), portM, rot=(0, math.pi / 2, 0), parent=hg)
# booth by the window (table between two red benches)
BX, BY = RX - 2.25, 0.4
box('b_table', (1.0, 0.8, 0.05), (BX, BY, 0.75), mat('bTable', (0.9, 0.88, 0.84), 0.2, coat=0.6), bevel=0.01)
cyl('b_leg', 0.05, 0.72, (BX, BY, 0.37), chromeM)
for sy, nm in ((BY + 0.75, 'bBenchF'), (BY - 0.75, 'bBenchN')):
    box(nm, (1.2, 0.5, 0.45), (BX, sy, 0.225), seatM, bevel=0.04)
    box(nm + 'Back', (1.2, 0.14, 0.75), (BX, sy + (0.27 if sy > BY else -0.27), 0.82), seatM, bevel=0.05)
mugM = mat('mug', (0.92, 0.9, 0.86), 0.4)
cyl('b_mug', 0.045, 0.1, (BX + 0.25, BY + 0.28, 0.83), mugM)
box('b_plate', (0.28, 0.28, 0.015), (BX + 0.22, BY - 0.05, 0.78), mugM, bevel=0.007)
foodM = mat('pancake', (0.78, 0.5, 0.2), 0.6, bump=0.2, bump_scale=60)
butterM = mat('butter', (1.0, 0.9, 0.5), 0.3)
coffeeM = mat('coffeeM', (0.24, 0.11, 0.035), 0.12, coat=0.8)


def plate_with_food(name):
    p = empty(name)
    box(name + 'P', (0.28, 0.28, 0.015), (0, 0, 0), mugM, bevel=0.007, parent=p)
    for k in range(3):
        cyl(name + 'F', 0.09, 0.018, (0, 0, 0.018 + 0.02 * k), foodM, parent=p)
    box(name + 'Bu', (0.04, 0.04, 0.02), (0, 0, 0.085), butterM, bevel=0.005, parent=p)
    return p


HPLATE = plate_with_food('hplate')         # in Eli's right hand (hook .. serve)
TPLATE = plate_with_food('tplate')         # on the table in front of Trent once served
POT = empty('pot')
cyl('potGlass', 0.075, 0.14, (0, 0, -0.08), mat('potG', (0.3, 0.15, 0.06), 0.08, transmission=0.4), parent=POT)
cyl('potLid', 0.05, 0.03, (0, 0, 0.0), mat('potLid', (0.05, 0.05, 0.05), 0.4), parent=POT)
# Trent's mug: tips over on a hinge at its near edge (toward -y, Eli's side); coffee spreads as three discs rising into view
MUG_X, MUG_Y = BX - 0.1, BY + 0.22
MUG = empty('mugHinge', (MUG_X, MUG_Y - 0.045, 0.78))
cyl('tMug', 0.045, 0.1, (0, 0.045, 0.05), mugM, parent=MUG)
cyl('tMugCoffee', 0.04, 0.005, (0, 0.045, 0.097), coffeeM, parent=MUG)
PUDDLES = []
for k, (px, py, r) in enumerate(((MUG_X, MUG_Y - 0.12, 0.08), (MUG_X + 0.02, MUG_Y - 0.24, 0.11), (MUG_X + 0.05, MUG_Y - 0.38, 0.13))):
    PUDDLES.append((cyl(f'puddle{k}', r, 0.004, (px, py, 0.70), coffeeM, verts=32), (px, py)))
# Trent's phone left on the far bench (REC light blinking)
PSEAT = empty('pseat', (BX + 0.35, BY + 0.62, 0.455))
PSEAT.rotation_euler = (0, 0, 0.5)
box('pseatB', (0.075, 0.155, 0.009), (0, 0, 0), phoneM, bevel=0.008, parent=PSEAT)
plane_img('pseatScr', str(TEX / 'app_rec.png'), 0.068, 0.147, (0, 0, 0.0056), rot=(0, 0, math.pi), parent=PSEAT, strength=1.4)
sphere('pseatRec', 0.006, (-0.026, 0.06, 0.008), emissive('recDot', (1.0, 0.05, 0.05), 12.0), parent=PSEAT)
REC = light('recLight', 'POINT', 0, (0, 0, 0), (1.0, 0.1, 0.08), size=0.02)
# diner lights: warm pendants + daylight from the window side
for (lx, ly) in ((RX - 1.5, -2.0), (RX + 0.8, -1.0), (RX - 2.2, 0.4), (RX + 0.6, 2.4), (RX - 0.6, 3.8), (RX + 1.9, 3.8)):
    cyl('pend', 0.16, 0.18, (lx, ly, 2.7), emissive('pendE', (1.0, 0.82, 0.55), 6.0), r2=0.06)
    light('r_pend', 'AREA', 38, (lx, ly, 2.6), (1.0, 0.85, 0.65), size=0.6)
light('r_sun', 'AREA', 110, (RX - 2.7, 0.8, 1.7), (1.0, 0.96, 0.9), size=4.0, rot=(0, math.radians(-90), 0))
light('r_fill', 'AREA', 28, (RX + 2.6, -1.5, 2.0), (0.85, 0.9, 1.0), size=2.0, rot=(math.radians(60), 0, math.radians(135)))
light('r_fill2', 'AREA', 22, (RX + 0.5, 0.2, 2.4), (1.0, 0.95, 0.88), size=2.0, rot=(math.radians(30), 0, 0))
# people
apronW = mat('apronM', (0.94, 0.93, 0.9), 0.85, sheen=0.3)
eli = Char('eli', **ELI)
box('eliApron', (0.4, 0.025, 0.3), (0, -0.13, 0.03), mat('waistApron', (0.06, 0.06, 0.07), 0.8, sheen=0.3), bevel=0.02, parent=eli.chest)
box('eliTag', (0.07, 0.008, 0.03), (0.1, -0.142, 0.42), mat('tagM', (0.75, 0.15, 0.15), 0.4), parent=eli.chest)
PHONE_E = held_phone('phoneE')
GLOW = light('glow', 'AREA', 0, (0, 0, 0), (0.85, 0.9, 1.0), size=0.15)
GLOW_R = light('glowR', 'AREA', 0, (0, 0, 0), (1.0, 0.15, 0.1), size=0.12)
rosa = Char('rosa', **ROSA)
box('apron', (0.4, 0.025, 0.58), (0, -0.13, 0.12), apronW, bevel=0.02, parent=rosa.chest)
box('apronTop', (0.26, 0.022, 0.18), (0, -0.128, 0.45), apronW, bevel=0.01, parent=rosa.chest)
box('rosaTag', (0.08, 0.008, 0.035), (0.1, -0.142, 0.47), mat('tagM2', (0.75, 0.15, 0.15), 0.4), parent=rosa.chest)
sphere('rosaBun', 0.065, (0, 0.11, 0.07), mat('rosaBunM', (0.3, 0.28, 0.27), 0.55, sheen=0.5), parent=rosa.head)
rosa.root.location = (RX + 0.15, CY + 0.62, 0)
jay = Char('jay', **JAY)
box('jayApron', (0.4, 0.025, 0.58), (0, -0.13, 0.12), apronW, bevel=0.02, parent=jay.chest)
box('jayApronTop', (0.26, 0.022, 0.18), (0, -0.128, 0.45), apronW, bevel=0.01, parent=jay.chest)
cyl('jayCap', 0.135, 0.12, (0, 0.01, 0.11), mat('capM', (0.96, 0.96, 0.95), 0.8, sheen=0.3), parent=jay.head)
TOWEL = empty('towel')
box('towelM', (0.16, 0.1, 0.03), (0, 0, 0), mat('towelC', (0.85, 0.88, 0.95), 0.95, sheen=0.5, bump=0.3, bump_scale=60), bevel=0.012, parent=TOWEL)
trent = Char('trent', **TRENT)
PHONE_T = empty('phoneT', parent=trent.hand['l']); PHONE_T.location = (0, -0.02, -0.1); PHONE_T.rotation_euler = (math.radians(-90), 0, 0)
box('phT', (0.075, 0.009, 0.155), (0, 0, 0), phoneM, bevel=0.008, parent=PHONE_T)
plane_img('phTscreen', str(TEX / 'app_rec.png'), 0.068, 0.147, (0, -0.0055, 0), rot=(math.pi / 2, 0, math.pi), parent=PHONE_T, strength=1.6)
bully0 = Char('bully0', skin='tan', hair='buzz', hair_col=(0.03, 0.02, 0.02), top=(0.5, 0.08, 0.1), top_kind='jacket',
              pants=(0.05, 0.05, 0.06), shoes=(0.9, 0.9, 0.9), seed=30)
bully1 = Char('bully1', skin='light', hair='short', hair_col=(0.2, 0.12, 0.05), top=(0.1, 0.1, 0.12), top_kind='jacket',
              pants=(0.05, 0.05, 0.06), shoes=(0.9, 0.9, 0.9), seed=31)
cam_hook = camera('cam_hook', 30, 2.4)
cam_order = camera('cam_order', 34, 2.4)
cam_serve = camera('cam_serve', 21, 2.2)
cam_spill = camera('cam_spill', 30, 2.0)
cam_jaw = camera('cam_jaw', 45, 2.0)
cam_kitchen = camera('cam_kitchen', 30, 2.4)
cam_jay = camera('cam_jay', 24, 2.4)
cam_phone = camera('cam_phone', 24, 2.0)
cam_face = camera('cam_face', 36, 2.2)
cam_clue = camera('cam_clue', 40, 2.4)

CAMS = {'hook': cam_hook, 'order': cam_order, 'serve': cam_serve, 'spill': cam_spill, 'jaw': cam_jaw, 'kitchen': cam_kitchen,
        'jay': cam_jay, 'phone': cam_phone, 'face': cam_face, 'clue': cam_clue}
CHARS = [eli, rosa, jay, trent, bully0, bully1]


def hold(phone, ch, glow, glow_e, push=(0.0, -0.08, -0.02), glow2=None, glow2_e=0.0, lift=0.0):
    """Put the phone between Eli's hands, screen toward his face, with its glow on his face."""
    bpy.context.view_layer.update()
    hm = (wpos(ch.hand['l']) + wpos(ch.hand['r'])) / 2
    phone.location = hm + Vector((0, 0, 0.06 + lift))
    hp = wpos(ch.head)
    track(phone, hp + Vector(push), '-Y')
    for g, e in ((glow, glow_e), (glow2, glow2_e)):
        if g is not None:
            g.location = phone.location + (hp - phone.location) * 0.35
            track(g, hp, '-Z')
            g.data.energy = e
    return hp


def lens_cam(cam, target, offset, dof_off=0.0):
    cam.location = target + offset
    aim(cam, target)
    cam.data.dof.focus_distance = max(0.25, (target - cam.location).length - dof_off)


def state(t):
    """Set everything for time t (seconds)."""
    gone = t >= 10.3                      # Trent and crew stormed out
    # ---------------- ELI
    hit = 0.25
    if t < 1.5:                                                  # HOOK: walking at the camera, plate + coffee pot
        k = seg(t, 0.0, 1.5)
        eli.root.location = (RX - 1.0 - 0.15 * k, 2.35 - 1.1 * k, 0.012 * abs(math.sin(2 * math.pi * 1.8 * t)))
        eli.root.rotation_euler = (0, 0, 0)
        up = eout(seg(t, hit, hit + 0.3))
        wp = walk_pose(t, 1.8, 0.32)
        wp.update(arm_r=(-0.8, -0.12, 0), elbow_r=-1.2, arm_l=(-0.12, 0.18, 0), elbow_l=-0.25)
        eli.pose(head=(0.38 - 0.42 * up, 0, 0), look=(0, -0.3 + 0.32 * up), brows=0.3 + 0.4 * up, brow_tilt=-0.2 + 0.45 * up,
                 mouth='neutral', blink=1.0 if 1.1 < t < 1.18 else 0.0, **wp)
    elif t < 11.4:                                               # at the end of the booth table, facing the window (-x)
        eli.root.location = (BX + 0.82, BY - 0.15, 0)
        eli.root.rotation_euler = (0, 0, -math.pi / 2)
        bend = ease(seg(t, 3.15, 3.6)) * (1 - ease(seg(t, 3.75, 4.15)))
        down = ease(seg(t, 4.85, 5.1)) * (1 - ease(seg(t, 6.05, 6.35)))
        if t < 3.75:
            arms = dict(arm_r=(-0.8 + 0.1 * bend, -0.12, 0), elbow_r=-1.2 + 0.5 * bend, arm_l=(-0.12, 0.18, 0), elbow_l=-0.25)
        else:
            arms = dict(arm_r=(-0.1, -0.12, 0), elbow_r=-0.2, arm_l=(-0.1, 0.12, 0), elbow_l=-0.2)
        if t < 4.5:
            head = (0.05 + 0.25 * bend, 0, -0.25); brows, tilt = 0.3, -0.2; mouth = talk(t, 3.25, 4.05) or 'neutral'
        elif t < 7.4:
            head = (0.05 + 0.3 * down, 0, -0.2); brows, tilt = -0.1, 0.55; mouth = 'neutral'
        elif t < 10.3:                                          # Jay arrives beside him; he looks at Jay
            head = (0.0, 0, -0.45 * ease(seg(t, 9.0, 9.4))); brows, tilt = 0.6, -0.3; mouth = 'neutral'
        else:                                                   # looks down at the forgotten phone on the bench
            head = (0.3, 0, -0.35); brows, tilt = 0.5, -0.3; mouth = 'neutral'
        eli.pose(chest=(0.25 * bend + 0.06 * down, 0, 0), head=head, look=(0, -0.05 - 0.2 * down), brows=brows, brow_tilt=tilt,
                 mouth=mouth, blink=1.0 if (2.4 < t < 2.48 or 6.9 < t < 6.98 or 9.8 < t < 9.88) else 0.0, **arms)
    else:                                                        # FACE: holding Trent's phone, facing +x (camera), booth behind
        eli.root.location = (BX + 1.05, BY - 0.12, 0)
        eli.root.rotation_euler = (0, 0, math.pi / 2)
        up = eout(seg(t, 11.45, 11.75))
        eli.pose(chest=(0.12 - 0.06 * up, 0, 0), head=(0.42 - 0.47 * up, 0, 0.02 * up), look=(0, -0.32 + 0.34 * up), brows=0.45 + 0.35 * up,
                 brow_tilt=-0.15 - 0.35 * up, mouth='neutral', blink=1.0 if 12.9 < t < 12.98 else 0.0,
                 arm_l=(-0.75, 0.2, 0), arm_r=(-0.75, -0.2, 0), elbow_l=-1.1, elbow_r=-1.1)
    bpy.context.view_layer.update()
    # props in Eli's hands (placed each frame), served plate, coffee pot
    hr, hl = wpos(eli.hand['r']), wpos(eli.hand['l'])
    if t < 3.75:
        HPLATE.location = hr + Vector((0, 0, 0.03)); HPLATE.rotation_euler = (0, 0, 0)
    else:
        HPLATE.location = AWAY
    TPLATE.location = (BX - 0.33, BY + 0.08, 0.785 if 3.75 <= t else 0.6)
    TPLATE.rotation_euler = (0, 0, 0.3)
    if t < 3.0:
        POT.location = hl + Vector((0, 0, 0.1)); POT.rotation_euler = (0, 0, 0)
    else:
        POT.location = (BX + 0.38, BY - 0.3, 0.85)
    # Trent's mug tips over; coffee spreads toward Eli
    tip = ein(seg(t, 4.75, 4.95))
    MUG.rotation_euler = (1.5 * tip if t < 10.3 else 1.5, 0, 0)
    for i, (pd, (px, py)) in enumerate(PUDDLES):
        on = t >= 4.85 + 0.12 * i
        pd.location = (px, py, 0.779 if on else 0.70)
    # the phone Trent left behind (on the bench), REC light blinking; Eli holds it from 11.4
    PSEAT.location = (BX + 0.35, BY + 0.62, 0.455) if (gone and t < 11.4) or t > 18.0 else AWAY
    blink = 1.0 if (t * 1.6) % 1 < 0.55 else 0.15
    REC.location = Vector(PSEAT.location) + Vector((0, 0, 0.06))
    REC.data.energy = 1.2 * blink if PSEAT.location[1] != AWAY[1] else 0.0
    if t >= 11.4 and t < 18.0:
        hp = hold(PHONE_E, eli, GLOW, 2.2, glow2=GLOW_R, glow2_e=0.8 * blink)
    else:
        PHONE_E.location = AWAY; GLOW.data.energy = 0.0; GLOW_R.data.energy = 0.0
        GLOW.location = AWAY; GLOW_R.location = AWAY
    # ---------------- TRENT + CREW in the booth (gone from 10.3)
    if gone:
        trent.root.location = (RX - 1, -44, 0); bully0.root.location = (RX, -46, 0); bully1.root.location = (RX + 1, -48, 0)
    else:
        trent.root.location = (BX - 0.22, BY + 0.62, 0); trent.root.rotation_euler = (0, 0, 0.25)
        bully0.root.location = (BX + 0.3, BY + 0.62, 0); bully0.root.rotation_euler = (0, 0, 0)
        bully1.root.location = (BX - 0.32 if t < 8.9 else BX + 0.22, BY - 0.62, 0); bully1.root.rotation_euler = (0, 0, math.pi)
    laugh = 0.5 + 0.5 * math.sin(t * 17)
    reach = ease(seg(t, 4.5, 4.75)) * (1 - ease(seg(t, 5.0, 5.4)))
    film = 1.0 if t < 8.9 else 1 - ease(seg(t, 8.9, 9.2))
    look_jay = ease(seg(t, 8.95, 9.3))
    if t < 8.9:
        th = (-0.06 * laugh, 0, 0.42); tb, tt, tm = -0.2, 0.5, talk(t, 1.72, 3.1, 6.0) or talk(t, 4.62, 5.6, 6.0) or 'smirk'
    else:
        th = (-0.05, 0, 0.42 + 0.35 * look_jay); tb, tt, tm = 0.9, -0.1, talk(t, 9.0, 10.0, 6.0) or 'open'
    trent.pose(sit=1.0, chest=(0.15 * reach, 0, 0.1), head=th, look=(0.12, 0.02), brows=tb, brow_tilt=tt, mouth=tm,
               blink=1.0 if 7.0 < t < 7.08 else 0.0,
               arm_l=(-0.3 - 1.05 * film, -0.2 - 0.15 * film, -0.1), elbow_l=-0.9 + 0.45 * film,
               arm_r=(-0.7 - 0.6 * reach, -0.15 - 0.2 * reach, 0), elbow_r=-0.9 + 0.65 * reach)
    l2 = 0.5 + 0.5 * math.sin(t * 15 + 1)
    shock = ease(seg(t, 8.95, 9.3))
    bully0.pose(sit=1.0, chest=(-0.1 * l2 * (1 - shock), 0, -0.1), head=(-0.2 * l2 * (1 - shock), 0, -0.25 + 0.6 * shock), look=(-0.2, 0),
                mouth='open', brows=0.3 + 0.5 * shock, arm_l=(-0.7, 0.15, 0), arm_r=(-0.7, -0.15, 0), elbow_l=-0.9, elbow_r=-0.9)
    bully1.pose(sit=1.0, chest=(0.05, 0, 0), head=(0, 0, -0.3 + 0.5 * shock), look=(0, 0), mouth='smirk' if shock < 0.5 else 'open',
                arm_l=(-0.7, 0.15, 0), arm_r=(-0.7, -0.15, 0), elbow_l=-0.9, elbow_r=-0.9)
    # ---------------- JAY: bursts out of the kitchen (7.45), wipes the table beside Eli (8.9), stands by him (11.4)
    swing = 1.25 * eout(seg(t, 7.45, 7.6))
    if t > 7.6:
        swing = 1.25 * math.exp(-(t - 7.6) * 1.4) * math.cos((t - 7.6) * 4.2)
    HINGE_L.rotation_euler = (0, 0, swing); HINGE_R.rotation_euler = (0, 0, -swing)
    if t < 7.4:
        jay.root.location = (RX + 1, -50, 0)
        jay.pose()
    elif t < 8.9:
        k = seg(t, 7.45, 8.9)
        jay.root.location = (RX + 3.55 - 1.75 * eout(k), 2.15 - 0.35 * k, 0.012 * abs(math.sin(2 * math.pi * 2.1 * t)))
        jay.root.rotation_euler = (0, 0, -math.pi / 2 - 0.2)
        wp = walk_pose(t - 7.45, 2.1, 0.4 * (1 - 0.6 * ease(seg(t, 8.4, 8.9))))
        wp.update(arm_r=(-0.5, -0.12, 0), elbow_r=-0.9)
        jay.pose(head=(-0.02, 0, 0.3), look=(0.05, 0.02), brows=-0.1, brow_tilt=0.45, mouth='neutral',
                 blink=1.0 if 8.2 < t < 8.28 else 0.0, **wp)
    elif t < 11.4:
        jay.root.location = (BX + 0.78, BY + 0.38, 0) if t < 10.3 else (BX + 1.15, BY - 0.55, 0)
        jay.root.rotation_euler = (0, 0, -math.pi / 2)
        wipe = math.sin(t * 7)
        up = ease(seg(t, 9.5, 9.9))
        jay.pose(chest=(0.38 - 0.2 * up, 0, 0.05 * wipe), head=(0.2 - 0.3 * up, 0, -0.05), look=(0, 0.05), brows=-0.2, brow_tilt=0.4,
                 mouth='neutral', arm_r=(-1.0 + 0.12 * wipe, -0.15, 0.1 * wipe), elbow_r=-0.25, arm_l=(-0.35, 0.15, 0), elbow_l=-0.4)
    else:
        jay.root.location = (BX + 0.55, BY + 0.55, 0)
        jay.root.rotation_euler = (0, 0, math.pi / 2 + 0.55)
        jay.pose(chest=(0.05, 0, 0), head=(0.1, 0, -0.2), look=(0, 0), brows=0.6, brow_tilt=-0.3, mouth='neutral',
                 arm_r=(-0.35, -0.12, 0), elbow_r=-0.5, arm_l=(-0.1, 0.12, 0), elbow_l=-0.2)
    bpy.context.view_layer.update()
    TOWEL.location = wpos(jay.hand['r']) + Vector((0, 0, -0.02)) if t >= 7.4 else AWAY
    TOWEL.rotation_euler = (0, 0, 0.4)
    # Rosa behind the counter, arms on it, watching the booth
    rl = 0.5 + 0.5 * math.sin(t * 1.3)
    rosa.pose(chest=(0.18, 0, 0), head=(-0.05, 0, -0.45 + 0.05 * rl), look=(-0.1, 0.02), brows=0.4, brow_tilt=0.2, mouth='neutral',
              blink=1.0 if (5.2 < t < 5.3) else 0.0, arm_l=(-0.85, 0.15, 0), arm_r=(-0.85, -0.15, 0), elbow_l=-0.5, elbow_r=-0.5)
    bpy.context.view_layer.update()
    # ---------------- CAMERAS
    eh = wpos(eli.head)
    th = wpos(trent.head)
    push = eout(seg(t, hit, hit + 0.9))
    cam_hook.location = (eh.x + 0.05 + nz(t, 1) * 0.006, eh.y - 2.1 + 0.85 * push, 1.45 + nz(t, 2) * 0.006)
    aim(cam_hook, eh + Vector((0, 0, -0.12)))
    cam_hook.data.dof.focus_distance = (eh - cam_hook.location).length
    if not gone:
        cam_order.location = (BX + 1.42 + nz(t, 3) * 0.006, BY - 0.32 + 0.08 * ease(seg(t, 1.5, 3.0)), 1.72 + nz(t, 4) * 0.006)
        aim(cam_order, th + Vector((0.1, 0, -0.12)))
        cam_order.data.dof.focus_distance = (th - cam_order.location).length
        cam_jay.location = (BX - 0.68 + nz(t, 5) * 0.005, BY - 0.62 + 0.08 * ease(seg(t, 8.9, 10.3)), 1.42 + nz(t, 6) * 0.005)
        aim(cam_jay, (th + wpos(jay.head)) / 2 + Vector((0, 0, -0.15)))
        cam_jay.data.dof.focus_distance = (th - cam_jay.location).length
    cam_serve.location = (BX - 0.05 + nz(t, 7) * 0.004, BY + 0.3 - 0.06 * ease(seg(t, 3.0, 4.5)), 1.3 + nz(t, 8) * 0.004)
    aim(cam_serve, eh + Vector((0, 0, -0.2)))
    cam_serve.data.dof.focus_distance = (eh - cam_serve.location).length
    mug_c = Vector((MUG_X, MUG_Y - 0.15, 0.82))
    cam_spill.location = (BX + 0.42 + nz(t, 9) * 0.005, BY - 0.62 + 0.08 * ease(seg(t, 4.5, 6.0)), 1.08 + nz(t, 10) * 0.005)
    aim(cam_spill, mug_c + Vector((-0.02, 0.18, 0.16)))
    cam_spill.data.dof.focus_distance = (mug_c - cam_spill.location).length
    fwd = Vector((math.sin(eli.root.rotation_euler[2]), -math.cos(eli.root.rotation_euler[2]), 0))
    side = Vector((-fwd.y, fwd.x, 0))
    lens_cam(cam_jaw, eh + Vector((0, 0, -0.02)), fwd * (1.08 - 0.12 * ease(seg(t, 6.0, 7.4))) + side * 0.05 + Vector((nz(t, 11) * 0.003, 0, 0.0)), 0.1)
    jh = wpos(jay.head)
    cam_kitchen.location = (RX + 0.85 + nz(t, 12) * 0.006, 1.0 + nz(t, 13) * 0.006, 1.55)
    aim(cam_kitchen, (jh if t >= 7.4 else Vector((RX + 3.0, 2.1, 1.5))) + Vector((0, 0, -0.18)))
    cam_kitchen.data.dof.focus_distance = max(0.5, ((jh if t >= 7.4 else Vector((RX + 3.0, 2.1, 1.5))) - cam_kitchen.location).length)
    ps = Vector((BX + 0.35, BY + 0.62, 0.46))
    cam_phone.location = (BX - 0.08 + 0.05 * ease(seg(t, 10.3, 11.4)) + nz(t, 14) * 0.004, BY + 0.66, 0.62 + nz(t, 15) * 0.004)
    aim(cam_phone, ps + Vector((0.5, -0.22, 0.1)))
    cam_phone.data.dof.focus_distance = (ps - cam_phone.location).length
    cam_clue.location = ps + Vector((-0.28, 0.12, 0.2))
    aim(cam_clue, ps + Vector((0.0, 0.0, 0.01)))
    cam_clue.data.dof.focus_distance = (ps - cam_clue.location).length
    if t >= 11.4:
        fwd = Vector((math.sin(eli.root.rotation_euler[2]), -math.cos(eli.root.rotation_euler[2]), 0))
        cam_face.location = eh + fwd * (1.12 - 0.1 * ease(seg(t, 11.4, 13.6))) + Vector((nz(t, 16) * 0.003, 0, -0.1))
        aim(cam_face, eh + Vector((0, 0, -0.14)))
        cam_face.data.dof.focus_distance = (eh - cam_face.location).length - 0.1


ANIMATED = [cam_hook, cam_order, cam_serve, cam_spill, cam_jaw, cam_kitchen, cam_jay, cam_phone, cam_face, cam_clue,
            PHONE_E, GLOW, GLOW_R, REC, HPLATE, TPLATE, POT, MUG, PSEAT, TOWEL, HINGE_L, HINGE_R] + [p for p, _ in PUDDLES]
ENERGY = [GLOW, GLOW_R, REC]
HIDE_KEYED = []
