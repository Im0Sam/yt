"""Last $100, Episode 7: THE ENDING (lh06's finale vote tied 0-0, tie-break A: FORGIVE HIM) — Blender scene.
Sets copied from lh06: Rosa's Diner (x = 300) and the street outside it at night (x = 330). No vote: the ending.
Shots (t in seconds, 30 fps):
  0.0-1.5   HOOK    night, over Jay's shoulder: Eli steps in at the camera, looks up into the lens, reaches for Jay's hand
  1.5-3.0   SHAKE   new low angle from the street: the handshake, then Eli pulls Jay in ("Took you long enough.")
  3.0-4.5   JAY     over Eli's shoulder: Jay smiling, eyes wet ("Let's earn back your mom's hundred.")
  4.5-6.0   WORK    new: day, down the diner aisle: Eli walks at the camera with two plates, Jay at the kitchen doors
  6.0-7.4   PAY     new: over Eli's shoulder at the counter: Rosa holds out his first pay envelope ("Payday. You earned every cent.")
  7.4-8.9   WALLET  new: in the window booth, the $100 note slides back into his wallet next to Mom's note
  8.9-11.4  CALL    new: profile two-shot in the booth, Mom on speaker ("You kept your promise. I'm so proud of you.")
  11.4-13.6 FACE    Eli looks up into the lens, smiling (peak)
  still @18.4 CLUE  the staff board: ELI's printed tag (WAITER), sticky notes SORRY - J and THANKS - E"""
import sys, math, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent / 'engine3d'))
import bpy
from mathutils import Vector
from lib3d import *

TEX = HERE / 'build' / 'tex'
S = setup(res=(540, 960), samples=10)
world((0.008, 0.012, 0.03), 1.0)

SHOTS = [  # (name, start, end, frame step)
    ('hook', 0.0, 0.7, 1), ('hook', 0.7, 1.5, 2), ('shake', 1.5, 3.0, 2), ('jay', 3.0, 4.5, 2), ('work', 4.5, 6.0, 2),
    ('pay', 6.0, 7.4, 2), ('wallet', 7.4, 8.9, 2), ('call', 8.9, 11.4, 2), ('face', 11.4, 11.7, 1), ('face', 11.7, 13.6, 2)]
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
    """A phone whose screen faces local -Y."""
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
plane_img('r_staff', str(TEX / 'staff.png'), 0.8, 0.64, (RX + 2.96, 4.3, 1.75), rot=(math.pi / 2, 0, -math.pi / 2), strength=1.0)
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
cyl('tMug', 0.045, 0.1, (BX - 0.1, BY + 0.27, 0.83), mugM)
# diner lights: warm pendants + daylight from the window side
for (lx, ly) in ((RX - 1.5, -2.0), (RX + 0.8, -1.0), (RX - 2.2, 0.4), (RX + 0.6, 2.4), (RX - 0.6, 3.8), (RX + 1.9, 3.8)):
    cyl('pend', 0.16, 0.18, (lx, ly, 2.7), emissive('pendE', (1.0, 0.82, 0.55), 6.0), r2=0.06)
    light('r_pend', 'AREA', 38, (lx, ly, 2.6), (1.0, 0.85, 0.65), size=0.6)
light('r_sun', 'AREA', 110, (RX - 2.7, 0.8, 1.7), (1.0, 0.96, 0.9), size=4.0, rot=(0, math.radians(-90), 0))
light('r_fill', 'AREA', 28, (RX + 2.6, -1.5, 2.0), (0.85, 0.9, 1.0), size=2.0, rot=(math.radians(60), 0, math.radians(135)))
light('r_fill2', 'AREA', 22, (RX + 0.5, 0.2, 2.4), (1.0, 0.95, 0.88), size=2.0, rot=(math.radians(30), 0, 0))
# ---- the diner's glass front door (new): hinged at the left edge of the doorway, swings inward (+y) as Trent storms in
DOOR = empty('doorHinge', (RX + 0.62, FY, 0))
glassM = mat('doorGlass', (0.85, 0.92, 1.0), 0.04, transmission=0.95)
box('doorGlassP', (1.08, 0.03, 2.1), (0.56, 0, 1.08), glassM, parent=DOOR)
for (sx, sz, px, pz) in ((0.06, 2.18, 0.03, 1.09), (0.06, 2.18, 1.09, 1.09), (1.12, 0.06, 0.56, 2.15), (1.12, 0.14, 0.56, 0.07)):
    box('doorFrame', (sx, 0.05, sz), (px, 0, pz), chromeM, parent=DOOR)
box('doorBar', (0.5, 0.06, 0.04), (0.7, 0.05, 1.05), chromeM, parent=DOOR)
# Rosa's apron etc. come with the people below

# =========================================================================================== OUTSIDE THE DINER, NIGHT (x = 330)
EX = 330
box('n_walk', (30, 3.2, 0.15), (EX, -1.6, -0.075), mat('nWalk', (0.09, 0.09, 0.1), 0.16, coat=0.6, bump=0.25, bump_scale=30))
box('n_curb', (30, 0.25, 0.2), (EX, -3.3, -0.05), mat('nCurb', (0.25, 0.25, 0.26), 0.5))
box('n_road', (30, 12, 0.1), (EX, -9.4, -0.2), mat('nRoad', (0.03, 0.03, 0.035), 0.2, coat=0.5, bump=0.2, bump_scale=40))
for k in range(6):
    box('n_lane', (1.4, 0.12, 0.01), (EX - 12 + k * 5, -7.0, -0.145), emissive('laneE', (0.9, 0.85, 0.5), 0.25))
brickM = mat('nBrick', (0.22, 0.08, 0.06), 0.8, bump=0.3, bump_scale=25)
box('n_facade', (30, 0.2, 4.2), (EX, 0.1, 2.1), brickM)
box('n_awningTrim', (6.2, 0.3, 0.12), (EX, -0.12, 2.38), stripeM)
for wx in (EX - 2.0, EX + 2.4):          # the diner's big windows, glowing
    plane_img('n_win', str(TEX / 'dinerwin.png'), 2.6, 1.3, (wx, -0.02, 1.4), strength=2.4)
    box('n_winFrame', (2.7, 0.06, 0.08), (wx, -0.04, 2.08), stripeM)
    box('n_winFrameB', (2.7, 0.06, 0.08), (wx, -0.04, 0.72), stripeM)
    light('n_winL', 'AREA', 70, (wx, -0.4, 1.4), (1.0, 0.75, 0.45), size=2.4, rot=(math.radians(-90), 0, 0))
box('n_door', (1.0, 0.04, 2.1), (EX + 0.2, -0.01, 1.05), emissive('nDoorE', (1.0, 0.78, 0.5), 1.6))
box('n_doorFrame', (1.12, 0.06, 0.08), (EX + 0.2, -0.04, 2.12), chromeM)
plane_img('n_closed', str(TEX / 'closed.png'), 0.4, 0.17, (EX + 0.2, -0.05, 1.45), strength=1.0)
plane_img('n_neon', str(TEX / 'neon.png'), 2.1, 0.7, (EX + 0.2, -0.07, 2.95), strength=4.5)
light('n_neonL', 'AREA', 60, (EX + 0.2, -0.7, 2.8), (1.0, 0.3, 0.45), size=1.6, rot=(math.radians(-120), 0, 0))
for (sx, col) in ((EX - 9.0, (0.6, 0.8, 1.0)), (EX + 8.5, (1.0, 0.85, 0.6))):     # other shop windows down the street
    box('n_shop', (2.4, 0.04, 1.4), (sx, -0.02, 1.3), emissive('nShopE', col, 1.2))
plane_img('n_across', str(TEX / 'nightstreet.png'), 30, 13, (EX, -15.5, 5.0), rot=(math.pi / 2, 0, math.pi), strength=1.0)
poleM = mat('nPole', (0.08, 0.09, 0.1), 0.4, metal=0.7)
for k, lx in enumerate((EX - 2.6, EX - 11.0, EX + 9.0)):
    cyl('n_pole', 0.06, 4.0, (lx, -2.9, 2.0), poleM)
    box('n_arm', (0.9, 0.08, 0.06), (lx + 0.4, -2.9, 3.95), poleM)
    box('n_lampHead', (0.45, 0.22, 0.1), (lx + 0.8, -2.9, 3.9), emissive('nLampE', (1.0, 0.75, 0.45), 9.0))
    light('n_lamp', 'SPOT', 600 if k == 0 else 250, (lx + 0.8, -2.9, 3.8), (1.0, 0.72, 0.42), size=0.3, spot=math.radians(95))
light('n_moon', 'AREA', 30, (EX + 4, -6, 6), (0.55, 0.65, 1.0), size=6.0, rot=(math.radians(50), 0, math.radians(35)))
light('n_fill', 'AREA', 20, (EX, -4.5, 1.8), (0.7, 0.75, 1.0), size=3.0, rot=(math.radians(-90 + 180), 0, 0))

# people
apronW = mat('apronM', (0.94, 0.93, 0.9), 0.85, sheen=0.3)
eli = Char('eli', **ELI)
E_APRON = box('eliApron', (0.4, 0.025, 0.3), (0, -0.13, 0.03), mat('waistApron', (0.06, 0.06, 0.07), 0.8, sheen=0.3), bevel=0.02, parent=eli.chest)
E_TAG = box('eliTag', (0.07, 0.008, 0.03), (0.1, -0.142, 0.42), mat('tagM', (0.75, 0.15, 0.15), 0.4), parent=eli.chest)
PHONE = held_phone('phoneT')
GLOW = light('glow', 'AREA', 0, (0, 0, 0), (0.85, 0.9, 1.0), size=0.15)
rosa = Char('rosa', **ROSA)
box('apron', (0.4, 0.025, 0.58), (0, -0.13, 0.12), apronW, bevel=0.02, parent=rosa.chest)
box('apronTop', (0.26, 0.022, 0.18), (0, -0.128, 0.45), apronW, bevel=0.01, parent=rosa.chest)
box('rosaTag', (0.08, 0.008, 0.035), (0.1, -0.142, 0.47), mat('tagM2', (0.75, 0.15, 0.15), 0.4), parent=rosa.chest)
sphere('rosaBun', 0.065, (0, 0.11, 0.07), mat('rosaBunM', (0.3, 0.28, 0.27), 0.55, sheen=0.5), parent=rosa.head)
rosa.root.location = (RX + 0.15, CY + 0.62, 0)
jay = Char('jay', **JAY)                     # off work: navy jacket with cream sleeves, no apron
PHONE.location = AWAY
SUN = bpy.data.objects['r_sun']
for _n in ('tMug', 'b_plate'):              # clear the booth table for the wallet and the phone
    if _n in bpy.data.objects:
        bpy.data.objects.remove(bpy.data.objects[_n])
JAY_CAP = cyl('jayCap', 0.135, 0.12, (0, 0.01, 0.11), apronW, parent=jay.head)
JAY_APRON = box('jayApron', (0.4, 0.025, 0.58), (0, -0.13, 0.12), apronW, bevel=0.02, parent=jay.chest)


def add_smile(ch):
    """A smiling mouth (ends up) added to the character's mouth set, so pose(mouth='smile') works and render3d keys it."""
    cu = bpy.data.curves.new(ch.name + '_m_smile', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = 0.0034; cu.bevel_resolution = 2
    sp = cu.splines.new('BEZIER'); sp.bezier_points.add(2)
    for i, (x, z) in enumerate(((-0.032, 0.009), (0, -0.007), (0.032, 0.009))):
        bp = sp.bezier_points[i]; bp.co = (x, 0, z); bp.handle_left_type = bp.handle_right_type = 'AUTO'
    o = link(bpy.data.objects.new(ch.name + '_mouth_smile', cu)); cu.materials.append(bpy.data.materials[ch.name + '_lip'])
    o.parent = ch.head; o.location = (0, -0.112, -0.068)
    o.scale = (0.0001, 0.0001, 0.0001)
    ch.mouths['smile'] = o


for _c in (eli, jay, rosa):
    add_smile(_c)

# props: Mom's phone on speaker (lies on the booth table, screen up), the wallet with the $100 note, the pay envelope
CALLPH = empty('callPhone')
box('cpB', (0.075, 0.155, 0.009), (0, 0, 0), phoneM, bevel=0.008, parent=CALLPH)
plane_img('cpScr', str(TEX / 'call_mom.png'), 0.068, 0.147, (0, 0, 0.0056), rot=(0, 0, 0), parent=CALLPH, strength=1.4)
WALLET = empty('wallet')
leather = mat('leather', (0.16, 0.08, 0.04), 0.55, bump=0.25, bump_scale=90)
box('w_left', (0.1, 0.008, 0.09), (-0.052, 0, 0), leather, bevel=0.004, parent=WALLET, rot=(0, 0, 0.12))
box('w_right', (0.1, 0.008, 0.09), (0.052, 0, 0), leather, bevel=0.004, parent=WALLET, rot=(0, 0, -0.12))
plane_img('noteCorner', str(TEX / 'note.png'), 0.08, 0.07, (-0.045, -0.007, -0.005), rot=(math.pi / 2, 0, -0.2), parent=WALLET, emit=False)
BILL = plane_img('bill', str(TEX / 'bill.png'), 0.15, 0.065, (0.03, -0.009, 0.03), rot=(math.pi / 2, 0, 0.06), parent=WALLET, emit=False)
ENV = empty('envelope')
box('envB', (0.18, 0.006, 0.1), (0, 0, 0), mat('envM', (0.9, 0.87, 0.78), 0.8), parent=ENV)
plane_img('envF', str(TEX / 'envelope.png'), 0.178, 0.098, (0, -0.0035, 0), parent=ENV, emit=False)

cam_hook = camera('cam_hook', 40, 2.2)
cam_shake = camera('cam_shake', 30, 2.8)
cam_jay = camera('cam_jay', 36, 2.0)
cam_work = camera('cam_work', 30, 2.6)
cam_pay = camera('cam_pay', 40, 2.4)
cam_wallet = camera('cam_wallet', 30, 2.2)
cam_call = camera('cam_call', 30, 2.4)
cam_face = camera('cam_face', 38, 2.0)
cam_clue = camera('cam_clue', 42, 4.0)
CAMS = {'hook': cam_hook, 'shake': cam_shake, 'jay': cam_jay, 'work': cam_work, 'pay': cam_pay, 'wallet': cam_wallet,
        'call': cam_call, 'face': cam_face, 'clue': cam_clue}
CHARS = [eli, rosa, jay]


def aimcam(cam, loc, target, dof_off=0.0):
    cam.location = loc
    aim(cam, target)
    cam.data.dof.focus_distance = max(0.25, (Vector(target) - cam.location).length - dof_off)


NE, NJ = (EX + 0.3, -1.45), (EX - 0.5, -1.45)     # night marks (end of lh06)
SEAT_E, SEAT_J = (BX, BY + 0.78), (BX, BY - 0.78)  # booth: Eli on the window-booth's far bench, Jay on the near one
TAKE = 7.05                                         # Eli takes the envelope


def state(t):
    night = t < 4.5
    for o in (E_APRON, E_TAG, JAY_CAP, JAY_APRON):
        o.hide_render = night
    DOOR.rotation_euler = (0, 0, 0)
    SUN.data.energy = 110 if t < 7.4 else 18      # the booth sits right by the window light: tone it down there
    HPLATE.location = AWAY; TPLATE.location = AWAY; POT.location = AWAY
    # ---------------- ELI
    if t < 1.5:                                   # HOOK: steps in, looks up into the lens, reaches for Jay's hand
        k = eout(seg(t, 0.0, 0.7))
        eli.root.location = (NE[0] + 0.28 * (1 - k), NE[1], 0.012 * abs(math.sin(2 * math.pi * 1.8 * t)) * (1 - k))
        eli.root.rotation_euler = (0, 0, -math.pi / 2)
        wp = walk_pose(t, 1.8, 0.3 * (1 - k))
        up = eout(seg(t, 0.2, 0.45))
        reach = ease(seg(t, 0.95, 1.45))
        wp.update(arm_r=(-0.1 - 1.0 * reach, -0.12, 0), elbow_r=-0.3 + 0.1 * reach, arm_l=(0.0, 0.12, 0), elbow_l=-0.3)
        eli.pose(head=(0.35 - 0.4 * up, 0, 0.12 * (1 - up)), look=(-0.12 * up, -0.2 + 0.24 * up), brows=0.3 + 0.4 * up, brow_tilt=0.45,
                 mouth='smile' if t > 0.9 else 'neutral', blink=1.0 if 1.2 < t < 1.26 else 0.0, **wp)
    elif t < 4.5:                                 # SHAKE / JAY
        lean = ease(seg(t, 2.25, 2.7)) * (1 - ease(seg(t, 3.6, 4.2)))
        eli.root.location = (NE[0] - 0.1 * lean, NE[1], 0); eli.root.rotation_euler = (0, 0, -math.pi / 2)
        pat = ease(seg(t, 2.35, 2.7)) * (1 - ease(seg(t, 3.6, 4.2)))
        eli.pose(chest=(0.12 * lean, 0, 0), head=(0.02, 0, 0), look=(0, 0.02), brows=0.5, brow_tilt=0.35,
                 mouth=talk(t, 1.62, 2.4) or 'smile', blink=1.0 if 3.6 < t < 3.66 else 0.0,
                 arm_r=(-1.1 + 0.2 * pat, -0.12, 0), elbow_r=-0.2, arm_l=(-0.05, 0.12, 0), elbow_l=-0.3)
    elif t < 6.0:                                 # WORK: walks down the aisle at the camera with two plates
        k = seg(t, 4.5, 6.0)
        eli.root.location = (RX + 0.9, 2.3 - 1.4 * k, 0.012 * abs(math.sin(2 * math.pi * 1.8 * t)))
        eli.root.rotation_euler = (0, 0, 0)
        wp = walk_pose(t, 1.8, 0.32)
        wp.update(arm_r=(-1.25, -0.25, 0), elbow_r=-0.25, arm_l=(-1.25, 0.25, 0), elbow_l=-0.25)
        eli.pose(head=(0.05, 0, 0), look=(0, 0.02), brows=0.4, brow_tilt=0.1, mouth='smile', blink=1.0 if 5.2 < t < 5.26 else 0.0, **wp)
    elif t < 7.4:                                 # PAY: at the counter, facing Rosa
        eli.root.location = (RX + 0.2, CY - 0.95, 0); eli.root.rotation_euler = (0, 0, math.pi)
        reach = ease(seg(t, 6.75, TAKE)) * (1 - 0.6 * ease(seg(t, TAKE + 0.05, 7.35)))
        eli.pose(head=(0.12, 0, 0), look=(0, 0.0), brows=0.5, brow_tilt=0.3, mouth='smile' if t > 6.6 else 'neutral',
                 arm_r=(-0.2 - 1.0 * reach, -0.12, 0), elbow_r=-0.3, arm_l=(-0.05, 0.12, 0), elbow_l=-0.25)
    else:                                         # BOOTH: sitting on the far bench, facing Jay across the table
        eli.root.location = (SEAT_E[0], SEAT_E[1], 0); eli.root.rotation_euler = (0, 0, 0)
        if t < 8.9:                               # looking down at the wallet on the table
            head = (0.42, 0, 0); look = (0, -0.25); mouth = 'smile'; brows, tilt = 0.4, 0.5
            arms = dict(arm_r=(-0.75, -0.08, 0), elbow_r=-0.75, arm_l=(-0.75, 0.08, 0), elbow_l=-0.75)
        elif t < 11.4:                            # Mom on speaker; he listens, eyes wet, smiles
            head = (0.18 - 0.12 * ease(seg(t, 9.8, 10.4)), 0, 0); look = (0, -0.1); mouth = 'smile' if t > 10.3 else 'neutral'
            brows, tilt = 0.5, 0.7
            arms = dict(arm_r=(-0.7, -0.1, 0), elbow_r=-0.8, arm_l=(-0.7, 0.1, 0), elbow_l=-0.8)
        else:                                     # FACE: looks up into the lens
            up = eout(seg(t, 11.42, 11.72))
            head = (0.2 - 0.24 * up, 0, 0); look = (0, -0.12 + 0.15 * up); mouth = 'smile'; brows, tilt = 0.5 + 0.2 * up, 0.35
            arms = dict(arm_r=(-0.7, -0.1, 0), elbow_r=-0.8, arm_l=(-0.7, 0.1, 0), elbow_l=-0.8)
        eli.pose(sit=1.0, head=head, look=look, brows=brows, brow_tilt=tilt, mouth=mouth,
                 blink=1.0 if (8.2 < t < 8.26 or 10.0 < t < 10.08 or 12.9 < t < 12.96) else 0.0, **arms)
    # ---------------- JAY
    if t < 4.5:                                   # night, hand out, then the handshake and the pull-in
        lean = ease(seg(t, 2.25, 2.7)) * (1 - ease(seg(t, 3.6, 4.2)))
        jay.root.location = (NJ[0] + 0.1 * lean, NJ[1], 0); jay.root.rotation_euler = (0, 0, math.pi / 2)
        happy = t > 1.4
        jay.pose(chest=(0.12 * lean, 0, 0), head=(0.04, 0, 0), look=(0, 0.02), brows=0.55, brow_tilt=0.75 - 0.4 * happy,
                 mouth=talk(t, 3.08, 4.35) or ('smile' if happy else 'sad'), blink=1.0 if 2.0 < t < 2.06 else 0.0,
                 arm_r=(-1.25, -0.17, 0), elbow_r=-0.15, arm_l=(-0.05, 0.12, 0), elbow_l=-0.3)
    elif t < 7.4:                                 # day: at the kitchen doors in his cook cap, then behind the counter
        jay.root.location = (RX + 2.35, 2.25, 0); jay.root.rotation_euler = (0, 0, 0.5)
        wave = ease(seg(t, 5.0, 5.3))
        jay.pose(head=(0.0, 0, 0.1), look=(0.05, 0), brows=0.4, mouth='smile', arm_r=(-0.3 - 2.3 * wave, -0.3 * wave, 0),
                 elbow_r=-0.3 - 0.6 * wave * (0.5 + 0.5 * math.sin(t * 14)), arm_l=(-0.05, 0.12, 0), elbow_l=-0.3)
    else:                                         # booth, near bench, facing Eli
        jay.root.location = (SEAT_J[0], SEAT_J[1], 0); jay.root.rotation_euler = (0, 0, math.pi)
        jay.pose(sit=1.0, head=(0.15, 0, 0), look=(0, -0.05), brows=0.45, brow_tilt=0.3, mouth='smile',
                 arm_r=(-0.7, -0.1, 0), elbow_r=-0.8, arm_l=(-0.7, 0.1, 0), elbow_l=-0.8, blink=1.0 if 9.5 < t < 9.56 else 0.0)
    # ---------------- ROSA behind the counter; holds out the envelope in PAY
    rosa.root.location = (RX + 0.15, CY + 0.62, 0); rosa.root.rotation_euler = (0, 0, 0)
    give = ease(seg(t, 6.05, 6.5)) * (1 - ease(seg(t, TAKE + 0.1, 7.4)))
    rosa.pose(chest=(0.18, 0, 0), head=(0.05, 0, 0), look=(0, 0.0), brows=0.45, brow_tilt=0.2,
              mouth=talk(t, 6.08, 7.2, 6.0) or 'smile', blink=1.0 if 6.9 < t < 6.96 else 0.0,
              arm_r=(-0.85 - 0.55 * give, -0.15, 0), elbow_r=-0.5 + 0.35 * give, arm_l=(-0.85, 0.15, 0), elbow_l=-0.5)
    bpy.context.view_layer.update()
    # ---------------- PROPS
    if 4.5 <= t < 6.0:                            # two plates in Eli's hands
        HPLATE.location = wpos(eli.hand['r']) + Vector((0, -0.08, 0.0))
        TPLATE.location = wpos(eli.hand['l']) + Vector((0, -0.08, 0.0))
    if 6.0 <= t < 7.4:
        hnd = rosa.hand['r'] if t < TAKE else eli.hand['r']
        ENV.location = wpos(hnd) + Vector((0, 0.0, -0.02)); ENV.rotation_euler = (math.radians(-70), 0, 0)
    else:
        ENV.location = AWAY
    if t >= 7.4:
        WALLET.location = (BX - 0.03, BY + 0.18, 0.79) if t < 8.9 else AWAY; WALLET.rotation_euler = (math.radians(-78), 0, 0.15)
        BILL.location = (0.03, -0.009, 0.03 + 0.11 * (1 - eout(seg(t, 7.55, 8.4))))
        CALLPH.location = (BX + 0.06, BY + 0.2, 0.785) if t >= 8.9 else AWAY; CALLPH.rotation_euler = (0, 0, 0.5)
    else:
        WALLET.location = AWAY; CALLPH.location = AWAY
        BILL.location = (0.03, -0.009, 0.03)
    bpy.context.view_layer.update()
    # ---------------- CAMERAS
    eh, jh, rh = wpos(eli.head), wpos(jay.head), wpos(rosa.head)
    if t < 1.5:
        push = eout(seg(t, 0.2, 1.1))
        aimcam(cam_hook, jh + Vector((-0.55 + 0.25 * push + nz(t, 1) * 0.006, -0.42, 0.0 + nz(t, 2) * 0.006)), eh + Vector((0, 0, -0.08)), 0.03)
    if t < 4.5:
        mid = Vector(((NE[0] + NJ[0]) / 2, NE[1], 1.3))
        aimcam(cam_shake, mid + Vector((-0.85 + nz(t, 3) * 0.004, -2.4 + 0.15 * ease(seg(t, 1.5, 3.0)), 0.1)), mid + Vector((0.05, 0, 0.08)))
        aimcam(cam_jay, eh + Vector((0.7 + nz(t, 4) * 0.004, -0.42, 0.05)), jh + Vector((0, 0, -0.05)), 0.03)
    if 4.5 <= t < 6.0:
        aimcam(cam_work, Vector((RX + 0.75 + nz(t, 5) * 0.005, -0.55, 1.3)), eh + Vector((0.25, 0.6, -0.15)))
        cam_work.data.dof.focus_distance = max(0.5, (eh - cam_work.location).length)
    if 6.0 <= t < 7.4:
        aimcam(cam_pay, Vector((RX + 0.72 + nz(t, 6) * 0.004, CY - 2.25 + 0.1 * ease(seg(t, 6.0, 7.4)), 1.55)), rh + Vector((-0.05, 0, -0.2)))
    if t >= 7.4:
        wl = WALLET.location
        aimcam(cam_wallet, Vector((BX + 0.14 + nz(t, 7) * 0.003, BY - 0.55, 1.3)), Vector((BX - 0.03, BY + 0.45, 1.02)))
        cam_wallet.data.dof.focus_distance = max(0.3, (Vector(wl) - cam_wallet.location).length)
        aimcam(cam_call, Vector((BX + 0.62 + nz(t, 8) * 0.004, BY - 0.8 + 0.06 * ease(seg(t, 8.9, 11.4)), 1.38)), eh + Vector((0, 0, -0.22)))
        cam_call.data.dof.focus_distance = max(0.5, (eh - cam_call.location).length)
        aimcam(cam_face, eh + Vector((0.1 + nz(t, 9) * 0.003, -0.95 + 0.1 * ease(seg(t, 11.4, 13.6)), -0.06)), eh + Vector((0, 0, -0.05)), 0.05)
    board = Vector((RX + 2.96, 4.3, 1.75))
    aimcam(cam_clue, board + Vector((-2.0, -0.2, -0.3)), board + Vector((0, -0.2, -0.3)))


ANIMATED = [cam_hook, cam_shake, cam_jay, cam_work, cam_pay, cam_wallet, cam_call, cam_face, cam_clue, HPLATE, TPLATE, POT, ENV,
            WALLET, BILL, CALLPH]
ENERGY = [SUN]
HIDE_KEYED = [E_APRON, E_TAG, JAY_CAP, JAY_APRON]
