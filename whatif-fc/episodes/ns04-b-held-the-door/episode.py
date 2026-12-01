"""ns04-b — Night Shift Rules, Episode 4 (branch B: viewers voted HOLD THE DOOR on ns03-b).
You throw your weight on the door. Long grey fingers curl round its edge through the chained gap; you slam it on them,
they slip back, you lock it. Silence. 4:00 a.m. On the hallway camera, Mr. Hale walks toward the office, and he throws a
shadow. Three knocks: "It's me. The real me. Open up, quick." Under the door: two feet, two shadows. Jump scare: its
face at the office's back window behind you: "Don't open it." Vote: A open the door / B keep it shut.
Plant: Hale's shadow on CAM 04 (6.4-8.6 s) and the shadows under the door (8.6-11.4 s, 18.4-19.5 s).
Growth format v2: 20 s, standalone hook, frame 1 = the face. Scene functions take GLOBAL time t; return = flash."""
import math
import skia
from lib import *
import horror
from characters import hale
from horror import (darkness, flicker, corridor, scare_face, glitch, cctv, crt, offscreen, ask_now, vote_card, zoom,
                    deadbolt, door_fingers, wall_clock, under_door, office_window, RED, FULL)

horror.CRT_FULL = True
horror.DARK_SCALE = 0.8


def face_gap(c, t, lt, a=1.0):
    """Frame 1 / loop: its whole face pressed into the gap of the chained office door, the chain across it."""
    c.drawRect(FULL, paint(mix('#000000', horror.WALL, 0.3 * (0.6 + 0.4 * flicker(t, 13, dead=0.3)))))
    glow(c, 540, 500, 700, '#e8f5d0', 0.22)
    if a > 0:
        scare_face(c, 560, 860, lerp(0.7, 0.98, a) + 0.02 * lt, t, open_=ease(seg(lt, 0.1, 0.9)), tilt=-4)
    # door edge (left) and frame (right) squeezing the face
    c.drawRect(skia.Rect(-400, -400, 150, H + 400), paint('#2a1a0e'))
    c.drawRect(skia.Rect(150, -400, 185, H + 400), paint('#1a0f08'))
    c.drawRect(skia.Rect(950, -400, W + 400, H + 400), paint('#0b0a09'))
    for k in range(13):   # the chain, taut across the gap
        px, py = lerp(140, 960, k / 12), 560 + 6 * math.sin(k * 1.3)
        c.drawOval(skia.Rect(px - 30, py - 16, px + 30, py + 16), paint('#c8c0b0', 1, stroke=9))
        c.drawOval(skia.Rect(px - 30, py - 16, px + 30, py + 16), paint('#000000', 0.4, stroke=3))


# =============================================================== S1 0-1.4 its face in the gap; you shove the door
def s1(c, t, f):
    lt = t
    push = ease_in(seg(lt, 0.9, 1.4))
    sx, sy = shake(lt, 16 * math.exp(-max(0, lt - 0.3) * 4) * (lt > 0.3) + 20 * push)
    c.save(); c.translate(sx - 300 * push, sy)
    face_gap(c, t, 0.6 + lt)
    c.restore()
    glitch(c, t, 0.9 * math.exp(-(lt - 0.3) * 3) if lt > 0.3 else 0.4, seed=1)
    return 0.6 * math.exp(-(lt - 0.3) * 9) if lt > 0.3 else 0.0


# =============================================================== S2 1.4-3.0 long fingers curl round the door edge
def s2(c, t, f):
    lt = t - 1.4
    c.save()
    zoom(c, 1.35 + 0.05 * lt, 700, 820)
    sx, sy = shake(lt, 8)
    c.translate(sx, sy)
    door_fingers(c, t, curl=ease_out(seg(lt, 0.1, 0.7)), push=0.15 + 0.1 * math.sin(lt * 9), light=0.5)
    c.restore()
    darkness(c, 640, 960, 820, dark=0.45, tint=0.0)
    glitch(c, t, 0.3 * math.exp(-lt * 8), seed=2)
    return 0.2 * math.exp(-lt * 12)


# =============================================================== S3 3.0-4.6 SLAM; you lock it
def s3(c, t, f):
    lt = t - 3.0
    if lt < 0.5:
        c.save(); zoom(c, 1.35, 700, 820)
        door_fingers(c, t, curl=1.0 - ease_in(seg(lt, 0.15, 0.3)), push=ease_in(seg(lt, 0.0, 0.25)), light=0.5)
        c.restore()
        darkness(c, 640, 960, 820, dark=0.45, tint=0.0)
        return 0.45 * math.exp(-(lt - 0.25) * 10) if lt > 0.25 else 0.0
    k = lt - 0.5
    c.save(); zoom(c, 1.0 + 0.04 * k, 540, 900)
    deadbolt(c, t, turn=1.0 - ease(seg(k, 0.1, 0.6)), light=0.6)
    c.restore()
    darkness(c, 540, 900, 560, dark=0.75)
    return 0.15 * math.exp(-k * 12)


# =============================================================== S4 4.6-6.4 silence. 4:00 a.m.
def s4(c, t, f):
    lt = t - 4.6
    c.save(); zoom(c, 1.0 + 0.05 * lt, 540, 860)
    wall_clock(c, t, h=4, m=0.0, light=0.55)
    c.restore()
    darkness(c, 540, 860, 640, dark=0.6)
    return 0.12 * math.exp(-lt * 12)


# =============================================================== S5 6.4-8.6 CAM 04: Hale walks to the office (shadow)
def hall_feed(cc, t, lt):
    cam = Cam(horizon=640, F=820, h=2.45, xoff=0.0)
    lamps = [(2.5, 0.8), (7, 0.9 * flicker(t, 3, dead=0.15)), (11.5, 0.7), (16, 0.6), (20, 0.4)]
    corridor(cc, t, cam, lamps=lamps, length=24, end_glow=0.7)
    Z = lerp(9.0, 4.6, ease(seg(lt, 0.0, 2.2)))
    X = -0.2
    x, y = cam.p(X, Z)
    sx_, sy_ = cam.p(X + 0.25, Z - 1.7)   # his shadow on the carpet, thrown toward the camera by the lamp behind him
    sh = cam.s(Z, 1.0)
    path = skia.Path()
    path.moveTo(x - sh * 0.18, y); path.lineTo(x + sh * 0.18, y); path.lineTo(sx_ + sh * 0.12, sy_); path.lineTo(sx_ - sh * 0.12, sy_)
    path.close()
    cc.drawPath(path, paint('#000000', 0.75, blur=4))
    cc.drawOval(skia.Rect(x - sh * 0.3, y - sh * 0.05, x + sh * 0.3, y + sh * 0.05), paint('#000000', 0.6, blur=4))
    hale(cc, x, y, cam.s(Z, 1.7), t * 2, view='front', light=0.8, rim='#e8f5d0', rim_a=0.4)
    cctv(cc, t, 'CAM 04  HALLWAY', '04:00:%02d' % (10 + int(lt * 3)))


def s5(c, t, f):
    lt = t - 6.4
    img = offscreen(hall_feed, t, lt)
    c.save()
    zoom(c, 1.0 + 0.04 * lt, 540, 830)
    crt(c, t, img, y0=480, y1=1180)
    c.restore()
    darkness(c, 540, 830, 800, dark=0.5, tint=0.0)
    glitch(c, t, 0.3 * math.exp(-lt * 8), seed=5)
    return 0.15 * math.exp(-lt * 12)


# =============================================================== S6 8.6-11.4 knock knock; under the door: 2 feet, 2 shadows
def s6(c, t, f):
    lt = t - 8.6
    c.save(); zoom(c, 1.0 + 0.06 * lt, 540, 960)
    sx, sy = shake(lt, 6 * (lt < 0.8) * abs(math.sin(lt * 9)))
    c.translate(sx, sy)
    under_door(c, t, feet=ease(seg(lt, 0.0, 0.3)), shadows=1.0, light=0.85, shuffle=0.4)
    c.restore()
    darkness(c, 540, 1000, 820, dark=0.5)
    return 0.12 * math.exp(-lt * 12)


# =============================================================== S7 11.4-13.6 JUMP SCARE: its face at the window behind you
def s7(c, t, f):
    lt = t - 11.4
    k = seg(lt, 0.1, 0.22)
    c.save(); zoom(c, lerp(1.0, 1.12, ease_out(k)), 540, 820)
    office_window(c, t, face=k, lt=max(0.0, lt - 0.1), blinds=lerp(1.0, 0.35, k), light=0.45)
    c.restore()
    darkness(c, 540, 820, 900, dark=0.35, tint=0.0)
    if lt > 0.1:
        ask_now(c, t, lt - 0.15)
    glitch(c, t, 1.0 * math.exp(-(lt - 0.1) * 2.2) if lt > 0.1 else 0, seed=9)
    return 0.75 * math.exp(-(lt - 0.1) * 9) if lt > 0.1 else 0.0


# =============================================================== S8 13.6-18.4 the vote
def s8(c, t, f):
    lt = t - 13.6
    under_door(c, t, feet=1.0, shadows=1.0, light=0.5, shuffle=0.4)
    darkness(c, 540, 1000, 600, dark=0.7, tint=0.0)
    c.drawRect(FULL, paint('#000000', 0.35))
    vote_card(c, t, lt, "HALE'S AT THE DOOR.\nDO YOU OPEN IT?", 'OPEN THE DOOR', 'KEEP IT SHUT', 5)
    if lt < 1.6:
        ask_now(c, t, 1.0)
    return 0.12 * math.exp(-lt * 10)


# =============================================================== S9 18.4-19.5 rewatch: count the shadows
def s9(c, t, f):
    lt = t - 18.4
    c.save(); zoom(c, 1.15 + 0.3 * ease(seg(lt, 0.0, 1.0)), 540, 1060)
    under_door(c, t, feet=1.0, shadows=1.0, light=0.85, shuffle=0.4)
    c.restore()
    darkness(c, 540, 1060, 700, dark=0.45)
    return 0.15 * math.exp(-lt * 10)


# =============================================================== S10 19.5-20.0 loop into the face in the gap
def s10(c, t, f):
    lt = t - 19.5
    face_gap(c, t, 0.3, a=ease_in(seg(lt, 0.1, 0.45)))
    glitch(c, t, 0.6 * ease_in(seg(lt, 0.1, 0.5)), seed=12)
    return 0.0


SCENES = [(0.0, 1.4, s1), (1.4, 3.0, s2), (3.0, 4.6, s3), (4.6, 6.4, s4), (6.4, 8.6, s5), (8.6, 11.4, s6),
          (11.4, 13.6, s7), (13.6, 18.4, s8), (18.4, 19.5, s9), (19.5, 20.0, s10)]
