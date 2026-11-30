"""ns03-a — Night Shift Rules, Episode 3 (branch A: viewers voted ANSWER on ns02-b).
You answer and say your name. The line says it back, in your voice. The hallway lights die one by one toward the office;
the light under your door goes out. The torn-off bottom half of Hale's note slides under the door: rule 4 "If it learns
your name, it can open any door." 5. "It can't see in the dark." The handle turns. Silence; your flashlight dies.
Jump scare: the flashlight comes back on and its face is right in front of you. Vote: A kill the light / B run for the exit.
Plant: the torn note (10.0-12.6 s), rule 5. Scene functions take GLOBAL time t. Return value = white flash (0..1)."""
import math
import skia
from lib import *
from characters import pov_hand
from horror import (darkness, flicker, corridor, scare_face, glitch, cctv, crt, offscreen, room9_cam, office_door,
                    ask_now, vote_card, zoom, torn_note, lcd_close, dust, RED, FULL)

TORN = [("4. IF IT LEARNS YOUR NAME,", 46, '#1b1b1b'), ("    IT CAN OPEN ANY DOOR.", 46, '#1b1b1b'),
        ("5. IT CAN'T SEE IN THE DARK.", 46, '#1b1b1b'), ("", 20, '#000000'), ("- H.", 46, '#1b1b1b')]


def torn_rows(hl=()):
    return [(txt, sz, ('#b01818' if i in hl else colr)) for i, (txt, sz, colr) in enumerate(TORN)]


def room_feed(cc, t, face=0.0, lt=0.0):
    room9_cam(cc, t, swing=1.0)
    if face > 0:
        scare_face(cc, 540, 900, lerp(0.5, 1.25, face) + 0.03 * lt, t, open_=1.0, tilt=-6)
    cctv(cc, t, 'CAM 07  ROOM 9', '03:18:%02d' % int(10 + t))


def hall_feed(cc, t, lt):
    cam = Cam(horizon=640, F=820, h=2.45, xoff=0.0)
    lamps = []
    for z in (2, 6, 10, 14, 18, 22):
        off = 0.3 + (22 - z) / 20 * 1.8
        b = 0.9 if lt < off else (flicker(t, z, rate=2, dead=0.7) if lt < off + 0.18 else 0.0)
        lamps.append((z, b))
    corridor(cc, t, cam, lamps=lamps, length=24, end_glow=0.8)
    cctv(cc, t, 'CAM 04  HALLWAY', '03:18:%02d' % (30 + int(lt * 3)))


# =============================================================== S1 0-1.3 recap: its face on Room 9's camera
def s1(c, t, f):
    lt = t
    img = offscreen(room_feed, t, face=1.0, lt=lt)
    sx, sy = shake(lt, 14 * math.exp(-lt * 3))
    c.save(); c.translate(sx, sy)
    zoom(c, 1.75 - 0.35 * ease(seg(lt, 0.7, 1.3)), 540, 830)
    crt(c, t, img, y0=480, y1=1180)
    c.restore()
    glitch(c, t, 0.9 * math.exp(-(lt - 0.3) * 3) if lt > 0.3 else 0.45, seed=1)
    return 0.6 * math.exp(-(lt - 0.3) * 9) if lt > 0.3 else 0.0


# =============================================================== S2 1.3-3.4 the line says your name back
def s2(c, t, f):
    lt = t - 1.3
    c.save()
    zoom(c, 1.0 + 0.06 * lt, 540, 870)
    lcd_close(c, t, 'ROOM 9', on=1.0 if int(t * 5) % 3 else 0.6, sub='LINE OPEN  00:%02d' % (7 + int(lt)))
    # your voice, coming back: a waveform across the screen
    path = skia.Path()
    for k in range(80):
        x = 120 + k * 10.5
        amp = 60 * math.sin(k * 0.7 + t * 20) * math.sin(k / 79 * math.pi) * (0.3 + 0.7 * abs(math.sin(t * 6)))
        (path.moveTo if k == 0 else path.lineTo)(x, 960 + amp)
    c.drawPath(path, paint('#b8ff9a', 0.8, stroke=5))
    c.restore()
    darkness(c, 540, 880, 640, dark=0.7, tint=0.0)
    glitch(c, t, 0.35 * math.exp(-lt * 8), seed=2)
    return 0.2 * math.exp(-lt * 10)


# =============================================================== S3 3.4-5.8 the hall lights die, one by one, toward you
def s3(c, t, f):
    lt = t - 3.4
    img = offscreen(hall_feed, t, lt)
    c.save()
    zoom(c, 1.25 + 0.05 * lt, 540, 830)
    crt(c, t, img, y0=480, y1=1180)
    c.restore()
    darkness(c, 540, 830, 760, dark=0.55, tint=0.0)
    glitch(c, t, 0.3 * math.exp(-lt * 8), seed=3)
    return 0.2 * math.exp(-lt * 10)


# =============================================================== S4 5.8-7.8 the light under your door goes out
def s4(c, t, f):
    lt = t - 5.8
    gap = 0.75 if lt < 0.8 else (flicker(t, 4, rate=2, dead=0.6) * 0.75 if lt < 1.0 else 0.0)
    c.save()
    zoom(c, 1.6 + 0.05 * lt, 540, 1500)
    office_door(c, t, gap_light=gap, light=0.3)
    c.restore()
    darkness(c, 540, 1500, 620, dark=0.75)
    return 0.15 * math.exp(-lt * 12)


# =============================================================== S5 7.8-10.0 something slides under the door
def floor_gap(c, t, slide, light=0.4):
    d = skia.Paint()
    d.setShader(lin_shader(0, 0, W, 0, [mix('#000000', '#5a3a22', light), mix('#000000', '#4a2f1b', light * 0.8)]))
    c.drawRect(skia.Rect(-400, -400, W + 400, 850), d)
    c.drawRect(skia.Rect(-400, 600, W + 400, 620), paint('#000000', 0.4))
    c.drawRect(skia.Rect(-400, 850, W + 400, 875), paint('#000000'))
    g = skia.Paint(); g.setShader(lin_shader(0, 875, 0, H, [mix('#000000', '#2a1d13', light), mix('#000000', '#3a281a', light)]))
    c.drawRect(skia.Rect(-400, 875, W + 400, H + 400), g)
    for k in range(10):
        y = 900 + k * k * 11
        c.drawLine(-400, y, W + 400, y, paint('#000000', 0.25, stroke=3))
    c.save()
    c.clipRect(skia.Rect(-400, 870, W + 400, H + 400))
    c.translate(540, lerp(700, 1080, slide)); c.scale(1.35, 0.62)
    torn_note(c, 0, 0, 2, 1.05, torn_rows(), a=1.0)
    c.restore()


def s5(c, t, f):
    lt = t - 7.8
    slide = ease_out(seg(lt, 0.15, 1.3)) * (1 - 0.04 * math.sin(lt * 30) * (lt < 1.3))
    c.save()
    zoom(c, 1.0 + 0.05 * lt, 540, 1000)
    floor_gap(c, t, slide)
    c.restore()
    darkness(c, 560, 1050, 620, dark=0.8)
    return 0.15 * math.exp(-lt * 12)


# =============================================================== S6 10.0-12.6 the torn note: rule 4 (and rule 5: the plant)
def note_close(c, t, lt, hl, focus_y):
    c.drawRect(FULL, paint('#1a120c'))
    k = ease_out(seg(lt, 0, 0.5))
    c.save()
    zoom(c, 1.55 - 0.15 * k + 0.03 * lt, 540, 820)
    torn_note(c, 540, 820, -2, 1.3, torn_rows(hl))
    c.restore()
    darkness(c, 520 + 15 * math.sin(t * 2), focus_y, 470, dark=0.9)


def s6(c, t, f):
    lt = t - 10.0
    note_close(c, t, lt, (0, 1), 640)
    return 0.2 * math.exp(-lt * 12)


# =============================================================== S7 12.6-14.6 the handle turns
def s7(c, t, f):
    lt = t - 12.6
    h = ease_in(seg(lt, 0.3, 1.7))
    c.save()
    zoom(c, 1.5 + 0.1 * lt, 820, 1000)
    office_door(c, t, handle=h, gap_light=0.0, light=0.38, shake_amt=0.12 * (lt > 1.5))
    c.restore()
    darkness(c, 800, 1000, 520, dark=0.85)
    return 0.12 * math.exp(-lt * 12)


# =============================================================== S8 14.6-16.4 fake calm, then your flashlight dies
def s8(c, t, f):
    lt = t - 14.6
    on = 1.0 if lt < 0.9 else (flicker(t, 31, rate=2.5, dead=0.6) if lt < 1.25 else 0.0)
    office_door(c, t, handle=0.0, gap_light=0.0, light=0.3 * on + 0.02)
    darkness(c, 560, 880, 520, dark=0.97 if on else 1.0, tint=0.12 * on)
    pov_hand(c, 760, 1500, 1.25, t, ang=-25, on=on)
    return 0.0


# =============================================================== S9 16.4-18.6 JUMP SCARE: light back on, it's right there
def s9(c, t, f):
    lt = t - 16.4
    if lt < 0.1:
        c.drawRect(FULL, paint('#000000'))
        return 0.0
    k = ease_out(seg(lt, 0.1, 0.22))
    sx, sy = shake(lt, 20 * math.exp(-lt * 4))
    c.save(); c.translate(sx, sy)
    c.drawRect(FULL, paint('#0b0a09'))
    scare_face(c, 540, 930, lerp(0.85, 1.05, k) + 0.03 * lt, t, open_=ease(seg(lt, 0.15, 1.0)), tilt=-8)
    darkness(c, 540, 900, 560, dark=0.96, tint=0.12)
    c.restore()
    pov_hand(c, 760, 1560, 1.25, t, ang=-25, on=1.0)
    ask_now(c, t, lt - 0.15)
    glitch(c, t, 1.0 * math.exp(-(lt - 0.1) * 2.2), seed=9)
    return 0.75 * math.exp(-(lt - 0.1) * 9)


# =============================================================== S10 18.6-23.6 the vote
def s10(c, t, f):
    lt = t - 18.6
    c.drawRect(FULL, paint('#0b0a09'))
    scare_face(c, 540, 1000, 1.0, t, open_=1.0, tilt=-8)
    darkness(c, 540, 1400, 360, dark=0.97, tint=0.05)
    c.drawRect(FULL, paint('#000000', 0.3))
    vote_card(c, t, lt, "IT'S IN THE ROOM.\nWHAT DO YOU DO?", 'KILL THE LIGHT', 'RUN FOR THE EXIT', 4)
    if lt < 1.6:
        ask_now(c, t, 1.0)
    return 0.12 * math.exp(-lt * 10)


# =============================================================== S11 23.6-25.4 rewatch: rule 5
def s11(c, t, f):
    lt = t - 23.6
    note_close(c, t, lt, (2,), 870)
    return 0.15 * math.exp(-lt * 10)


# =============================================================== S12 25.4-26.0 loop into Room 9's camera
def s12(c, t, f):
    lt = t - 25.4
    img = offscreen(room_feed, t)
    c.save(); zoom(c, 1.6, 540, 830); crt(c, t, img, y0=480, y1=1180); c.restore()
    glitch(c, t, 0.6 * ease_in(seg(lt, 0.1, 0.6)), seed=12)
    return 0.0


SCENES = [(0.0, 1.3, s1), (1.3, 3.4, s2), (3.4, 5.8, s3), (5.8, 7.8, s4), (7.8, 10.0, s5), (10.0, 12.6, s6),
          (12.6, 14.6, s7), (14.6, 16.4, s8), (16.4, 18.6, s9), (18.6, 23.6, s10), (23.6, 25.4, s11),
          (25.4, 26.0, s12)]
