"""Last $100, Episode 2 (viewers voted C: TRADE IT) — Blender scene. Rendered by tools/render3d.py.
Shots (t in seconds, 30 fps):
  0.0-1.5  HOOK   dorm at dawn: Eli on the bed, phone glowing green on his face, he jolts up toward the lens (+60%)
  1.5-2.9  PHONE1 POV at the desk: NOVA COIN $160.40 +60.4% OVERNIGHT
  2.9-4.4  WALK   locker hallway, front: Eli walks toward the camera smiling, Trent's crew watching
  4.4-6.2  JAY    over Eli's shoulder: Jay steps in, sheepish ("Hey, Eli... we good?")
  6.2-7.4  CAF    lunch, across the table: Eli's phone buzzes, his smile drops
  7.4-11.4 PHONE2 POV at the table: $97 -> $52 (-67%) -> Mom's text "Still have the $100 safe?"
  11.4-13.6 FACE  Eli looks up from the phone into the lens (peak; 'A, B OR C? COMMENT NOW')
  still @18.4 PHONE2 Mom's text (rewatch clue)"""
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
    ('hook', 0.0, 1.5, 1), ('phone1', 1.5, 2.9, 2), ('walk', 2.9, 4.4, 1), ('jay', 4.4, 6.2, 2), ('caf', 6.2, 7.4, 2),
    ('phone2', 7.4, 11.4, 2), ('face', 11.4, 12.0, 1), ('face', 12.0, 13.6, 2)]
STILLS = [('phone2', 18.4)]

ELI = dict(skin='brown', hair='curly', top=(0.33, 0.34, 0.36), pants=(0.16, 0.22, 0.34), shoes=(0.42, 0.42, 0.4), worn_shoes=True, seed=3)
TRENT = dict(skin='pale', hair='swoop', hair_col=(0.55, 0.42, 0.18), top=(0.08, 0.16, 0.1), top_kind='jacket', pants=(0.03, 0.03, 0.035),
             shoes=(0.92, 0.92, 0.9), height=1.07, width=1.1, seed=5, eye_col=(0.15, 0.3, 0.35))
JAY = dict(skin='light', hair='buzz', hair_col=(0.09, 0.05, 0.025), top=(0.05, 0.08, 0.2), sleeves=(0.8, 0.76, 0.66), top_kind='jacket',
           pants=(0.55, 0.47, 0.34), shoes=(0.9, 0.9, 0.88), height=1.03, seed=4, eye_col=(0.1, 0.2, 0.3))
phoneM = mat('phoneBody', (0.02, 0.02, 0.025), 0.25, coat=0.8)
packM = mat('pack', (0.12, 0.13, 0.14), 0.8, bump=0.3, bump_scale=120)
skP = mat('povSkin', SKIN['brown'], 0.5, sss=0.18)


def held_phone(name):
    """A phone whose screen faces local -Y; state() places it at Eli's hands, screen toward his face."""
    p = empty(name)
    box(name + 'B', (0.075, 0.009, 0.155), (0, 0, 0), phoneM, bevel=0.008, parent=p)
    box(name + 'Cam', (0.02, 0.003, 0.02), (-0.022, 0.006, 0.06), mat('camLens', (0.1, 0.1, 0.12), 0.1, coat=1), parent=p)
    return p


def pov_phone(name, screens):
    p = empty(name)
    box(name + 'B', (0.075, 0.009, 0.155), (0, 0, 0), phoneM, bevel=0.008, parent=p)
    scr = [plane_img(f'{name}s{k}', str(TEX / f'{k}.png'), 0.068, 0.147, (0, -0.0056, 0), rot=(math.pi / 2, 0, 0), parent=p, strength=1.5)
           for k in screens]
    sphere(name + 'Palm', 0.05, (0.0, 0.03, -0.075), skP, scale=(0.9, 0.5, 1.0), parent=p)
    th = sphere(name + 'Thumb', 0.013, (0.045, -0.008, -0.07), skP, scale=(1, 0.8, 2.0), parent=p, rot=(0.2, 0, -0.5))
    capsule(name + 'Slv', 0.05, 0.3, mat(name + 'SlvM', (0.33, 0.34, 0.36), 0.88, sheen=0.4), parent=p, loc=(0, 0.05, -0.12), rot=(0.4, 0, 0))
    return p, scr, th


def wpos(o):
    return o.matrix_world.translation.copy()


def track(o, target, axis='-Y'):
    d = Vector(target) - o.location
    o.rotation_euler = d.to_track_quat(axis, 'Z').to_euler()


def walk_pose(t, speed=1.9, amp=0.38):
    s = math.sin(2 * math.pi * speed * t)
    return dict(leg_l=-amp * s, leg_r=amp * s, knee_l=0.55 * max(0.0, s), knee_r=0.55 * max(0.0, -s),
                arm_l=(amp * 0.8 * s, 0.1, 0), arm_r=(-amp * 0.8 * s, -0.1, 0), elbow_l=-0.35, elbow_r=-0.35)


# =========================================================================================== CAFETERIA (x = 0)
box('caf_floor', (16, 16, 0.1), (0, 2, -0.05), checker_mat('cafTile', (0.62, 0.6, 0.55), (0.48, 0.47, 0.44), 6, 0.35))
box('caf_back', (16, 0.2, 5), (0, 6.5, 2.5), mat('cafWall', (0.62, 0.66, 0.6), 0.8))
box('caf_ceil', (16, 12, 0.1), (0, 2, 3.5), mat('cafCeil', (0.7, 0.7, 0.68), 0.9))
for i in range(5):
    box('caf_win', (2.2, 0.05, 2.0), (-5 + i * 2.6, 6.38, 2.1), emissive('cafWin', (0.75, 0.88, 1.0), 4.0))
light('caf_sun', 'AREA', 450, (0, 5.5, 2.4), (0.9, 0.95, 1.0), size=10, rot=(math.radians(-80), 0, 0))
for x in (-2.5, 0, 2.5):
    box('caf_panel', (1.2, 0.6, 0.04), (x, 1.5, 3.4), emissive('cafPanel', (1, 1, 0.97), 6))
    light('caf_top', 'AREA', 90, (x, 1.5, 3.35), (1, 0.97, 0.92), size=1.2)
light('caf_key', 'AREA', 70, (-1.2, 0.6, 2.0), (1.0, 0.92, 0.82), size=1.4, rot=(math.radians(60), 0, math.radians(-20)))
tableM = mat('caf_table', (0.75, 0.73, 0.68), 0.35); benchM = mat('caf_bench', (0.25, 0.35, 0.5), 0.5)
for y in (2.6, 4.4):
    box('caf_tab', (5.5, 0.9, 0.06), (0, y, 0.76), tableM, bevel=0.02)
    for x in (-2.4, 2.4): box('caf_leg', (0.06, 0.06, 0.74), (x, y, 0.37), benchM)
    for dy in (-0.7, 0.7): box('caf_bench', (5.5, 0.32, 0.06), (0, y + dy, 0.45), benchM, bevel=0.02)
extras = []
for i, (x, y, rz, sk, top, hair, hc) in enumerate((
        (0.9, 5.1, 0.0, 'light', (0.15, 0.35, 0.55), 'swoop', (0.3, 0.18, 0.08)),
        (-1.7, 5.1, 0.0, 'tan', (0.6, 0.15, 0.15), 'short', (0.1, 0.06, 0.03)),
        (1.9, 3.7, math.pi, 'brown', (0.85, 0.7, 0.2), 'buzz', (0.02, 0.02, 0.02)),
        (-2.3, 3.7, math.pi, 'pale', (0.3, 0.5, 0.3), 'curly', (0.45, 0.25, 0.1)))):
    c = Char(f'bg{i}', skin=sk, hair=hair, hair_col=hc, top=top, top_kind='jacket', seed=20 + i)
    c.root.location = (x, y, 0); c.root.rotation_euler = (0, 0, rz); extras.append(c)
trayM = mat('trayM', (0.2, 0.42, 0.45), 0.3, coat=0.3)


def lunch(x, y, k):
    box(f'tray{k}', (0.46, 0.32, 0.02), (x, y, 0.8), trayM, bevel=0.012)
    cyl(f'plate{k}', 0.11, 0.015, (x - 0.07, y, 0.82), mat(f'plateM{k}', (0.92, 0.92, 0.9), 0.2, coat=0.5))
    sphere(f'apple{k}', 0.04, (x + 0.13, y - 0.06, 0.85), mat(f'appleM{k}', (0.55, 0.04, 0.03), 0.25, coat=0.6))
    box(f'milk{k}', (0.06, 0.06, 0.1), (x + 0.14, y + 0.07, 0.86), mat(f'milkM{k}', (0.9, 0.9, 0.88), 0.5), bevel=0.006)
    for j in range(5):
        box(f'fry{k}{j}', (0.012, 0.012, 0.08), (x - 0.09 + 0.015 * j, y + 0.01, 0.84), mat('fryM', (0.85, 0.6, 0.15), 0.4), rot=(1.4, 0.2 * j, 0.5 * j))


EX = -0.4                                   # Eli's seat, facing -Y toward the table at y = 2.6
eli_c = Char('eliC', **ELI)
eli_c.root.location = (EX, 3.32, 0)
lunch(EX, 2.82, 0)
PHONE_C = held_phone('phoneC')
cam_caf = camera('cam_caf', 40, 2.4)
cam_face = camera('cam_face', 36, 2.2)
# POV seat across the table (x = 1.9, facing +Y): the phone above the tray, the bright windows behind
POVX = 1.9
lunch(POVX, 2.4, 1)
PHONE2, SCR2, THUMB2 = pov_phone('phone2', ('app_up', 'app_down1', 'app_down2', 'app_mom'))
cam_phone2 = camera('cam_phone2', 42, 2.4)
GLOW_R = light('glowR', 'AREA', 0, (0, 0, 0), (1.0, 0.25, 0.2), size=0.15)
GLOW_W = light('glowW', 'AREA', 0, (0, 0, 0), (0.75, 0.82, 1.0), size=0.15)

# =========================================================================================== HALLWAY (x = 100)
HX = 100
box('h_floor', (4, 22, 0.1), (HX, 4, -0.05), checker_mat('hTile', (0.55, 0.55, 0.52), (0.42, 0.43, 0.42), 5, 0.18))
box('h_ceil', (4, 22, 0.1), (HX, 4, 3.0), mat('hCeil', (0.6, 0.6, 0.58), 0.9))
lockM = mat('locker', (0.2, 0.3, 0.42), 0.4, metal=0.3); ventM = mat('vent', (0.05, 0.07, 0.1), 0.6); handleM = mat('handle', (0.7, 0.7, 0.7), 0.2, metal=1)
for side in (-1, 1):
    box('h_wall', (0.2, 22, 3), (HX + side * 1.85, 4, 1.5), mat('hWall', (0.55, 0.56, 0.5), 0.8))
    for i in range(36):
        y = -4 + i * 0.47
        box('lock', (0.48, 0.45, 1.85), (HX + side * 1.55, y, 0.95), lockM, bevel=0.008)
        for k in range(4): box('vent', (0.02, 0.28, 0.012), (HX + side * 1.32, y, 1.6 + k * 0.035), ventM)
        box('hdl', (0.03, 0.02, 0.12), (HX + side * 1.32, y + 0.16, 1.0), handleM)
for i in range(6):
    y = -2 + i * 2.6
    box('h_panel', (1.0, 0.5, 0.04), (HX, y, 2.94), emissive('hPanel', (0.93, 1.0, 0.95), 7))
    light('h_top', 'AREA', 170, (HX, y, 2.9), (0.93, 1.0, 0.95), size=1.0)
box('h_end', (3.2, 0.1, 2.6), (HX, 14.9, 1.4), emissive('hEnd', (0.9, 0.95, 1.0), 3.0))
box('h_endB', (3.2, 0.1, 2.6), (HX, -6.5, 1.4), mat('hEndB', (0.5, 0.52, 0.48), 0.8))
light('h_key', 'AREA', 90, (HX + 0.6, 1.6, 2.0), (1.0, 0.9, 0.8), size=1.2, rot=(math.radians(60), 0, math.radians(20)))
# walking toward the camera
eli_w = Char('eliW', **ELI)
box('packW', (0.32, 0.18, 0.42), (0, 0.2, 0.3), packM, bevel=0.05, parent=eli_w.chest)
trent_w = Char('trentW', **TRENT)
trent_w.root.location = (HX - 1.0, 7.9, 0); trent_w.root.rotation_euler = (0, 0, -0.5)
bullies = []
for i, (x, y, rz, sk, top, hair, hc) in enumerate(((HX + 1.0, 7.3, 0.6, 'tan', (0.5, 0.08, 0.1), 'buzz', (0.03, 0.02, 0.02)),
                                                    (HX - 0.95, 6.8, -0.7, 'light', (0.1, 0.1, 0.12), 'short', (0.2, 0.12, 0.05)))):
    b = Char(f'bully{i}', skin=sk, hair=hair, hair_col=hc, top=top, top_kind='jacket', pants=(0.05, 0.05, 0.06), shoes=(0.9, 0.9, 0.9), seed=30 + i)
    b.root.location = (x, y, 0); b.root.rotation_euler = (0, 0, rz); bullies.append(b)
cam_walk = camera('cam_walk', 35, 2.4)
# Jay comes back (further down the same hall)
eli_j = Char('eliJ', **ELI)
eli_j.root.location = (HX + 0.15, 0.4, 0); eli_j.root.rotation_euler = (0, 0, math.pi + 0.1)
box('packJ', (0.32, 0.18, 0.42), (0, 0.2, 0.3), packM, bevel=0.05, parent=eli_j.chest)
jay = Char('jay', **JAY)
cam_jay = camera('cam_jay', 40, 2.0)

# =========================================================================================== DORM (x = 200), dawn
DX = 200
box('d_floor', (4, 4, 0.1), (DX, 0.5, -0.05), mat('wood', (0.22, 0.13, 0.07), 0.45, bump=0.1, bump_scale=8))
box('d_back', (4, 0.15, 3), (DX, 2.1, 1.5), mat('dWall', (0.32, 0.3, 0.27), 0.85))
box('d_side', (0.15, 4, 3), (DX - 1.9, 0.5, 1.5), mat('dWall2', (0.3, 0.28, 0.25), 0.85))
box('d_side2', (0.15, 4, 3), (DX + 1.9, 0.5, 1.5), mat('dWall3', (0.3, 0.28, 0.25), 0.85))
box('d_front', (4, 0.15, 3), (DX, -1.6, 1.5), mat('dWall4', (0.3, 0.28, 0.25), 0.85))
plane_img('d_dawn', str(TEX / 'dawn.png'), 1.1, 1.3, (DX - 0.8, 2.02, 1.65), rot=(math.pi / 2, 0, 0), strength=2.2)
frameW = mat('winFrame', (0.75, 0.74, 0.7), 0.5)
for (sx, sz, lx, lz) in ((1.2, 0.06, 0, 0.68), (1.2, 0.06, 0, -0.68), (0.06, 1.4, 0.58, 0), (0.06, 1.4, -0.58, 0), (0.04, 1.4, 0, 0)):
    box('wf', (sx, 0.06, sz), (DX - 0.8 + lx, 2.0, 1.65 + lz), frameW)
light('d_win', 'AREA', 70, (DX - 0.8, 1.7, 1.65), (0.75, 0.8, 1.0), size=1.2, rot=(math.radians(90), 0, math.radians(180)))
light('d_fill', 'AREA', 30, (DX + 0.6, -0.9, 1.6), (1.0, 0.85, 0.75), size=1.0, rot=(math.radians(70), 0, math.radians(20)))
box('bed', (2.0, 0.95, 0.42), (DX, 1.5, 0.21), mat('bedFrame', (0.12, 0.1, 0.09), 0.7), bevel=0.02)
box('mattress', (1.95, 0.9, 0.16), (DX, 1.5, 0.5), mat('blanket', (0.2, 0.22, 0.27), 0.95, sheen=0.6, bump=0.3, bump_scale=30), bevel=0.06, subsurf=1)
box('pillow', (0.55, 0.35, 0.14), (DX - 0.7, 1.75, 0.62), mat('pillowM', (0.7, 0.7, 0.68), 0.9), bevel=0.06, subsurf=1)
box('desk', (0.9, 0.55, 0.05), (DX + 1.35, 1.1, 0.75), mat('deskM', (0.3, 0.2, 0.12), 0.5), bevel=0.01)
box('deskleg', (0.85, 0.5, 0.72), (DX + 1.35, 1.1, 0.37), mat('deskB', (0.15, 0.1, 0.06), 0.7))
cyl('lampBase', 0.07, 0.03, (DX + 1.55, 1.2, 0.79), mat('lampM', (0.1, 0.1, 0.1), 0.3, metal=0.6))
cyl('lampPole', 0.01, 0.35, (DX + 1.55, 1.2, 0.95), mat('lampM2', (0.1, 0.1, 0.1), 0.3, metal=0.6))
cyl('lampShade', 0.1, 0.14, (DX + 1.55, 1.2, 1.15), emissive('shade', (1.0, 0.7, 0.4), 3.0), r2=0.06)
light('d_lamp', 'POINT', 55, (DX + 1.5, 1.15, 1.08), (1.0, 0.72, 0.42), size=0.12)
for k in range(3):
    box(f'noodles{k}', (0.1, 0.1, 0.11), (DX + 1.08 + 0.13 * k, 0.98 + 0.05 * (k % 2), 0.83), mat('cup', (0.85, 0.82, 0.75), 0.6), bevel=0.01)
eli_d = Char('eliD', **ELI)
eli_d.root.location = (DX, 1.15, 0.1)
PHONE_D = held_phone('phoneD')
GLOW_G = light('glowG', 'AREA', 0, (0, 0, 0), (0.3, 1.0, 0.45), size=0.15)
cam_hook = camera('cam_hook', 30, 2.2)
# POV phone at the desk (the green screen)
PHONE1, SCR1, THUMB1 = pov_phone('phone1', ('app_up',))
cam_phone1 = camera('cam_phone1', 42, 2.4)

CAMS = {'hook': cam_hook, 'phone1': cam_phone1, 'walk': cam_walk, 'jay': cam_jay, 'caf': cam_caf, 'phone2': cam_phone2, 'face': cam_face}
CHARS = [eli_c, eli_w, trent_w, eli_j, jay, eli_d] + extras + bullies


def hold(phone, ch, glow, glow_e, push=(0.0, -0.08, -0.02), one=False):
    """Put a held phone between Eli's hands (or in his right hand), screen toward his face, and its glow on his face."""
    bpy.context.view_layer.update()
    hm = wpos(ch.hand['r']) if one else (wpos(ch.hand['l']) + wpos(ch.hand['r'])) / 2
    phone.location = hm + Vector((0, -0.02, 0.06))
    hp = wpos(ch.head)
    track(phone, hp + Vector(push), '-Y')
    if glow is not None:
        glow.location = phone.location + (hp - phone.location) * 0.35
        track(glow, hp, '-Z')
        glow.data.energy = glow_e
    return hp


def state(t):
    """Set everything for time t (seconds)."""
    # ---------------- HOOK: dorm at dawn, he jolts up toward the lens
    hit = 0.25
    k = eout(seg(t, hit, hit + 0.3))
    eli_d.root.location = (DX, 1.15 - 0.12 * k, 0.1)
    eli_d.pose(sit=1.0, chest=(0.38 - 0.5 * k, 0, 0), head=(0.55 - 0.65 * k, 0, 0.05 * k), look=(0, -0.35 + 0.37 * k),
               brows=0.2 + 1.4 * k, brow_tilt=-0.2, mouth='open' if k > 0.25 else 'neutral', blink=1.0 if 1.15 < t < 1.25 else 0.0,
               arm_l=(-0.55 - 0.3 * k, 0.2 + 2.0 * k, 0), arm_r=(-0.55, -0.2, 0), elbow_l=-1.25 - 0.3 * k, elbow_r=-1.25)
    hp = hold(PHONE_D, eli_d, GLOW_G, 4.0 if t < 1.6 else 0.0, one=True)
    cam_hook.location = (DX + 0.06 + nz(t, 1) * 0.006, -0.12 + 0.12 * ease(seg(t, 0, 1.5)), 1.3 + nz(t, 2) * 0.006)
    aim(cam_hook, (DX + 0.01, 1.0, 1.1))
    cam_hook.data.dof.focus_distance = max(0.3, (hp - cam_hook.location).length - 0.05)
    # ---------------- PHONE1: POV at the desk
    PHONE1.location = (DX + 1.25, 0.6, 0.98); PHONE1.rotation_euler = (math.radians(-35), 0, 0)
    THUMB1.location = (0.045, -0.008, -0.07 + 0.03 * ease(seg(t, 2.2, 2.4)) - 0.03 * ease(seg(t, 2.4, 2.6)))
    cam_phone1.location = (DX + 1.25 + nz(t, 7) * 0.004, 0.6 - 0.23 + 0.03 * ease(seg(t, 1.5, 2.9)), 0.98 + 0.2)
    aim(cam_phone1, (DX + 1.25, 0.6, 0.98))
    cam_phone1.data.dof.focus_distance = (Vector((DX + 1.25, 0.6, 0.98)) - cam_phone1.location).length
    # ---------------- WALK: hallway, Eli walks toward the camera, head up
    wt = t - 2.9
    wy = 5.4 - 1.05 * wt
    eli_w.root.location = (HX + 0.1, wy, 0.012 * abs(math.sin(2 * math.pi * 1.9 * wt)))
    eli_w.pose(head=(-0.05, 0, 0.08 * math.sin(t * 2)), look=(0.0, 0.02), brows=0.5, brow_tilt=-0.1, mouth='smirk',
               blink=1.0 if 3.6 < t < 3.7 else 0.0, **walk_pose(wt))
    turn = ease(seg(t, 3.2, 3.7))
    trent_w.pose(head=(0, 0, 0.5 * turn), mouth='neutral' if turn < 0.5 else 'open', brows=0.3 * turn, look=(0.2 * turn, 0),
                 arm_l=(-0.1, 0.1, 0), arm_r=(-0.1, -0.1, 0))
    for i, b in enumerate(bullies):
        tb = ease(seg(t, 3.0 + 0.2 * i, 3.5 + 0.2 * i))
        b.pose(head=(0, 0, (-0.6 if i == 0 else 0.6) * tb), mouth='open' if tb > 0.5 else 'smirk', brows=0.4 * tb)
    cam_walk.location = (HX + 0.15 + nz(t, 3) * 0.01, wy - 2.3 - 0.15 * ease(seg(t, 2.9, 4.4)), 1.45 + nz(t, 4) * 0.01)
    aim(cam_walk, (HX + 0.1, wy, 1.25))
    cam_walk.data.dof.focus_distance = (cam_walk.location - Vector((HX + 0.1, wy, 1.3))).length
    # ---------------- JAY: steps in from the right, sheepish
    jk = eout(seg(t, 4.4, 4.95))
    jay.root.location = (HX + 0.75 - 0.8 * jk, 1.45, 0); jay.root.rotation_euler = (0, 0, -0.9 * (1 - jk) - 0.1)
    jw = walk_pose(t - 4.4, 1.9, 0.3 * (1 - jk))
    scr = ease(seg(t, 4.9, 5.3))
    jay.pose(head=(0.08, 0, -0.18 * scr), look=(0.05, -0.02 - 0.1 * ease(seg(t, 5.5, 5.8))), brows=0.6, brow_tilt=-0.6,
             mouth='smirk' if 4.95 < t < 5.4 or t > 5.9 else 'open' if t > 5.4 else 'neutral', blink=1.0 if 5.0 < t < 5.1 else 0.0, **jw)
    eli_j.pose(head=(0.0, 0, 0.12), arm_l=(-0.05, 0.1, 0), arm_r=(-0.05, -0.1, 0), elbow_l=-0.4, elbow_r=-0.4)
    cam_jay.location = (HX + 0.85 + nz(t, 5) * 0.006, -0.5 + 0.12 * ease(seg(t, 4.4, 6.2)), 1.62 + nz(t, 6) * 0.006)
    bpy.context.view_layer.update()
    jh = wpos(jay.head)
    aim(cam_jay, jh + Vector((0.02, 0, -0.05)))
    cam_jay.data.dof.focus_distance = (jh - cam_jay.location).length
    # ---------------- CAF: lunch, the phone buzzes, his smile drops
    drop = ease(seg(t, 6.75, 7.15))
    eli_c.pose(sit=1.0, chest=(0.22, 0, 0), head=(0.35 + 0.1 * drop, 0, 0), look=(0, -0.3), brows=0.4 + 0.3 * drop, brow_tilt=-0.8 * drop,
               mouth='smirk' if drop < 0.4 else 'sad', arm_l=(-0.95, 0.2, 0), arm_r=(-0.95, -0.2, 0), elbow_l=-1.35, elbow_r=-1.35,
               blink=1.0 if 6.5 < t < 6.6 else 0.0)
    buzz = 0.004 * math.sin(t * 160) * (6.55 < t < 6.95)
    # ---------------- FACE: he looks up from the phone into the lens
    up = eout(seg(t, 11.5, 11.9))
    if t >= 11.4:
        eli_c.pose(sit=1.0, chest=(0.22 - 0.15 * up, 0, 0), head=(0.45 - 0.55 * up, 0, 0), look=(0, -0.3 + 0.33 * up), brows=0.6,
                   brow_tilt=-0.7, mouth='sad', arm_l=(-0.95, 0.2, 0), arm_r=(-0.95, -0.2, 0), elbow_l=-1.35, elbow_r=-1.35,
                   blink=1.0 if 12.7 < t < 12.8 else 0.0)
    glow_r = 0.0
    if 6.2 <= t < 7.4: glow_r = 1.5 * drop
    hp = hold(PHONE_C, eli_c, GLOW_R, glow_r)
    PHONE_C.location += Vector((buzz, 0, 0))
    cam_caf.location = (EX + 0.18 + nz(t, 9) * 0.006, 1.72 + 0.12 * ease(seg(t, 6.2, 7.4)), 1.12 + nz(t, 10) * 0.006)
    aim(cam_caf, (EX, 3.2, 0.98))
    cam_caf.data.dof.focus_distance = (hp - cam_caf.location).length
    GLOW_W.data.energy = 2.0 if t >= 11.4 else 0.0
    GLOW_W.location = hp + Vector((0.03, -0.32, -0.25)); track(GLOW_W, hp, '-Z')
    cam_face.location = hp + Vector((0.03 + nz(t, 8) * 0.003, -0.8 + 0.1 * ease(seg(t, 11.4, 13.6)), 0.0))
    aim(cam_face, hp + Vector((0, 0, -0.01)))
    cam_face.data.dof.focus_distance = (hp - cam_face.location).length - 0.1
    # ---------------- PHONE2: POV across the table, the crash, then Mom's text
    which = 1 if t < 8.8 else 2 if t < 10.2 else 3
    for i, s in enumerate(SCR2):
        s.hide_render = i != which
    PHONE2.location = (POVX, 2.25, 0.97 + 0.003 * math.sin(t * 150) * (10.2 < t < 10.5)); PHONE2.rotation_euler = (math.radians(-35), 0, 0)
    THUMB2.location = (0.045, -0.008, -0.07 + 0.03 * ease(seg(t, 8.5, 8.7)) - 0.03 * ease(seg(t, 8.7, 8.9)))
    cam_phone2.location = (POVX + nz(t, 11) * 0.004, 2.25 - 0.23 + 0.04 * ease(seg(t, 7.4, 11.4)), 0.97 + 0.2)
    aim(cam_phone2, (POVX, 2.25, 0.97))
    cam_phone2.data.dof.focus_distance = (Vector((POVX, 2.25, 0.97)) - cam_phone2.location).length


ANIMATED = [cam_hook, cam_phone1, cam_walk, cam_jay, cam_caf, cam_face, cam_phone2, PHONE_D, PHONE_C, PHONE1, PHONE2, THUMB1, THUMB2,
            GLOW_G, GLOW_R, GLOW_W]
ENERGY = [GLOW_G, GLOW_R, GLOW_W]
HIDE_KEYED = SCR2
