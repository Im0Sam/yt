"""Last $100, Episode 3 (viewers' vote tied, tie-break A: SELL IT) — Blender scene. Rendered by tools/render3d.py.
Shots (t in seconds, 30 fps):
  0.0-1.5  HOOK   locker hallway: Eli slumped over his phone (red glow: SOLD, -$48), at 0.25 s his head snaps up into the lens, camera rushes in
  1.5-3.0  TRENT  over Eli's shoulder: Trent strides down the hall at him, phone up, filming (REC), crew behind ("Lost it all, charity case?")
  3.0-4.6  JAY    long lens past Trent's crew: Jay laughs along, sees Eli, looks away
  4.6-6.2  DORM   that night, rain on the window, Eli on his bed, phone buzzing
  6.2-8.2  POST   POV: Trent's post on CLIPZ (fictional app), views 2.1K -> 9.8K -> 31K
  8.2-9.8  FACE2  close on Eli in the phone light, then the phone rings (glow flicks green)
  9.8-11.4 CALL   POV: INCOMING CALL - MOM (3 missed calls), the phone vibrating
  11.4-13.6 FACE  Eli looks up from the ringing phone into the lens (peak; 'A OR B? COMMENT NOW')
  still @18.4 POST the post with the top comment ROSAS_DINER: WE'RE HIRING (rewatch clue)"""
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
    ('hook', 0.0, 1.5, 1), ('trent', 1.5, 3.0, 1), ('jay', 3.0, 4.6, 2), ('dorm', 4.6, 6.2, 2), ('post', 6.2, 8.2, 2),
    ('face2', 8.2, 9.8, 2), ('call', 9.8, 11.4, 2), ('face', 11.4, 12.0, 1), ('face', 12.0, 13.6, 2)]
STILLS = [('post', 18.4)]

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


# =========================================================================================== HALLWAY (x = 100)
HX = 100
box('h_floor', (4, 22, 0.1), (HX, 4, -0.05), checker_mat('hTile', (0.55, 0.55, 0.52), (0.42, 0.43, 0.42), 5, 0.18))
box('h_ceil', (4, 22, 0.1), (HX, 4, 3.0), mat('hCeil', (0.6, 0.6, 0.58), 0.9))
lockM = mat('locker', (0.2, 0.3, 0.42), 0.4, metal=0.3); ventM = mat('vent', (0.05, 0.07, 0.1), 0.6); handleM = mat('handle', (0.7, 0.7, 0.7), 0.2, metal=1)
for side in (-1, 1):
    box('h_wall', (0.2, 22, 3), (HX + side * 1.85, 4, 1.5), mat('hWall', (0.55, 0.56, 0.5), 0.8))
    for i in range(36):
        y = -6 + i * 0.47
        box('lock', (0.48, 0.45, 1.85), (HX + side * 1.55, y, 0.95), lockM, bevel=0.008)
        for k in range(4): box('vent', (0.02, 0.28, 0.012), (HX + side * 1.32, y, 1.6 + k * 0.035), ventM)
        box('hdl', (0.03, 0.02, 0.12), (HX + side * 1.32, y + 0.16, 1.0), handleM)
for i in range(7):
    y = -5 + i * 2.6
    box('h_panel', (1.0, 0.5, 0.04), (HX, y, 2.94), emissive('hPanel', (0.93, 1.0, 0.95), 7))
    light('h_top', 'AREA', 80, (HX, y, 2.9), (0.93, 1.0, 0.95), size=1.0)
box('h_end', (3.2, 0.1, 2.6), (HX, 14.9, 1.4), emissive('hEnd', (0.9, 0.95, 1.0), 1.6))
box('h_endB', (3.2, 0.1, 2.6), (HX, -7.5, 1.4), mat('hEndB', (0.45, 0.48, 0.46), 0.8))
light('h_key', 'AREA', 45, (HX + 0.6, 0.6, 2.0), (1.0, 0.9, 0.8), size=1.2, rot=(math.radians(60), 0, math.radians(20)))
# Eli, slumped in the middle of the hall over his phone (faces -Y)
EHY = 2.2
eli_h = Char('eliH', **ELI)
eli_h.root.location = (HX + 0.1, EHY, 0); eli_h.root.rotation_euler = (0, 0, 0.12)
box('packH', (0.32, 0.18, 0.42), (0, 0.2, 0.3), packM, bevel=0.05, parent=eli_h.chest)
PHONE_H = held_phone('phoneH')
GLOW_R = light('glowR', 'AREA', 0, (0, 0, 0), (1.0, 0.25, 0.2), size=0.15)
cam_hook = camera('cam_hook', 32, 2.2)
# Trent walks up the hall toward Eli (from -Y), filming; two hangers-on behind; Jay further back
trent = Char('trent', **TRENT)
PHONE_T = empty('phoneT', parent=trent.hand['l']); PHONE_T.location = (0, -0.02, -0.1); PHONE_T.rotation_euler = (math.radians(-90), 0, 0)
box('phT', (0.075, 0.009, 0.155), (0, 0, 0), phoneM, bevel=0.008, parent=PHONE_T)
plane_img('phTscreen', str(TEX / 'app_rec.png'), 0.068, 0.147, (0, -0.0055, 0), rot=(math.pi / 2, 0, math.pi), parent=PHONE_T, strength=1.6)
bullies = []
for i, (dx, sk, top, hair, hc) in enumerate(((0.85, 'tan', (0.5, 0.08, 0.1), 'buzz', (0.03, 0.02, 0.02)),
                                             (-0.8, 'light', (0.1, 0.1, 0.12), 'short', (0.2, 0.12, 0.05)))):
    b = Char(f'bully{i}', skin=sk, hair=hair, hair_col=hc, top=top, top_kind='jacket', pants=(0.05, 0.05, 0.06), shoes=(0.9, 0.9, 0.9), seed=30 + i)
    b.root.rotation_euler = (0, 0, math.pi + (0.25 if i == 0 else -0.25)); bullies.append((b, dx))
jay = Char('jay', **JAY)
jay.root.location = (HX + 0.4, -2.6, 0); jay.root.rotation_euler = (0, 0, math.pi + 0.15)
cam_trent = camera('cam_trent', 34, 2.4)
cam_jay = camera('cam_jay', 70, 2.0)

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
cam_dorm = camera('cam_dorm', 30, 2.2)
cam_face2 = camera('cam_face2', 36, 2.2)
cam_face = camera('cam_face', 36, 2.2)
# POV phone at the desk corner (dark room, lamp behind)
POVP = Vector((DX + 1.2, 0.62, 0.98))
PHONE_P, SCR_P, THUMB_P = pov_phone('phoneP', ('post1', 'post2', 'post3', 'call'))
cam_post = camera('cam_post', 42, 2.4)
cam_call = camera('cam_call', 42, 2.4)

CAMS = {'hook': cam_hook, 'trent': cam_trent, 'jay': cam_jay, 'dorm': cam_dorm, 'post': cam_post, 'face2': cam_face2,
        'call': cam_call, 'face': cam_face}
CHARS = [eli_h, trent, jay, eli_d] + [b for b, _ in bullies]


def hold(phone, ch, glow, glow_e, push=(0.0, -0.08, -0.02), one=False, glow2=None, glow2_e=0.0):
    """Put a held phone between Eli's hands (or in his right hand), screen toward his face, and its glow on his face."""
    bpy.context.view_layer.update()
    hm = wpos(ch.hand['r']) if one else (wpos(ch.hand['l']) + wpos(ch.hand['r'])) / 2
    phone.location = hm + Vector((0, -0.02, 0.06))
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
    # ---------------- HOOK: hallway, Eli over his phone, head snaps up into the lens at 0.25 s
    hit = 0.25
    k = eout(seg(t, hit, hit + 0.3))
    eli_h.pose(chest=(0.3 - 0.25 * k, 0, 0), head=(0.5 - 0.6 * k, 0, 0.04 * k), look=(0, -0.35 + 0.38 * k),
               brows=0.3 + 0.9 * k, brow_tilt=-0.9, mouth='sad', blink=1.0 if 1.2 < t < 1.3 else 0.0,
               arm_l=(-0.05, 0.12, 0), arm_r=(-0.75, -0.15, 0), elbow_l=-0.2, elbow_r=-1.35)
    hp = hold(PHONE_H, eli_h, GLOW_R, 2.2 if t < 1.5 else 0.0, one=True)
    push = eout(seg(t, hit, hit + 0.9))
    cam_hook.location = (HX + 0.12 + nz(t, 1) * 0.006, EHY - 1.75 + 0.75 * push, 1.5 + nz(t, 2) * 0.006)
    aim(cam_hook, hp + Vector((0, 0, -0.06)))
    cam_hook.data.dof.focus_distance = max(0.3, (hp - cam_hook.location).length - 0.05)
    # Eli in the TRENT/JAY shots: head down, phone lowered (the hook pose is held after 1.5 s)
    if t >= 1.5:
        up = ease(seg(t, 1.6, 2.0))
        eli_h.pose(chest=(0.05, 0, 0), head=(0.1, 0, 0.1 * up), look=(0, -0.05), brows=0.8, brow_tilt=-0.9, mouth='sad',
                   arm_l=(-0.05, 0.12, 0), arm_r=(-0.35, -0.12, 0), elbow_l=-0.2, elbow_r=-0.9)
        hold(PHONE_H, eli_h, GLOW_R, 0.0, one=True)
    # ---------------- TRENT: strides up the hall at Eli, phone up, filming
    tt = t - 1.5
    stop = eout(seg(t, 1.5, 2.6))
    ty = EHY - 3.4 + 2.2 * stop
    wp = walk_pose(tt, 1.9, 0.34 * (1 - stop))
    wp['arm_l'] = (-1.3, -0.35, -0.1); wp['elbow_l'] = -0.45
    laugh = 0.5 + 0.5 * math.sin(t * 18)
    trent.root.location = (HX + 0.05, ty, 0.01 * abs(math.sin(2 * math.pi * 1.9 * tt)) * (1 - stop))
    trent.root.rotation_euler = (0, 0, math.pi - 0.15)
    trent.pose(head=(-0.08 * laugh * stop, 0, 0.12), look=(0.05, 0.02), mouth='open' if 1.7 < t < 2.3 else 'smirk', brows=-0.3, brow_tilt=0.5,
               blink=1.0 if 2.75 < t < 2.85 else 0.0, **wp)
    for i, (b, dx) in enumerate(bullies):
        by = ty - 0.9 - 0.15 * i
        bw = walk_pose(tt + 0.2 * i, 1.9, 0.3 * (1 - stop))
        l2 = 0.5 + 0.5 * math.sin(t * 16 + i * 2)
        b.root.location = (HX + dx, by, 0)
        b.pose(head=(-0.2 * l2 * stop, 0, 0.15 * (0.5 - i)), chest=(-0.08 * l2 * stop, 0, 0), mouth='open', brows=0.3, **bw)
    cam_trent.location = (HX + 0.55 + nz(t, 3) * 0.008, EHY + 0.75 - 0.1 * ease(seg(t, 1.5, 3.0)), 1.62 + nz(t, 4) * 0.008)
    bpy.context.view_layer.update()
    th = wpos(trent.head)
    aim(cam_trent, th + Vector((-0.12, 0, -0.18)))
    cam_trent.data.dof.focus_distance = (th - cam_trent.location).length
    # ---------------- JAY: laughing along behind the crew, then he sees Eli and looks away
    look_away = ease(seg(t, 3.85, 4.25))
    jl = (0.5 + 0.5 * math.sin(t * 15)) * (1 - look_away)
    jay.pose(head=(-0.12 * jl + 0.2 * look_away, 0, -0.5 * look_away), chest=(-0.06 * jl, 0, 0), look=(-0.3 * look_away, -0.1 * look_away),
             mouth=('smirk' if (t * 7) % 1 < 0.5 else 'open') if t < 3.85 else 'sad', brows=0.3 + 0.4 * look_away, brow_tilt=-0.8 * look_away,
             blink=1.0 if 4.3 < t < 4.4 else 0.0, arm_l=(-0.1, 0.1, 0), arm_r=(-0.1, -0.1, 0))
    cam_jay.location = (HX - 0.75 + nz(t, 5) * 0.004, -0.6 - 0.25 * ease(seg(t, 3.0, 4.6)), 1.62 + nz(t, 6) * 0.004)
    jh = wpos(jay.head)
    aim(cam_jay, jh + Vector((0, 0, -0.12)))
    cam_jay.data.lens = 55 + 6 * ease(seg(t, 3.0, 4.6))
    cam_jay.data.dof.focus_distance = (jh - cam_jay.location).length
    # ---------------- DORM: night, rain, Eli on his bed over the phone
    ring = 9.3
    rk = t > ring
    buzz = 0.004 * math.sin(t * 160) * ((5.2 < t < 5.5) or (5.9 < t < 6.15) or (rk and (t % 0.9) < 0.55))
    up = eout(seg(t, 11.5, 11.9))
    eli_d.pose(sit=1.0, chest=(0.38 - 0.2 * up, 0, 0), head=(0.55 - 0.62 * up, 0, 0), look=(0, -0.35 + 0.38 * up),
               brows=0.6, brow_tilt=-0.9, mouth='sad', blink=1.0 if (7.0 < t < 7.1 or 9.0 < t < 9.1 or 12.8 < t < 12.9) else 0.0,
               arm_l=(-0.55, 0.2, 0), arm_r=(-0.55, -0.2, 0), elbow_l=-1.25, elbow_r=-1.25)
    pulse = 0.6 + 0.4 * math.sin(t * 9)
    hp = hold(PHONE_D, eli_d, GLOW_D, 0.0 if rk else 2.6, glow2=GLOW_G, glow2_e=(3.2 * pulse) if rk else 0.0)
    PHONE_D.location += Vector((buzz, 0, 0))
    cam_dorm.location = (DX + 0.5 + nz(t, 7) * 0.005, -0.7 + 0.25 * ease(seg(t, 4.6, 6.2)), 1.05 + nz(t, 8) * 0.005)
    aim(cam_dorm, (DX + 0.05, 1.1, 1.0))
    cam_dorm.data.dof.focus_distance = (hp - cam_dorm.location).length
    cam_face2.location = hp + Vector((0.2 + nz(t, 9) * 0.003, -0.9 + 0.12 * ease(seg(t, 8.2, 9.8)), -0.3))
    aim(cam_face2, hp + Vector((0.02, 0, -0.08)))
    cam_face2.data.dof.focus_distance = (hp - cam_face2.location).length - 0.05
    cam_face.location = hp + Vector((0.03 + nz(t, 10) * 0.003, -0.8 + 0.1 * ease(seg(t, 11.4, 13.6)), 0.0))
    aim(cam_face, hp + Vector((0, 0, -0.01)))
    cam_face.data.dof.focus_distance = (hp - cam_face.location).length - 0.1
    # ---------------- POV phone: the post (views climbing), then Mom calling
    which = 0 if t < 6.9 else 1 if t < 7.55 else 2 if t < 8.2 or t > 18 else 3
    for i, s in enumerate(SCR_P):
        s.hide_render = i != which
    vib = 0.003 * math.sin(t * 150) * (which == 3 and (t % 0.9) < 0.55)
    PHONE_P.location = POVP + Vector((vib, 0, 0)); PHONE_P.rotation_euler = (math.radians(-35), 0, 0)
    flick = ease(seg(t, 6.75, 6.85)) - ease(seg(t, 6.85, 6.95)) + ease(seg(t, 7.4, 7.5)) - ease(seg(t, 7.5, 7.6))
    THUMB_P.location = (0.045, -0.008, -0.07 + 0.03 * flick)
    cam_post.location = POVP + Vector((nz(t, 11) * 0.004, -0.23 + 0.04 * ease(seg(t, 6.2, 8.2)), 0.2))
    aim(cam_post, POVP)
    cam_post.data.dof.focus_distance = (POVP - cam_post.location).length
    cam_call.location = POVP + Vector((nz(t, 12) * 0.004, -0.21 + 0.04 * ease(seg(t, 9.8, 11.4)), 0.19))
    aim(cam_call, POVP)
    cam_call.data.dof.focus_distance = (POVP - cam_call.location).length


ANIMATED = [cam_hook, cam_trent, cam_jay, cam_dorm, cam_post, cam_face2, cam_call, cam_face, PHONE_H, PHONE_D, PHONE_P, THUMB_P,
            GLOW_R, GLOW_D, GLOW_G]
ENERGY = [GLOW_R, GLOW_D, GLOW_G]
HIDE_KEYED = SCR_P
