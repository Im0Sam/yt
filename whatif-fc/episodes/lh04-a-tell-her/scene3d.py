"""Last $100, Episode 4 (lh03's vote tied 0-0, tie-break A: TELL HER) — Blender scene. Rendered by tools/render3d.py.
Shots (t in seconds, 30 fps):
  0.0-1.5   HOOK   dorm at night, rain: Eli hunched on his bed over the phone (on speaker, MOM), at 0.25 s his head snaps up
                   into the lens while the camera rushes in
  1.5-3.4   ELI    3/4 close from his left: "Mom... I lost it."
  3.4-5.0   MOM    low front angle, rain window behind him; he listens ("I'm not angry about the money.")
  5.0-6.6   MOM2   tight close, slow push; his eyes close on "...like your dad."
  6.6-7.4   FIX    low angle from the right: his head comes up, determined: "I'll fix it."
  7.4-8.8   ENTER  next morning, Rosa's Diner (new set): Eli walks in through the door toward the camera, NOW HIRING sign
  8.8-10.2  ROSA   over Eli's shoulder: Rosa (new character) behind the counter: "Saw your video. Job's yours."
  10.2-11.4 BOOTH  Trent in a window booth with his crew, raising his phone to film: "Hey waiter! Charity case!"
  11.4-13.6 FACE   Eli at the counter, order pad in hand, looks into the lens (peak; 'A OR B? COMMENT NOW')
  still @18.4 BOARD the staff board: ROSA / JAY - LINE COOK / NEW GUY (rewatch clue: Jay works here too)"""
import sys, math, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent / 'engine3d'))
import bpy
from mathutils import Vector
from lib3d import *

TEX = HERE / 'build' / 'tex'
S = setup(res=(540, 960), samples=14)
world((0.008, 0.01, 0.016), 1.0)

SHOTS = [  # (name, start, end, frame step)
    ('hook', 0.0, 1.5, 1), ('eli', 1.5, 3.4, 2), ('mom', 3.4, 5.0, 2), ('mom2', 5.0, 6.6, 2), ('fix', 6.6, 7.4, 2),
    ('enter', 7.4, 8.8, 2), ('rosa', 8.8, 10.2, 2), ('booth', 10.2, 11.4, 1), ('face', 11.4, 12.0, 1), ('face', 12.0, 13.6, 2)]
STILLS = [('board', 18.4)]

ELI = dict(skin='brown', hair='curly', top=(0.33, 0.34, 0.36), pants=(0.16, 0.22, 0.34), shoes=(0.42, 0.42, 0.4), worn_shoes=True, seed=3)
TRENT = dict(skin='pale', hair='swoop', hair_col=(0.55, 0.42, 0.18), top=(0.08, 0.16, 0.1), top_kind='jacket', pants=(0.03, 0.03, 0.035),
             shoes=(0.92, 0.92, 0.9), height=1.07, width=1.1, seed=5, eye_col=(0.15, 0.3, 0.35))
ROSA = dict(skin='tan', hair='short', hair_col=(0.3, 0.28, 0.27), top=(0.4, 0.08, 0.1), top_kind='jacket', pants=(0.08, 0.08, 0.09),
            shoes=(0.05, 0.05, 0.05), height=0.95, width=1.12, seed=7, eye_col=(0.12, 0.07, 0.03))
phoneM = mat('phoneBody', (0.02, 0.02, 0.025), 0.25, coat=0.8)


def held_phone(name):
    """A phone whose screen faces local -Y; state() places it at Eli's hands, screen toward his face."""
    p = empty(name)
    box(name + 'B', (0.075, 0.009, 0.155), (0, 0, 0), phoneM, bevel=0.008, parent=p)
    box(name + 'Cam', (0.02, 0.003, 0.02), (-0.022, 0.006, 0.06), mat('camLens', (0.1, 0.1, 0.12), 0.1, coat=1), parent=p)
    plane_img(name + 'Scr', str(TEX / 'oncall.png'), 0.068, 0.147, (0, -0.0056, 0), rot=(math.pi / 2, 0, 0), parent=p, strength=1.3)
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


# =========================================================================================== DORM (x = 200), night, rain
DX = 200
box('d_floor', (4, 4, 0.1), (DX, 0.5, -0.05), mat('wood', (0.22, 0.13, 0.07), 0.45, bump=0.1, bump_scale=8))
box('d_back', (4, 0.15, 3), (DX, 2.1, 1.5), mat('dWall', (0.32, 0.3, 0.27), 0.85))
box('d_side', (0.15, 4, 3), (DX - 1.9, 0.5, 1.5), mat('dWall2', (0.3, 0.28, 0.25), 0.85))
box('d_side2', (0.15, 4, 3), (DX + 1.9, 0.5, 1.5), mat('dWall3', (0.3, 0.28, 0.25), 0.85))
box('d_front', (4, 0.15, 3), (DX, -1.6, 1.5), mat('dWall4', (0.3, 0.28, 0.25), 0.85))
rain = plane_img('d_rain', str(TEX / 'rain.png'), 1.1, 1.3, (DX - 0.8, 2.02, 1.65), rot=(math.pi / 2, 0, 0), strength=1.4)
rmap = rain.data.materials[0].node_tree
_tx = [n for n in rmap.nodes if n.type == 'TEX_IMAGE'][0]
_tc = rmap.nodes.new('ShaderNodeTexCoord'); RAINMAP = rmap.nodes.new('ShaderNodeMapping')
rmap.links.new(_tc.outputs['UV'], RAINMAP.inputs['Vector']); rmap.links.new(RAINMAP.outputs['Vector'], _tx.inputs['Vector'])
_tx.extension = 'REPEAT'
frameW = mat('winFrame', (0.75, 0.74, 0.7), 0.5)
for (sx, sz, lx, lz) in ((1.2, 0.06, 0, 0.68), (1.2, 0.06, 0, -0.68), (0.06, 1.4, 0.58, 0), (0.06, 1.4, -0.58, 0), (0.04, 1.4, 0, 0)):
    box('wf', (sx, 0.06, sz), (DX - 0.8 + lx, 2.0, 1.65 + lz), frameW)
light('d_win', 'AREA', 25, (DX - 0.8, 1.7, 1.65), (0.5, 0.65, 1.0), size=1.2, rot=(math.radians(90), 0, math.radians(180)))
light('d_fill', 'AREA', 18, (DX + 0.6, -0.9, 1.6), (0.7, 0.75, 1.0), size=1.0, rot=(math.radians(70), 0, math.radians(20)))
box('bed', (2.0, 0.95, 0.42), (DX, 1.5, 0.21), mat('bedFrame', (0.12, 0.1, 0.09), 0.7), bevel=0.02)
box('mattress', (1.95, 0.9, 0.16), (DX, 1.5, 0.5), mat('blanket', (0.2, 0.22, 0.27), 0.95, sheen=0.6, bump=0.3, bump_scale=30), bevel=0.06, subsurf=1)
box('pillow', (0.55, 0.35, 0.14), (DX - 0.7, 1.75, 0.62), mat('pillowM', (0.7, 0.7, 0.68), 0.9), bevel=0.06, subsurf=1)
box('desk', (0.9, 0.55, 0.05), (DX + 1.35, 1.1, 0.75), mat('deskM', (0.3, 0.2, 0.12), 0.5), bevel=0.01)
box('deskleg', (0.85, 0.5, 0.72), (DX + 1.35, 1.1, 0.37), mat('deskB', (0.15, 0.1, 0.06), 0.7))
cyl('lampBase', 0.07, 0.03, (DX + 1.55, 1.2, 0.79), mat('lampM', (0.1, 0.1, 0.1), 0.3, metal=0.6))
cyl('lampPole', 0.01, 0.35, (DX + 1.55, 1.2, 0.95), mat('lampM2', (0.1, 0.1, 0.1), 0.3, metal=0.6))
cyl('lampShade', 0.1, 0.14, (DX + 1.55, 1.2, 1.15), emissive('shade', (1.0, 0.7, 0.4), 3.0), r2=0.06)
light('d_lamp', 'POINT', 40, (DX + 1.5, 1.15, 1.08), (1.0, 0.72, 0.42), size=0.12)
for k in range(2):
    box(f'noodles{k}', (0.1, 0.1, 0.11), (DX + 1.1 + 0.14 * k, 1.0 + 0.05 * k, 0.83), mat('cup', (0.85, 0.82, 0.75), 0.6), bevel=0.01)
eli_d = Char('eliD', **ELI)
eli_d.root.location = (DX, 1.15, 0.1)
PHONE_D = held_phone('phoneD')
GLOW_D = light('glowD', 'AREA', 0, (0, 0, 0), (0.75, 0.82, 1.0), size=0.15)
GLOW_G = light('glowG', 'AREA', 0, (0, 0, 0), (0.35, 1.0, 0.55), size=0.15)
cam_hook = camera('cam_hook', 32, 2.2)
cam_eli = camera('cam_eli', 40, 2.2)
cam_mom = camera('cam_mom', 30, 2.0)
cam_mom2 = camera('cam_mom2', 45, 2.0)
cam_fix = camera('cam_fix', 32, 2.2)

# =========================================================================================== ROSA'S DINER (x = 300), morning
RX = 300
box('r_floor', (6.2, 9.4, 0.1), (RX, 0.8, -0.05), checker_mat('rTile', (0.85, 0.84, 0.8), (0.07, 0.07, 0.08), 7, 0.22))
box('r_ceil', (6.2, 9.4, 0.1), (RX, 0.8, 3.05), mat('rCeil', (0.82, 0.78, 0.7), 0.9))
wallM = mat('rWall', (0.6, 0.48, 0.34), 0.85)
stripeM = mat('rStripe', (0.62, 0.1, 0.1), 0.5, coat=0.3)
box('r_back', (6.2, 0.15, 3.1), (RX, 5.5, 1.55), wallM)
box('r_right', (0.15, 9.4, 3.1), (RX + 3.05, 0.8, 1.55), wallM)
for side_x in (RX - 3.05,):   # left wall: windows onto the bright street with posts between them
    box('r_lwLow', (0.15, 9.4, 0.85), (side_x, 0.8, 0.42), wallM)
    box('r_lwTop', (0.15, 9.4, 0.7), (side_x, 0.8, 2.75), wallM)
    for k in range(5):
        box('r_post', (0.16, 0.18, 1.6), (side_x, -3.4 + k * 2.1, 1.65), stripeM)
    plane_img('r_street', str(TEX / 'street.png'), 9.0, 1.6, (side_x - 0.3, 0.8, 1.65), rot=(math.pi / 2, 0, -math.pi / 2), strength=1.5)
box('r_stripe', (6.2, 0.02, 0.12), (RX, 5.42, 1.1), stripeM)
# front wall with the door (gap at x = RX + 1.2) and a window with the NOW HIRING sign
FY = -3.6
box('r_frontL', (3.7, 0.15, 3.1), (RX - 1.25, FY, 1.55), wallM)
box('r_frontR', (1.3, 0.15, 3.1), (RX + 2.4, FY, 1.55), wallM)
box('r_frontTop', (1.1, 0.15, 0.85), (RX + 1.2, FY, 2.65), wallM)
box('r_doorFrame', (1.2, 0.2, 0.08), (RX + 1.2, FY, 2.24), stripeM)
plane_img('r_outside', str(TEX / 'street.png'), 2.6, 2.6, (RX + 1.2, FY - 1.2, 1.3), rot=(math.pi / 2, 0, math.pi), strength=2.6)
plane_img('r_win', str(TEX / 'street.png'), 1.8, 1.1, (RX - 0.6, FY + 0.085, 1.55), rot=(math.pi / 2, 0, math.pi), strength=2.0)
plane_img('r_hiring', str(TEX / 'hiring.png'), 0.62, 0.37, (RX - 0.6, FY + 0.1, 1.42), rot=(math.pi / 2, 0, math.pi), strength=1.2)
light('r_door', 'AREA', 50, (RX + 1.2, FY - 0.3, 1.6), (1.0, 0.95, 0.85), size=1.2, rot=(math.radians(-90), 0, 0))
# counter, stools, menu board, pie case, coffee machine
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
cyl('r_pot', 0.08, 0.16, (RX - 0.9, 4.9, 1.04), mat('pot', (0.25, 0.12, 0.06), 0.1, transmission=0.5))
# staff board on the right wall, near the kitchen end of the counter (the clue)
plane_img('r_staff', str(TEX / 'staff.png'), 0.8, 0.6, (RX + 2.96, 4.3, 1.75), rot=(math.pi / 2, 0, -math.pi / 2), strength=1.0)
cam_board = camera('cam_board', 26, 5.6)
cam_board.location = (RX + 1.1, 4.25, 1.72); aim(cam_board, (RX + 2.96, 4.3, 1.75))
# booth by the window (table between two red benches)
BX, BY = RX - 2.25, 0.4
box('b_table', (1.0, 0.8, 0.05), (BX, BY, 0.75), mat('bTable', (0.9, 0.88, 0.84), 0.2, coat=0.6), bevel=0.01)
cyl('b_leg', 0.05, 0.72, (BX, BY, 0.37), chromeM)
for sy, nm in ((BY + 0.75, 'bBenchF'), (BY - 0.75, 'bBenchN')):
    box(nm, (1.2, 0.5, 0.45), (BX, sy, 0.225), seatM, bevel=0.04)
    box(nm + 'Back', (1.2, 0.14, 0.75), (BX, sy + (0.27 if sy > BY else -0.27), 0.82), seatM, bevel=0.05)
mugM = mat('mug', (0.92, 0.9, 0.86), 0.4)
for (mx, my) in ((-0.25, 0.2), (0.2, 0.25), (0.05, -0.2)):
    cyl('b_mug', 0.045, 0.1, (BX + mx, BY + my, 0.83), mugM)
box('b_plate', (0.28, 0.28, 0.015), (BX - 0.1, BY + 0.05, 0.78), mugM, bevel=0.007)
# diner lights: warm pendants + daylight from the window side
for (lx, ly) in ((RX - 1.5, -2.0), (RX + 0.8, -1.0), (RX - 2.2, 0.4), (RX + 0.6, 2.4), (RX - 0.6, 3.8), (RX + 1.9, 3.8)):
    cyl('pend', 0.16, 0.18, (lx, ly, 2.7), emissive('pendE', (1.0, 0.82, 0.55), 6.0), r2=0.06)
    light('r_pend', 'AREA', 38, (lx, ly, 2.6), (1.0, 0.85, 0.65), size=0.6)
light('r_sun', 'AREA', 110, (RX - 2.7, 0.8, 1.7), (1.0, 0.96, 0.9), size=4.0, rot=(0, math.radians(-90), 0))
light('r_fill', 'AREA', 28, (RX + 2.6, -1.5, 2.0), (0.85, 0.9, 1.0), size=2.0, rot=(math.radians(60), 0, math.radians(135)))
# people
eli_r = Char('eliR', **ELI)
box('packR', (0.32, 0.18, 0.42), (0, 0.2, 0.3), mat('pack', (0.12, 0.13, 0.14), 0.8, bump=0.3, bump_scale=120), bevel=0.05, parent=eli_r.chest)
PAD = empty('pad', parent=eli_r.hand['l']); PAD.location = (0.0, -0.03, -0.08); PAD.rotation_euler = (math.radians(-70), 0, 0)
PADB = box('padB', (0.09, 0.012, 0.12), (0, 0, 0), mat('padM', (0.95, 0.94, 0.86), 0.7), parent=PAD)
rosa = Char('rosa', **ROSA)
box('apron', (0.4, 0.025, 0.58), (0, -0.13, 0.12), mat('apronM', (0.94, 0.93, 0.9), 0.85, sheen=0.3), bevel=0.02, parent=rosa.chest)
box('apronTop', (0.26, 0.022, 0.18), (0, -0.128, 0.45), mat('apronM2', (0.94, 0.93, 0.9), 0.85), bevel=0.01, parent=rosa.chest)
box('rosaTag', (0.08, 0.008, 0.035), (0.1, -0.142, 0.47), mat('tagM', (0.75, 0.15, 0.15), 0.4), parent=rosa.chest)
sphere('rosaBun', 0.065, (0, 0.11, 0.07), mat('rosaBunM', (0.3, 0.28, 0.27), 0.55, sheen=0.5), parent=rosa.head)
rosa.root.location = (RX + 0.15, CY + 0.62, 0)
trent = Char('trent', **TRENT)
trent.root.location = (BX - 0.22, BY + 0.62, 0); trent.root.rotation_euler = (0, 0, 0)
PHONE_T = empty('phoneT', parent=trent.hand['l']); PHONE_T.location = (0, -0.02, -0.1); PHONE_T.rotation_euler = (math.radians(-90), 0, 0)
box('phT', (0.075, 0.009, 0.155), (0, 0, 0), phoneM, bevel=0.008, parent=PHONE_T)
plane_img('phTscreen', str(TEX / 'app_rec.png'), 0.068, 0.147, (0, -0.0055, 0), rot=(math.pi / 2, 0, math.pi), parent=PHONE_T, strength=1.6)
bully0 = Char('bully0', skin='tan', hair='buzz', hair_col=(0.03, 0.02, 0.02), top=(0.5, 0.08, 0.1), top_kind='jacket',
              pants=(0.05, 0.05, 0.06), shoes=(0.9, 0.9, 0.9), seed=30)
bully0.root.location = (BX + 0.3, BY + 0.62, 0)
bully1 = Char('bully1', skin='light', hair='short', hair_col=(0.2, 0.12, 0.05), top=(0.1, 0.1, 0.12), top_kind='jacket',
              pants=(0.05, 0.05, 0.06), shoes=(0.9, 0.9, 0.9), seed=31)
bully1.root.location = (BX + 0.45, BY - 0.62, 0); bully1.root.rotation_euler = (0, 0, math.pi)
cam_enter = camera('cam_enter', 30, 2.4)
cam_rosa = camera('cam_rosa', 38, 2.2)
cam_booth = camera('cam_booth', 34, 2.4)
cam_face = camera('cam_face', 36, 2.2)

CAMS = {'hook': cam_hook, 'eli': cam_eli, 'mom': cam_mom, 'mom2': cam_mom2, 'fix': cam_fix, 'enter': cam_enter,
        'rosa': cam_rosa, 'booth': cam_booth, 'face': cam_face, 'board': cam_board}
CHARS = [eli_d, eli_r, rosa, trent, bully0, bully1]


def hold(phone, ch, glow, glow_e, push=(0.0, -0.08, -0.02), glow2=None, glow2_e=0.0, lift=0.0):
    """Put the phone between Eli's hands, screen toward his face, with its glow on his face."""
    bpy.context.view_layer.update()
    hm = (wpos(ch.hand['l']) + wpos(ch.hand['r'])) / 2
    phone.location = hm + Vector((0, -0.02, 0.06 + lift))
    hp = wpos(ch.head)
    track(phone, hp + Vector(push), '-Y')
    for g, e in ((glow, glow_e), (glow2, glow2_e)):
        if g is not None:
            g.location = phone.location + (hp - phone.location) * 0.35
            track(g, hp, '-Z')
            g.data.energy = e
    return hp


def state(t):
    """Set everything for time t (seconds)."""
    RAINMAP.inputs['Location'].default_value[1] = -t * 0.35
    # ---------------- DORM: Eli on his bed, the phone on speaker held in both hands
    hit = 0.25
    k = eout(seg(t, hit, hit + 0.3))                       # hook: head snaps up into the lens
    up_fix = eout(seg(t, 6.6, 6.95))                        # FIX: head comes up, determined
    listen = ease(seg(t, 3.4, 3.9))
    shut = ease(seg(t, 5.9, 6.2)) * (1 - ease(seg(t, 6.45, 6.65)))   # eyes close on "...your dad."
    if t < 1.5:
        head = (0.55 - 0.65 * k, 0, 0.03 * k); look = (0, -0.35 + 0.38 * k); mouth = 'open' if 0.3 < t < 0.8 else 'sad'
        brows, tilt, chest = 0.3 + 0.9 * k, -0.9, (0.38 - 0.22 * k, 0, 0)
    elif t < 6.6:
        head = (0.12 + 0.15 * listen, 0, -0.05); look = (0.0, -0.08 - 0.12 * listen); mouth = talk(t, 2.39, 3.4) or 'sad'
        brows, tilt, chest = 0.7, -1.0, (0.22, 0, 0)
    else:
        head = (0.27 - 0.32 * up_fix, 0, 0); look = (0, -0.2 + 0.22 * up_fix); mouth = talk(t, 6.67, 7.37) or 'neutral'
        brows, tilt, chest = 0.2 - 0.4 * up_fix, -0.6 + 1.0 * up_fix, (0.22 - 0.12 * up_fix, 0, 0)
    blink = 1.0 if (1.2 < t < 1.3 or 4.2 < t < 4.3) else 0.0
    eli_d.pose(sit=1.0, chest=chest, head=head, look=look, brows=brows, brow_tilt=tilt, mouth=mouth, blink=max(blink, 0.85 * shut),
               arm_l=(-0.7, 0.2, 0), arm_r=(-0.7, -0.2, 0), elbow_l=-1.15, elbow_r=-1.15)
    pulse = 0.75 + 0.25 * math.sin(t * 5)
    hp = hold(PHONE_D, eli_d, GLOW_D, 2.4, glow2=GLOW_G, glow2_e=1.4 * pulse)
    push = eout(seg(t, hit, hit + 0.9))
    cam_hook.location = (DX + 0.06 + nz(t, 1) * 0.006, 1.15 - 1.9 + 0.85 * push, 1.08 + nz(t, 2) * 0.006)
    aim(cam_hook, hp + Vector((0, 0, -0.08)))
    cam_hook.data.dof.focus_distance = max(0.3, (hp - cam_hook.location).length - 0.05)
    cam_eli.location = hp + Vector((-0.8 + 0.08 * ease(seg(t, 1.5, 3.4)) + nz(t, 3) * 0.004, -0.85, -0.02 + nz(t, 4) * 0.004))
    aim(cam_eli, hp + Vector((0.02, 0, -0.04)))
    cam_eli.data.dof.focus_distance = (hp - cam_eli.location).length - 0.04
    cam_mom.location = (DX - 0.55 + nz(t, 5) * 0.004, 0.0 + 0.12 * ease(seg(t, 3.4, 5.0)), 0.78 + nz(t, 6) * 0.004)
    aim(cam_mom, hp + Vector((0, 0, 0.02)))
    cam_mom.data.dof.focus_distance = (hp - cam_mom.location).length - 0.04
    cam_mom2.location = hp + Vector((0.08 + nz(t, 7) * 0.003, -1.2 + 0.22 * ease(seg(t, 5.0, 6.6)), -0.04))
    aim(cam_mom2, hp + Vector((0, 0, 0.0)))
    cam_mom2.data.dof.focus_distance = (hp - cam_mom2.location).length - 0.1
    cam_fix.location = hp + Vector((0.45 + nz(t, 8) * 0.004, -0.85 + 0.12 * ease(seg(t, 6.6, 7.4)), -0.32))
    aim(cam_fix, hp + Vector((0, 0, -0.03)))
    cam_fix.data.dof.focus_distance = (hp - cam_fix.location).length - 0.05
    # ---------------- DINER: Eli walks in (ENTER), stands at the counter (ROSA), turns to the lens (FACE)
    if t < 8.8:
        wt = t - 7.4
        k2 = seg(t, 7.4, 8.8)
        eli_r.root.location = (RX + 1.2, FY - 0.2 + 1.9 * k2, 0.012 * abs(math.sin(2 * math.pi * 1.9 * wt)))
        eli_r.root.rotation_euler = (0, 0, math.pi)
        wp = walk_pose(wt, 1.9, 0.34)
        eli_r.pose(head=(-0.05, 0, 0.25 * ease(seg(t, 7.7, 8.2)) - 0.1), look=(-0.25 * ease(seg(t, 7.7, 8.2)), 0.02), brows=0.4, brow_tilt=-0.4,
                   mouth='neutral', blink=1.0 if 8.3 < t < 8.4 else 0.0, **wp)
    else:
        turn = ease(seg(t, 11.4, 11.75))
        eli_r.root.location = (RX + 0.3, CY - 0.95, 0)
        eli_r.root.rotation_euler = (0, 0, lerp(math.pi - 0.3, 2.2, turn))   # turns so Trent's booth is behind him
        eli_r.pose(head=(0.02 - 0.06 * turn, 0, 0.12 * (1 - turn)), look=(0.0, 0.02), brows=0.5 + 0.5 * turn, brow_tilt=-0.5 - 0.4 * turn,
                   mouth='sad' if t > 11.0 else 'neutral', blink=1.0 if (9.6 < t < 9.7 or 12.9 < t < 13.0) else 0.0,
                   arm_l=(-0.55, 0.1, 0), arm_r=(-0.1, -0.12, 0), elbow_l=-0.9, elbow_r=-0.2)
    PADB.hide_render = t < 8.8
    # Rosa behind the counter, leaning on it, then talking
    rl = 0.5 + 0.5 * math.sin(t * 1.3)
    rosa.pose(chest=(0.18, 0, 0), head=(-0.05, 0, 0.05 * rl), look=(0.05, 0.02), brows=0.6, brow_tilt=0.0,
              mouth=talk(t, 8.83, 10.19, 6.5) or 'smirk', blink=1.0 if (9.2 < t < 9.3) else 0.0,
              arm_l=(-0.85, 0.15, 0), arm_r=(-0.85, -0.15, 0), elbow_l=-0.5, elbow_r=-0.5)
    # Trent in the booth raising his phone to film, crew laughing
    raise_ = eout(seg(t, 10.25, 10.7))
    laugh = 0.5 + 0.5 * math.sin(t * 17)
    trent.pose(sit=1.0, chest=(-0.05, 0, 0.1), head=(-0.08 * laugh * raise_, 0, 0.15), look=(0.12, 0.02), brows=-0.2, brow_tilt=0.5,
               mouth=talk(t, 10.27, 11.3, 6.0) or 'smirk', blink=1.0 if 11.0 < t < 11.08 else 0.0,
               arm_l=(-0.3 - 1.05 * raise_, -0.2 - 0.15 * raise_, -0.1), arm_r=(-0.7, -0.15, 0), elbow_l=-0.9 + 0.45 * raise_, elbow_r=-0.9)
    l2 = 0.5 + 0.5 * math.sin(t * 15 + 1)
    bully0.pose(sit=1.0, chest=(-0.1 * l2, 0, -0.1), head=(-0.2 * l2, 0, -0.25), look=(-0.2, 0), mouth='open', brows=0.3,
                arm_l=(-0.7, 0.15, 0), arm_r=(-0.7, -0.15, 0), elbow_l=-0.9, elbow_r=-0.9)
    bully1.pose(sit=1.0, chest=(0.05, 0, 0), head=(0, 0, 0.3), look=(0, 0), mouth='smirk',
                arm_l=(-0.7, 0.15, 0), arm_r=(-0.7, -0.15, 0), elbow_l=-0.9, elbow_r=-0.9)
    bpy.context.view_layer.update()
    eh = wpos(eli_r.head)
    cam_enter.location = (RX + 1.05 + nz(t, 9) * 0.006, 0.35 - 0.2 * ease(seg(t, 7.4, 8.8)), 1.5 + nz(t, 10) * 0.006)
    aim(cam_enter, eh + Vector((0, 0, -0.25)))
    cam_enter.data.dof.focus_distance = (eh - cam_enter.location).length
    rh = wpos(rosa.head)
    cam_rosa.location = (RX + 0.62 + nz(t, 11) * 0.004, CY - 1.75 + 0.15 * ease(seg(t, 8.8, 10.2)), 1.68 + nz(t, 12) * 0.004)
    aim(cam_rosa, rh + Vector((0.08, 0, -0.12)))
    cam_rosa.data.dof.focus_distance = (rh - cam_rosa.location).length
    th = wpos(trent.head)
    cam_booth.location = (BX - 0.38 + nz(t, 13) * 0.008, BY - 1.7 + 0.3 * ease(seg(t, 10.2, 11.4)), 1.42 + nz(t, 14) * 0.008)
    aim(cam_booth, th + Vector((0.1, 0, -0.15)))
    cam_booth.data.dof.focus_distance = (th - cam_booth.location).length
    # FACE: in front of Eli (he turned toward the room), the counter and menu warm behind him
    fwd = Vector((math.sin(eli_r.root.rotation_euler[2]), -math.cos(eli_r.root.rotation_euler[2]), 0))
    cam_face.location = eh + fwd * (0.82 - 0.1 * ease(seg(t, 11.4, 13.6))) + Vector((nz(t, 15) * 0.003, 0, -0.02))
    aim(cam_face, eh + Vector((0, 0, -0.01)))
    cam_face.data.dof.focus_distance = (eh - cam_face.location).length - 0.1


ANIMATED = [cam_hook, cam_eli, cam_mom, cam_mom2, cam_fix, cam_enter, cam_rosa, cam_booth, cam_face, PHONE_D, GLOW_D, GLOW_G]
ENERGY = [GLOW_D, GLOW_G]
HIDE_KEYED = [PADB]
