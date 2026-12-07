"""Last $100, Episode 1 — Blender scene. Built and rendered by tools/render3d.py (frames -> build/frames/f_####.png).
Shots (t in seconds, 30 fps):
  0.0-1.5  CAF    cafeteria: Trent knocks Eli's lunch tray; food flies at the camera (hook)
  1.5-2.9  HALL   over Trent's shoulder: he films Eli at the lockers ("Nice shoes, charity case.")
  2.9-3.6  SHOE   floor level: Eli's split, taped shoe
  3.6-6.0  JAY    over Eli's shoulder: his best friend Jay looks away ("Not here, Eli. People are watching.")
  6.0-7.3  DORM   night, rain on the window, Eli alone on his bed with his wallet
  7.3-8.5  WALLET close: one $100 note and Mom's folded note
  8.5-11.4 PHONE  POV: job listing -> Lucky Spin -> trading app
  11.4-13.6 FACE  Eli looks up into the lens (peak; 'A, B OR C? COMMENT NOW')
  still @18.4 NOTE  Mom's note unfolded (rewatch clue)"""
import sys, math, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent / 'engine3d'))
import bpy
from mathutils import Vector
from lib3d import *

TEX = HERE / 'build' / 'tex'
S = setup(res=(540, 960), samples=14)
world((0.008, 0.01, 0.016), 1.0)
FONT = bpy.data.fonts.load(str(HERE.parent.parent / 'engine' / 'fonts' / 'BebasNeue-Regular.ttf'))

SHOTS = [  # (name, start, end, frame step)
    ('caf', 0.0, 1.5, 1), ('hall', 1.5, 2.9, 1), ('shoe', 2.9, 3.6, 2), ('jay', 3.6, 6.0, 2), ('dorm', 6.0, 7.3, 2),
    ('wallet', 7.3, 8.5, 2), ('phone', 8.5, 11.4, 2), ('face', 11.4, 12.0, 1), ('face', 12.0, 13.6, 2)]
STILLS = [('note', 18.4)]

# =========================================================================================== CAFETERIA (x = 0)
box('caf_floor', (16, 16, 0.1), (0, 2, -0.05), checker_mat('cafTile', (0.62, 0.6, 0.55), (0.48, 0.47, 0.44), 6, 0.35))
box('caf_back', (16, 0.2, 5), (0, 6.5, 2.5), mat('cafWall', (0.62, 0.66, 0.6), 0.8))
box('caf_ceil', (16, 12, 0.1), (0, 2, 3.5), mat('cafCeil', (0.7, 0.7, 0.68), 0.9))
for i in range(5):
    box('caf_win', (2.2, 0.05, 2.0), (-5 + i * 2.6, 6.38, 2.1), emissive('cafWin', (0.75, 0.88, 1.0), 4.0))
light('caf_sun', 'AREA', 900, (0, 5.5, 2.4), (0.9, 0.95, 1.0), size=10, rot=(math.radians(-80), 0, 0))
for x in (-2.5, 0, 2.5):
    box('caf_panel', (1.2, 0.6, 0.04), (x, 1.5, 3.4), emissive('cafPanel', (1, 1, 0.97), 6))
    light('caf_top', 'AREA', 240, (x, 1.5, 3.35), (1, 0.97, 0.92), size=1.2)
light('caf_key', 'AREA', 140, (-1.6, -2.4, 2.4), (1.0, 0.92, 0.82), size=1.6, rot=(math.radians(55), 0, math.radians(-35)))
tableM = mat('caf_table', (0.75, 0.73, 0.68), 0.35); benchM = mat('caf_bench', (0.25, 0.35, 0.5), 0.5)
for y in (2.6, 4.4):
    box('caf_tab', (5.5, 0.9, 0.06), (0, y, 0.76), tableM, bevel=0.02)
    for x in (-2.4, 2.4): box('caf_leg', (0.06, 0.06, 0.74), (x, y, 0.37), benchM)
    for dy in (-0.7, 0.7): box('caf_bench', (5.5, 0.32, 0.06), (0, y + dy, 0.45), benchM, bevel=0.02)
extras = []
for i, (x, y, rz, sk, top, hair, hc) in enumerate((
        (-1.6, 1.9, 0.0, 'tan', (0.6, 0.15, 0.15), 'short', (0.1, 0.06, 0.03)),
        (0.9, 1.9, 0.0, 'light', (0.15, 0.35, 0.55), 'swoop', (0.3, 0.18, 0.08)),
        (1.9, 3.7, math.pi, 'brown', (0.85, 0.7, 0.2), 'buzz', (0.02, 0.02, 0.02)),
        (-2.2, 3.7, math.pi, 'pale', (0.3, 0.5, 0.3), 'curly', (0.45, 0.25, 0.1)))):
    c = Char(f'bg{i}', skin=sk, hair=hair, hair_col=hc, top=top, top_kind='jacket', seed=20 + i)
    c.root.location = (x, y, 0); c.root.rotation_euler = (0, 0, rz); extras.append(c)

eli = Char('eli', skin='brown', hair='curly', top=(0.33, 0.34, 0.36), pants=(0.16, 0.22, 0.34), shoes=(0.42, 0.42, 0.4), worn_shoes=True, seed=3)
trent = Char('trent', skin='pale', hair='swoop', hair_col=(0.55, 0.42, 0.18), top=(0.08, 0.16, 0.1), top_kind='jacket', pants=(0.03, 0.03, 0.035), shoes=(0.92, 0.92, 0.9), height=1.07, width=1.1, seed=5, eye_col=(0.15, 0.3, 0.35))
eli.root.location = (0, 0, 0)
trent.root.location = (0.62, -0.05, 0); trent.root.rotation_euler = (0, 0, -math.pi / 2 + 0.25)
TRAY = empty('tray')
trayM = mat('trayM', (0.2, 0.42, 0.45), 0.3, coat=0.3)
box('tray_b', (0.46, 0.32, 0.02), (0, 0, 0), trayM, bevel=0.012, parent=TRAY)
FOOD = []
def food(obj, v, spin):
    FOOD.append((obj, Vector(obj.location), Vector(v), Vector(spin)))
food(sphere('apple', 0.04, (0.12, -0.05, 0.05), mat('appleM', (0.55, 0.04, 0.03), 0.25, coat=0.6)), (0.9, -1.9, 1.0), (5, 3, 2))
food(box('milk', (0.06, 0.06, 0.1), (-0.12, 0.05, 0.06), mat('milkM', (0.9, 0.9, 0.88), 0.5), bevel=0.006), (-1.3, -1.0, 2.2), (-4, 6, 1))
food(cyl('plate', 0.11, 0.015, (0.0, 0.03, 0.02), mat('plateM', (0.92, 0.92, 0.9), 0.2, coat=0.5)), (-1.9, -0.3, 2.6), (2, -3, 4))
for k in range(7):
    food(box('fry', (0.012, 0.012, 0.08), (-0.02 + 0.01 * k, 0.02, 0.05), mat('fryM', (0.85, 0.6, 0.15), 0.4), rot=(0.3 * k, 0.2, 0.5 * k)),
         (-0.9 + 0.35 * k, -2.3 - 0.1 * k, 1.6 + 0.25 * k), (6 - k, 2 + k, 3))
cam_caf = camera('cam_caf', 26, 2.8)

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
light('h_key', 'AREA', 60, (HX - 0.8, 0.0, 2.0), (1.0, 0.9, 0.8), size=1.0, rot=(math.radians(70), 0, math.radians(-150)))
eli_h = Char('eliH', skin='brown', hair='curly', top=(0.33, 0.34, 0.36), pants=(0.16, 0.22, 0.34), shoes=(0.42, 0.42, 0.4), worn_shoes=True, seed=3)
eli_h.root.location = (HX + 0.75, 2.4, 0); eli_h.root.rotation_euler = (0, 0, 0.25)
packM = mat('pack', (0.12, 0.13, 0.14), 0.8, bump=0.3, bump_scale=120)
box('pack', (0.32, 0.18, 0.42), (0, 0.2, 0.3), packM, bevel=0.05, parent=eli_h.chest)
trent_h = Char('trentH', skin='pale', hair='swoop', hair_col=(0.55, 0.42, 0.18), top=(0.08, 0.16, 0.1), top_kind='jacket', pants=(0.03, 0.03, 0.035), shoes=(0.92, 0.92, 0.9), height=1.07, width=1.1, seed=5, eye_col=(0.15, 0.3, 0.35))
trent_h.root.location = (HX + 0.15, -0.55, 0); trent_h.root.rotation_euler = (0, 0, math.pi - 0.2)
PHONE_T = empty('phoneT', parent=trent_h.hand['l']); PHONE_T.location = (0, -0.02, -0.1); PHONE_T.rotation_euler = (math.radians(-90), 0, 0)
phoneM = mat('phoneBody', (0.02, 0.02, 0.025), 0.25, coat=0.8)
box('phT', (0.075, 0.009, 0.155), (0, 0, 0), phoneM, bevel=0.008, parent=PHONE_T)
plane_img('phTscreen', str(TEX / 'app_rec.png'), 0.068, 0.147, (0, -0.0055, 0), rot=(math.pi / 2, 0, math.pi), parent=PHONE_T, strength=1.6)
bullies = []
for i, (x, y, rz, sk, top, hair, hc) in enumerate(((HX + 1.25, 1.2, math.pi - 0.9, 'tan', (0.5, 0.08, 0.1), 'buzz', (0.03, 0.02, 0.02)),
                                                    (HX - 0.45, 1.3, math.pi + 0.7, 'light', (0.1, 0.1, 0.12), 'short', (0.2, 0.12, 0.05)))):
    b = Char(f'bully{i}', skin=sk, hair=hair, hair_col=hc, top=top, top_kind='jacket', pants=(0.05, 0.05, 0.06), shoes=(0.9, 0.9, 0.9), seed=30 + i)
    b.root.location = (x, y, 0); b.root.rotation_euler = (0, 0, rz); bullies.append(b)
cam_hall = camera('cam_hall', 30, 2.4)
cam_shoe = camera('cam_shoe', 30, 2.0)
# Jay and his new friends further down the hall
jay = Char('jay', skin='light', hair='buzz', hair_col=(0.09, 0.05, 0.025), top=(0.05, 0.08, 0.2), sleeves=(0.8, 0.76, 0.66), top_kind='jacket', pants=(0.55, 0.47, 0.34), shoes=(0.9, 0.9, 0.88), height=1.03, seed=4, eye_col=(0.1, 0.2, 0.3))
jay.root.location = (HX + 0.05, 7.6, 0)
friends = []
for i, (x, y, rz, sk, top, hair, hc) in enumerate(((HX - 0.6, 8.0, 0.5, 'pale', (0.7, 0.7, 0.72), 'swoop', (0.5, 0.35, 0.15)),
                                                    (HX + 0.65, 8.1, -0.6, 'tan', (0.45, 0.1, 0.12), 'short', (0.05, 0.03, 0.02)))):
    f = Char(f'friend{i}', skin=sk, hair=hair, hair_col=hc, top=top, top_kind='jacket', pants=(0.08, 0.08, 0.1), seed=40 + i)
    f.root.location = (x, y, 0); f.root.rotation_euler = (0, 0, rz); friends.append(f)
eli_j = Char('eliJ', skin='brown', hair='curly', top=(0.33, 0.34, 0.36), pants=(0.16, 0.22, 0.34), shoes=(0.42, 0.42, 0.4), worn_shoes=True, seed=3)
eli_j.root.location = (HX + 1.2, 4.6, 0); eli_j.root.rotation_euler = (0, 0, math.pi + 0.15)
box('packJ', (0.32, 0.18, 0.42), (0, 0.2, 0.3), packM, bevel=0.05, parent=eli_j.chest)
cam_jay = camera('cam_jay', 40, 2.0)

# =========================================================================================== DORM (x = 200)
DX = 200
box('d_floor', (4, 4, 0.1), (DX, 0.5, -0.05), mat('wood', (0.22, 0.13, 0.07), 0.45, bump=0.1, bump_scale=8))
box('d_back', (4, 0.15, 3), (DX, 2.1, 1.5), mat('dWall', (0.32, 0.3, 0.27), 0.85))
box('d_side', (0.15, 4, 3), (DX - 1.9, 0.5, 1.5), mat('dWall2', (0.3, 0.28, 0.25), 0.85))
box('d_side2', (0.15, 4, 3), (DX + 1.9, 0.5, 1.5), mat('dWall3', (0.3, 0.28, 0.25), 0.85))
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
box('bed', (2.0, 0.95, 0.42), (DX, 1.5, 0.21), mat('bedFrame', (0.12, 0.1, 0.09), 0.7), bevel=0.02)
box('mattress', (1.95, 0.9, 0.16), (DX, 1.5, 0.5), mat('blanket', (0.2, 0.22, 0.27), 0.95, sheen=0.6, bump=0.3, bump_scale=30), bevel=0.06, subsurf=1)
box('pillow', (0.55, 0.35, 0.14), (DX - 0.7, 1.75, 0.62), mat('pillowM', (0.7, 0.7, 0.68), 0.9), bevel=0.06, subsurf=1)
box('desk', (0.9, 0.55, 0.05), (DX + 1.35, 1.1, 0.75), mat('deskM', (0.3, 0.2, 0.12), 0.5), bevel=0.01)
box('deskleg', (0.85, 0.5, 0.72), (DX + 1.35, 1.1, 0.37), mat('deskB', (0.15, 0.1, 0.06), 0.7))
cyl('lampBase', 0.07, 0.03, (DX + 1.55, 1.2, 0.79), mat('lampM', (0.1, 0.1, 0.1), 0.3, metal=0.6))
cyl('lampPole', 0.01, 0.35, (DX + 1.55, 1.2, 0.95), mat('lampM2', (0.1, 0.1, 0.1), 0.3, metal=0.6))
cyl('lampShade', 0.1, 0.14, (DX + 1.55, 1.2, 1.15), emissive('shade', (1.0, 0.7, 0.4), 3.0), r2=0.06)
LAMP = light('d_lamp', 'POINT', 55, (DX + 1.5, 1.15, 1.08), (1.0, 0.72, 0.42), size=0.12)
box('noodles', (0.1, 0.1, 0.11), (DX + 1.15, 1.0, 0.83), mat('cup', (0.85, 0.82, 0.75), 0.6), bevel=0.01)
eli_d = Char('eliD', skin='brown', hair='curly', top=(0.33, 0.34, 0.36), pants=(0.16, 0.22, 0.34), shoes=(0.42, 0.42, 0.4), worn_shoes=True, seed=3)
eli_d.root.location = (DX, 1.15, 0.1)
cam_dorm = camera('cam_dorm', 32, 2.2)
# wallet + the note (close-up props, in his lap)
WALLET = empty('wallet')
leather = mat('leather', (0.16, 0.08, 0.04), 0.55, bump=0.25, bump_scale=90)
box('w_left', (0.1, 0.008, 0.09), (-0.052, 0, 0), leather, bevel=0.004, parent=WALLET, rot=(0, 0, 0.12))
box('w_right', (0.1, 0.008, 0.09), (0.052, 0, 0), leather, bevel=0.004, parent=WALLET, rot=(0, 0, -0.12))
plane_img('bill', str(TEX / 'bill.png'), 0.15, 0.065, (0.02, -0.006, 0.03), rot=(math.pi / 2, 0, 0.08), parent=WALLET, emit=False)
plane_img('noteCorner', str(TEX / 'note.png'), 0.08, 0.07, (-0.04, -0.007, -0.01), rot=(math.pi / 2, 0, -0.2), parent=WALLET, emit=False)
cam_wallet = camera('cam_wallet', 55, 2.0)
# POV phone
PHONE = empty('phone')
box('phB', (0.075, 0.009, 0.155), (0, 0, 0), phoneM, bevel=0.008, parent=PHONE)
SCREENS = [plane_img(f'scr{k}', str(TEX / f'app_{k}.png'), 0.068, 0.147, (0, -0.0056, 0), rot=(math.pi / 2, 0, 0), parent=PHONE, strength=1.5)
           for k in ('job', 'spin', 'trade')]
skP = mat('povSkin', SKIN['brown'], 0.5, sss=0.18)
sphere('povPalm', 0.05, (0.0, 0.03, -0.075), skP, scale=(0.9, 0.5, 1.0), parent=PHONE)
THUMB = sphere('povThumb', 0.013, (0.045, -0.008, -0.07), skP, scale=(1, 0.8, 2.0), parent=PHONE, rot=(0.2, 0, -0.5))
capsule('povSleeve', 0.05, 0.3, mat('povSlv', (0.33, 0.34, 0.36), 0.88, sheen=0.4), parent=PHONE, loc=(0, 0.05, -0.12), rot=(0.4, 0, 0))
PHONE_GLOW = light('phoneGlow', 'AREA', 0, (0, -0.06, 0), (0.7, 0.8, 1.0), size=0.12, parent=PHONE, rot=(math.radians(90), 0, 0))
cam_phone = camera('cam_phone', 42, 2.4)
cam_face = camera('cam_face', 36, 2.2)
FACE_GLOW = light('faceGlow', 'AREA', 0, (DX, 0.5, 0.95), (0.6, 0.75, 1.0), size=0.15)
NOTE = plane_img('noteFlat', str(TEX / 'note.png'), 0.24, 0.21, (DX + 0.5, 1.4, 0.585), rot=(0, 0, 0.15), emit=False)
cam_note = camera('cam_note', 38, 4.0)

CAMS = {'caf': cam_caf, 'hall': cam_hall, 'shoe': cam_shoe, 'jay': cam_jay, 'dorm': cam_dorm, 'wallet': cam_wallet,
        'phone': cam_phone, 'face': cam_face, 'note': cam_note}
CHARS = [eli, trent, eli_h, trent_h, jay, eli_j, eli_d] + extras + bullies + friends


def wpos(o):
    return o.matrix_world.translation.copy()


def state(t):
    """Set everything for time t (seconds)."""
    # ---------------- cafeteria
    hit = 0.25
    blink = 1.0 if 1.1 < t < 1.2 else 0.0
    if t < hit:
        eli.pose(arm_l=(-0.45, -0.22, 0), arm_r=(-0.45, 0.22, 0), elbow_l=-1.15, elbow_r=-1.15, look=(0.0, -0.1), head=(0.12, 0, 0),
                 brows=0.0, brow_tilt=0.4, mouth='neutral')
    else:
        k = eout(seg(t, hit, hit + 0.35))
        eli.pose(arm_l=(-0.45 - 0.7 * k, -0.22 + 0.5 * k, 0), arm_r=(-0.45 - 0.7 * k, 0.22 - 0.5 * k, 0), elbow_l=-1.15 - 0.4 * k,
                 elbow_r=-1.15 - 0.4 * k, head=(0.12 - 0.25 * k, 0, 0), chest=(-0.08 * k, 0, 0), look=(0, 0.05),
                 brows=1.3 * k, brow_tilt=0.5, mouth='open' if k > 0.2 else 'neutral', blink=blink)
    sw = eout(seg(t, 0.05, hit + 0.1))
    trent.pose(arm_r=(-0.4 - 1.0 * sw, -0.6 + 0.5 * sw, 0.3 * sw), elbow_r=-0.3, head=(0, 0, 0.15), mouth='smirk', brows=-0.3, brow_tilt=-0.6,
               look=(0.15, 0))
    tray0 = Vector((0, -0.4, 0.98))
    if t < hit:
        bpy.context.view_layer.update()
        hm = (wpos(eli.hand['l']) + wpos(eli.hand['r'])) / 2
        tray0 = hm + Vector((0, -0.05, 0.0))
    state.tray0 = tray0 if t < hit else getattr(state, 'tray0', tray0)
    tray0 = state.tray0
    if t < hit:
        TRAY.location = tray0 + Vector((0, 0, 0.005 * math.sin(t * 12))); TRAY.rotation_euler = (0, 0, 0)
    else:
        tau = (t - hit) * 0.42
        TRAY.location = tray0 + Vector((-1.6 * tau, -0.6 * tau, 1.6 * tau - 4.9 * tau * tau)); TRAY.rotation_euler = (-2 * tau, -7 * tau, 1.5 * tau)
    for o, p0, v, spin in FOOD:
        if t < hit:
            o.location = tray0 + p0
        else:
            tau = (t - hit) * 0.42
            o.location = tray0 + p0 + v * tau + Vector((0, 0, -4.9 * tau * tau))
        o.rotation_euler = tuple(spin * max(0.0, t - hit) * 0.42)
    for i, c in enumerate(extras):
        turn = ease(seg(t, 0.5 + 0.1 * i, 0.9 + 0.1 * i))
        c.pose(sit=1.0, head=(0, 0, (0.7 if i % 2 else -0.7) * turn), mouth='open' if turn > 0.5 and i < 2 else 'smirk', arm_l=(-0.9, 0.1, 0), arm_r=(-0.9, -0.1, 0), elbow_l=-0.6, elbow_r=-0.6)
    cam_caf.location = (0.08 + nz(t, 1) * 0.01, -1.55 + 0.1 * ease(seg(t, 0, 1.5)), 1.22 + nz(t, 2) * 0.01)
    aim(cam_caf, (0.0, 0, 1.5))
    cam_caf.data.dof.focus_distance = 1.45
    # ---------------- hallway
    lt = t - 1.5
    eli_h.pose(head=(0.45, 0, -0.1), look=(0.0, -0.25), arm_l=(-0.25, 0.05, 0), arm_r=(-0.25, -0.05, 0), elbow_l=-1.6, elbow_r=-1.6,
               brows=0.4, brow_tilt=1.0, mouth='sad', blink=1.0 if 2.3 < t < 2.4 else 0.0, leg_l=0.05 * ease(seg(t, 3.1, 3.4)))
    laugh = 0.5 + 0.5 * math.sin(t * 18)
    trent_h.pose(arm_l=(-1.3, -0.35, -0.1), elbow_l=-0.45, head=(-0.1 * laugh, 0, 0.1), mouth='open' if 1.9 < t < 2.7 else 'smirk', brows=-0.2, brow_tilt=-0.5)
    for i, b in enumerate(bullies):
        l2 = 0.5 + 0.5 * math.sin(t * 16 + i * 2)
        b.pose(head=(-0.25 * l2, 0, 0.2 * (i - 0.5)), chest=(-0.1 * l2, 0, 0), mouth='open', brows=0.3, arm_r=(-0.9 if i == 0 else -0.2, -0.2, 0), elbow_r=-0.2)
    cam_hall.location = (HX + 0.42 + nz(t, 3) * 0.012, -1.5 + 0.15 * ease(seg(t, 1.5, 2.9)), 1.72 + nz(t, 4) * 0.012)
    aim(cam_hall, (HX + 0.62, 2.4, 1.35))
    cam_hall.data.dof.focus_distance = 3.9
    cam_shoe.location = (HX + 1.05, 1.62 + 0.1 * ease(seg(t, 2.9, 3.6)), 0.1)
    aim(cam_shoe, (HX + 0.78, 2.15, 0.05))
    cam_shoe.data.dof.focus_distance = 0.62
    # ---------------- Jay
    look_away = ease(seg(t, 4.35, 4.75)); turn = ease(seg(t, 5.25, 5.95))
    jay.pose(head=(0.05 + 0.15 * look_away, 0, -0.55 * look_away + 0.3 * turn), look=(-0.35 * look_away, -0.08 * look_away),
             brows=0.2, brow_tilt=0.6 * look_away, mouth='sad' if look_away > 0.4 else 'neutral', blink=1.0 if 4.1 < t < 4.2 else 0.0,
             arm_l=(0, 0.1, 0), arm_r=(-0.2, -0.1, 0), elbow_r=-1.2)
    jay.root.rotation_euler = (0, 0, -1.4 * turn)
    for i, f in enumerate(friends):
        f.pose(head=(0, 0, 0.3 if i == 0 else -0.3), mouth='smirk', brows=-0.2, brow_tilt=-0.4)
    eli_j.pose(head=(-0.05, 0, 0), arm_l=(-0.2, 0.05, 0), arm_r=(-0.2, -0.05, 0), elbow_l=-1.5, elbow_r=-1.5)
    cam_jay.location = (HX + 0.3 + nz(t, 5) * 0.008, 5.75 + 0.15 * ease(seg(t, 3.6, 6.0)), 1.66 + nz(t, 6) * 0.008)
    aim(cam_jay, (HX + 0.02 - 0.1 * turn, 7.6, 1.68))
    cam_jay.data.dof.focus_distance = 1.75
    # ---------------- dorm
    slump = ease(seg(t, 6.0, 7.3))
    eli_d.pose(sit=1.0, head=(0.5 + 0.1 * slump, 0, 0), chest=(0.35, 0, 0), look=(0, -0.3), brows=0.4, brow_tilt=1.0, mouth='sad',
               arm_l=(-0.6, 0.15, 0), arm_r=(-0.6, -0.15, 0), elbow_l=-0.9, elbow_r=-0.9, blink=1.0 if 6.7 < t < 6.8 else 0.0)
    RAINMAP.inputs['Location'].default_value[1] = -t * 0.35
    cam_dorm.location = (DX + 0.35, -1.55 + 0.35 * ease(seg(t, 6.0, 7.3)), 1.15)
    aim(cam_dorm, (DX - 0.05, 1.15, 0.85))
    cam_dorm.data.dof.focus_distance = (Vector((DX, 1.15, 0.9)) - cam_dorm.location).length
    WALLET.location = (DX, 0.62, 0.64); WALLET.rotation_euler = (math.radians(-60), 0, 0)
    cam_wallet.location = (DX + 0.02, 0.32 + 0.05 * ease(seg(t, 7.3, 8.5)), 0.86)
    aim(cam_wallet, (DX, 0.62, 0.64))
    cam_wallet.data.dof.focus_distance = (Vector((DX, 0.62, 0.64)) - cam_wallet.location).length
    # ---------------- phone POV (the three ways out)
    PHONE.location = (DX + 300, 0.45, 1.0); PHONE.rotation_euler = (math.radians(-35), 0, 0)
    which = 0 if t < 9.35 else 1 if t < 10.3 else 2
    for i, s in enumerate(SCREENS):
        s.hide_render = i != which
    swipe = max(ease(seg(t, 9.2, 9.35)) - ease(seg(t, 9.35, 9.45)), ease(seg(t, 10.15, 10.3)) - ease(seg(t, 10.3, 10.4)))
    THUMB.location = (0.045, -0.008, -0.07 + 0.05 * swipe)
    PHONE_GLOW.data.energy = 0.4
    cam_phone.location = (DX + 300 + nz(t, 7) * 0.004, 0.45 - 0.23 + 0.03 * ease(seg(t, 8.5, 11.4)), 1.0 + 0.2)
    aim(cam_phone, (DX + 300, 0.45, 1.0))
    cam_phone.data.dof.focus_distance = (Vector((DX + 300, 0.45, 1.0)) - cam_phone.location).length
    # ---------------- face (he looks up into the lens)
    up = eout(seg(t, 11.5, 11.9))
    if t >= 11.4:
        eli_d.pose(sit=1.0, head=(0.45 - 0.55 * up, 0, 0), chest=(0.3 - 0.2 * up, 0, 0), look=(0, -0.3 + 0.32 * up), brows=0.4 - 0.2 * up,
                   brow_tilt=1.0 - 1.2 * up, mouth='sad' if up < 0.5 else 'neutral', arm_l=(-0.7, 0.15, 0), arm_r=(-0.7, -0.15, 0),
                   elbow_l=-1.2, elbow_r=-1.2, blink=1.0 if 12.6 < t < 12.7 else 0.0)
    FACE_GLOW.data.energy = 14.0 if t >= 11.4 else 0.0
    bpy.context.view_layer.update()
    hp = wpos(eli_d.head)
    FACE_GLOW.location = hp + Vector((0.05, -0.3, -0.25))
    cam_face.location = hp + Vector((0.03 + nz(t, 8) * 0.003, -0.62 + 0.08 * ease(seg(t, 11.4, 13.6)), 0.0))
    aim(cam_face, hp + Vector((0, 0, -0.01)))
    cam_face.data.dof.focus_distance = (hp - cam_face.location).length - 0.1
    # ---------------- note still
    cam_note.location = (DX + 0.52, 1.2, 1.2); aim(cam_note, (DX + 0.5, 1.4, 0.585)); cam_note.data.dof.focus_distance = 0.64


ANIMATED = [TRAY, cam_caf, cam_hall, cam_shoe, cam_jay, cam_dorm, cam_wallet, cam_phone, cam_face, cam_note, PHONE, THUMB, FACE_GLOW] + [o for o, *_ in FOOD]
ENERGY = [PHONE_GLOW, FACE_GLOW]
HIDE_KEYED = SCREENS
