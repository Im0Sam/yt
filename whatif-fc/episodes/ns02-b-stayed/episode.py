"""ns02-b — Night Shift Rules, Episode 2 (branch B: viewers voted DON'T OPEN).
You keep the door shut. On the office monitor it walks away down the hall, into Room 9 (which is empty, rule 2).
3:17: the desk phone rings, LINE: ROOM 9. Hale's voice: "It's Hale. Don't open that door." Room 9's camera shows
nobody holding the phone. Then it says your name (rule 3: don't answer). Jump scare: its face fills Room 9's camera.
Vote: A answer / B hang up. Plant: 1.3-3.4 s, where it went on the monitor (Room 9's door).
Scene functions take GLOBAL time t. Return value = white flash amount (0..1)."""
import math
import skia
from lib import *
from characters import visitor, pov_hand
from horror import (darkness, flicker, corridor, scare_face, glitch, peephole_mask, cctv, crt, offscreen, desk_phone,
                    room9_cam, rules_focus, ask_now, vote_card, zoom, RED, FULL)


def peep_hall(c, t):
    cam = Cam(horizon=960, F=1900, h=1.6)
    lamps = [(2, 0.0), (6, 0.0), (8, flicker(t, 41, rate=0.9, dead=0.3)), (14, 0.0), (18, 0.0), (22, 0.0)]
    c.save(); zoom(c, 1.1, 540, 960)
    corridor(c, t, cam, lamps=lamps, length=26, end_glow=1.0)
    c.restore()


# =============================================================== S1 0-1.3 recap: its face at the peephole, pulling back
def s1(c, t, f):
    lt = t
    c.drawRect(FULL, paint('#000000'))
    peep_hall(c, t)
    pop = ease_out(seg(lt, 0.0, 0.3))
    back = ease_in(seg(lt, 0.75, 1.3))
    scare_face(c, 540, 960 + 10 * math.sin(t * 9), lerp(0.62, 1.0, pop) * (1 - 0.75 * back) + 0.05 * lt, t,
               open_=ease(seg(lt, 0.2, 1.0)))
    peephole_mask(c, cy=960)
    glitch(c, t, 0.9 * math.exp(-(lt - 0.3) * 3) if lt > 0.3 else 0.5, seed=1)
    return 0.55 * math.exp(-(lt - 0.3) * 9) if lt > 0.3 else 0.0


# =============================================================== S2 1.3-3.4 the monitor: it walks away, into Room 9
def hall_feed(cc, t, lt):
    cam = Cam(horizon=640, F=820, h=2.45, xoff=0.45)
    door9 = ease(seg(lt, 1.3, 1.6))
    corridor(cc, t, cam, lamps=[(2.5, 0.8), (7, 0.9 * flicker(t, 3, dead=0.2)), (11.5, 0.6), (16, 0.7), (20, 0.4)],
             length=24, end_glow=0.7, open_door=(15, 1, 0.5 * door9))
    if door9 > 0:
        z = 15.5
        dx, dy = cam.p(1.6, z, 1.05)
        glow(cc, dx, dy, cam.s(z, 2.4), '#ffcf7a', 0.7 * door9)
        fx, fy = cam.p(0.7, z, 0)
        glow(cc, fx, fy, cam.s(z, 1.6), '#ffcf7a', 0.45 * door9)
    if lt < 2.05:
        u = ease_in(seg(lt, 0.0, 1.7)) * 0.85 + 0.15 * seg(lt, 0.0, 1.7)
        Z = lerp(3.5, 15.1, u)
        X = lerp(0.0, 1.35, ease(seg(lt, 1.2, 1.85)))
        x, y = cam.p(X, Z)
        visitor(cc, x, y, cam.s(Z, 2.25), t * 3, view='back', light=0.75, rim_a=0.4,
                alpha=1.0 - ease(seg(lt, 1.75, 2.05)))
    cctv(cc, t, 'CAM 04  HALLWAY', '03:09:%02d' % (40 + int(lt * 3)))


def s2(c, t, f):
    lt = t - 1.3
    img = offscreen(hall_feed, t, lt)
    c.save()
    zoom(c, 1.25 - 0.1 * ease_out(seg(lt, 0, 0.5)) + 0.04 * lt, 540, 830)
    crt(c, t, img, y0=480, y1=1180)
    c.restore()
    darkness(c, 540, 830, 760, dark=0.6, tint=0.0)
    glitch(c, t, 0.3 * math.exp(-lt * 8), seed=2)
    return 0.25 * math.exp(-lt * 10)


# =============================================================== S3 3.4-5.6 3:17, the desk phone rings
def led_clock(c, t, txt):
    c.drawRect(FULL, paint('#050404'))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(120, 520, 960, 1000), 40, 40), paint('#0e0b0a'))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(120, 520, 960, 1000), 40, 40), paint('#2a2220', 1, stroke=6))
    f = skia.Font(FONT, 380)
    w = f.measureText(txt)
    glow(c, 540, 760, 420, RED, 0.35)
    c.drawString(txt, 540 - w / 2, 900, f, paint(RED, 0.25, blur=24))
    c.drawString(txt, 540 - w / 2, 900, f, paint('#ff4a3a'))


def desk(c):
    c.drawRect(FULL, paint('#0d0a08'))
    g = skia.Paint(); g.setShader(lin_shader(0, 500, 0, H, ['#1b130d', '#2a1d13']))
    c.drawRect(skia.Rect(-400, 500, W + 400, H + 400), g)
    r = rng_for(55)
    for k in range(22):
        y = 520 + k * 60 + r.random() * 20
        c.drawLine(-100, y, W + 100, y + r.random() * 20 - 10, paint('#000000', 0.18, stroke=3))


def s3(c, t, f):
    lt = t - 3.4
    if lt < 0.75:
        led_clock(c, t, '3:16' if lt < 0.3 else '3:17')
        glitch(c, t, 0.4 * math.exp(-(lt - 0.3) * 9) if lt > 0.3 else 0, seed=3)
        return 0.15 * math.exp(-(lt - 0.3) * 10) if lt > 0.3 else 0.1 * math.exp(-lt * 12)
    k = lt - 0.75
    ring = 1.0 if (k % 2.0) < 1.4 else 0.0
    sx, sy = shake(t, 5 * ring)
    c.save(); c.translate(sx, sy)
    zoom(c, 1.05 + 0.05 * k, 540, 1000)
    desk(c)
    desk_phone(c, 560, 1050, 1.35, t, ring=ring, lcd='ROOM 9', lcd_on=1.0, light=0.75)
    c.restore()
    darkness(c, 560, 1000, 640, dark=0.85)
    return 0.2 * math.exp(-k * 12)


# =============================================================== S4 5.6-7.6 the screen: ROOM 9
def s4(c, t, f):
    lt = t - 5.6
    ring = 1.0 if ((lt + 0.65) % 2.0) < 1.4 else 0.0
    blink = 1.0 if int(t * 4) % 2 == 0 else 0.55
    c.save()
    c.translate(540, 900); c.scale(3.2 + 0.15 * lt, 3.2 + 0.15 * lt); c.translate(-(560 + 155 * 1.35), -1050)
    desk(c)
    desk_phone(c, 560, 1050, 1.35, t, ring=ring, lcd='ROOM 9', lcd_on=blink, light=0.75)
    c.restore()
    darkness(c, 540, 900, 700, dark=0.7, tint=0.0)
    return 0.2 * math.exp(-lt * 12)


# =============================================================== S5 7.6-9.8 rule 2
def s5(c, t, f):
    lt = t - 7.6
    rules_focus(c, t, lt, rule_rows=(3, 4))
    return 0.2 * math.exp(-lt * 12)


# =============================================================== S6 9.8-12.6 you pick up: Hale's voice
def s6(c, t, f):
    lt = t - 9.8
    lift = ease(seg(lt, 0.0, 0.5))
    c.save()
    zoom(c, 1.25 + 0.04 * lt, 540, 1000)
    desk(c)
    desk_phone(c, 560, 1100, 1.35, t, ring=0.0, lcd='ROOM 9', lcd_on=1.0, lifted=lift, light=0.75)
    c.restore()
    darkness(c, 620, 1050, 620, dark=0.82)
    return 0.15 * math.exp(-lt * 12)


# =============================================================== S7 12.6-15.4 Room 9's camera: nobody on the phone
def room_feed(cc, t, face=0.0, lt=0.0):
    room9_cam(cc, t, swing=1.0)
    if face > 0:
        scare_face(cc, 540, 900, lerp(0.5, 1.25, face) + 0.03 * lt, t, open_=ease(seg(lt, 0.2, 1.1)), tilt=-6)
    cctv(cc, t, 'CAM 07  ROOM 9', '03:17:%02d' % (20 + int(t - 12.6)))


def s7(c, t, f):
    lt = t - 12.6
    img = offscreen(room_feed, t)
    c.save()
    zoom(c, 1.2 + 0.06 * lt, 540, 830)
    crt(c, t, img, y0=480, y1=1180)
    c.restore()
    darkness(c, 540, 830, 780, dark=0.55, tint=0.0)
    glitch(c, t, 0.25 * math.exp(-lt * 8) + 0.1 * (math.sin(lt * 5) > 0.95), seed=7)
    return 0.15 * math.exp(-lt * 12)


# =============================================================== S8 15.4-16.7 fake calm: the line goes quiet
def s8(c, t, f):
    lt = t - 15.4
    c.drawRect(FULL, paint('#000000'))
    img = offscreen(room_feed, t)
    c.save()
    zoom(c, 0.75, 780, 520)
    crt(c, t, img, y0=480, y1=1180, light=0.3)
    c.restore()
    darkness(c, 700, 600, 520, dark=0.9, tint=0.0)
    return 0.0


# =============================================================== S9 16.7-18.9 JUMP SCARE: its face on Room 9's camera
def s9(c, t, f):
    lt = t - 16.7
    k = ease_out(seg(lt, 0.05, 0.18))
    img = offscreen(room_feed, t, face=k if lt > 0.05 else 0.0, lt=lt)
    sx, sy = shake(lt, 18 * math.exp(-lt * 4))
    c.save(); c.translate(sx, sy)
    zoom(c, lerp(1.2, 1.75, k), 540, 830)
    crt(c, t, img, y0=480, y1=1180)
    c.restore()
    if lt > 0.05:
        ask_now(c, t, lt - 0.1)
    glitch(c, t, 1.0 * math.exp(-(lt - 0.05) * 2.2) if lt > 0.05 else 0, seed=9)
    return 0.75 * math.exp(-(lt - 0.05) * 9) if lt > 0.05 else 0.0


# =============================================================== S10 18.9-23.8 the vote
def s10(c, t, f):
    lt = t - 18.9
    desk(c)
    desk_phone(c, 560, 1640, 1.1, t, ring=0.0, lcd='ROOM 9', lcd_on=1.0, lifted=1.0, light=0.45)
    darkness(c, 560, 1640, 420, dark=0.93)
    vote_card(c, t, lt, 'IT SAID YOUR NAME.\nDO YOU ANSWER?', 'ANSWER', 'HANG UP', 3)
    if lt < 1.6:
        ask_now(c, t, 1.0)
    return 0.12 * math.exp(-lt * 10)


# =============================================================== S11 23.8-25.4 rewatch: where it went
def s11(c, t, f):
    lt = t - 23.8
    img = offscreen(hall_feed, t, 1.1 + 0.5 * seg(lt, 0, 1.6))
    c.save(); zoom(c, 1.3, 540, 830); crt(c, t, img, y0=480, y1=1180); c.restore()
    darkness(c, 540, 830, 760, dark=0.6, tint=0.0)
    return 0.15 * math.exp(-lt * 10)


# =============================================================== S12 25.4-26.0 loop into the peephole
def s12(c, t, f):
    lt = t - 25.4
    c.drawRect(FULL, paint('#000000'))
    peep_hall(c, t)
    peephole_mask(c, cy=960)
    glitch(c, t, 0.5 * ease_in(seg(lt, 0.2, 0.6)), seed=12)
    return 0.0


SCENES = [(0.0, 1.3, s1), (1.3, 3.4, s2), (3.4, 5.6, s3), (5.6, 7.6, s4), (7.6, 9.8, s5), (9.8, 12.6, s6),
          (12.6, 15.4, s7), (15.4, 16.7, s8), (16.7, 18.9, s9), (18.9, 23.8, s10), (23.8, 25.4, s11),
          (25.4, 26.0, s12)]
