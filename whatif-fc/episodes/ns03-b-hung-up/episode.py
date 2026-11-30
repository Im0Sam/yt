"""ns03-b — Night Shift Rules, Episode 3 (branch B: viewers voted HANG UP on ns02-b).
You slam the phone down. Room 9's lamp goes out. 3:33: headlights pull into the lot; on CAM 01 it's Mr. Hale, keys on
his belt (P.S. I always have my key). Then a voice at the office door, Hale's voice: "It's me. I've got my key." The
deadbolt turns by itself. But on CAM 01, Hale is still standing by his car. Jump scare: the door bangs open against the
chain, its face in the gap. Vote: A run to Hale / B hold the door.
Plant: CAM 01 (5.4-7.8 s and 14.2-16.4 s): the car throws a long lamp shadow; Hale throws none.
Scene functions take GLOBAL time t. Return value = white flash amount (0..1)."""
import math
import skia
from lib import *
from horror import (darkness, flicker, scare_face, glitch, cctv, crt, offscreen, desk_phone, room9_cam, rules_focus,
                    ask_now, vote_card, zoom, motel_front, car, lot_cam, deadbolt, door_chain_gap, office_door, RED, FULL)


def desk(c):
    c.drawRect(FULL, paint('#0d0a08'))
    g = skia.Paint(); g.setShader(lin_shader(0, 500, 0, H, ['#1b130d', '#2a1d13']))
    c.drawRect(skia.Rect(-400, 500, W + 400, H + 400), g)
    r = rng_for(55)
    for k in range(22):
        y = 520 + k * 60 + r.random() * 20
        c.drawLine(-100, y, W + 100, y + r.random() * 20 - 10, paint('#000000', 0.18, stroke=3))


def room_feed(cc, t, face=0.0, lt=0.0, lamp=1.0, swing=1.0):
    room9_cam(cc, t, swing=swing, lamp=lamp)
    if face > 0:
        scare_face(cc, 540, 900, lerp(0.5, 1.25, face) + 0.03 * lt, t, open_=1.0, tilt=-6)
    cctv(cc, t, 'CAM 07  ROOM 9', '03:%02d:%02d' % (18 + int(t // 60), int(10 + t) % 60))


def lot_feed(cc, t, shadow=0.0):
    lot_cam(cc, t, hale_a=1.0, head=0.7, hale_shadow=shadow)
    cctv(cc, t, 'CAM 01  PARKING', '03:3%d:%02d' % (3 + int(t // 10), int(t * 3) % 60))


# =============================================================== S1 0-1.3 recap: its face on Room 9's camera -> SLAM
def s1(c, t, f):
    lt = t
    if lt < 0.75:
        img = offscreen(room_feed, t, face=1.0, lt=lt)
        sx, sy = shake(lt, 14 * math.exp(-lt * 3))
        c.save(); c.translate(sx, sy)
        zoom(c, 1.75 - 0.1 * lt, 540, 830)
        crt(c, t, img, y0=480, y1=1180)
        c.restore()
        glitch(c, t, 0.9 * math.exp(-(lt - 0.3) * 3) if lt > 0.3 else 0.45, seed=1)
        return 0.6 * math.exp(-(lt - 0.3) * 9) if lt > 0.3 else 0.0
    k = lt - 0.75
    drop = ease_in(seg(k, 0.0, 0.12))
    sx, sy = shake(t, 22 * math.exp(-max(0, k - 0.12) * 9) * (k > 0.12))
    c.save(); c.translate(sx, sy)
    zoom(c, 1.3, 560, 1000)
    desk(c)
    desk_phone(c, 560, 1100, 1.35, t, ring=0.0, lcd='ROOM 9', lcd_on=1.0 - seg(k, 0.12, 0.4), lifted=1.0 - drop, light=0.75)
    c.restore()
    darkness(c, 600, 1000, 640, dark=0.82)
    glitch(c, t, 0.5 * math.exp(-(k - 0.12) * 8) if k > 0.12 else 0, seed=11)
    return 0.3 * math.exp(-(k - 0.12) * 12) if k > 0.12 else 0.0


# =============================================================== S2 1.3-3.2 Room 9's lamp goes out
def s2(c, t, f):
    lt = t - 1.3
    lamp = 1.0 if lt < 0.9 else (0.0 if lt > 1.15 else flicker(t, 21, rate=2, dead=0.6))
    img = offscreen(room_feed, t, lamp=lamp, swing=max(0.0, 1 - lt / 1.9))
    c.save()
    zoom(c, 1.22 + 0.05 * lt, 540, 830)
    crt(c, t, img, y0=480, y1=1180)
    c.restore()
    darkness(c, 540, 830, 780, dark=0.55, tint=0.0)
    glitch(c, t, 0.3 * math.exp(-lt * 8), seed=2)
    return 0.2 * math.exp(-lt * 10)


# =============================================================== S3 3.2-5.4 3:33, headlights pull into the lot
def s3(c, t, f):
    lt = t - 3.2
    c.save()
    zoom(c, 1.08 + 0.03 * lt, 540, 900)
    motel_front(c, t, vacancy=flicker(t, 8, rate=0.6, dead=0.35))
    u = ease_out(seg(lt, 0.0, 1.8))
    car(c, lerp(1500, 600, u), lerp(1640, 1480, u), lerp(1.6, 1.3, u), t, head=1.0, light=0.6)
    c.restore()
    sweep = ease(seg(lt, 0.0, 1.4))
    glow(c, lerp(1300, 300, sweep), 1000, 700, '#fff6d8', 0.35 * (1 - seg(lt, 1.2, 2.0)))
    return 0.2 * math.exp(-lt * 12)


# =============================================================== S4 5.4-7.8 CAM 01: it's Hale (no shadow: the clue)
def s4(c, t, f):
    lt = t - 5.4
    img = offscreen(lot_feed, t)
    c.save()
    zoom(c, 1.25 + 0.12 * ease(seg(lt, 0.4, 2.4)), 600, 900)
    crt(c, t, img, y0=480, y1=1180)
    c.restore()
    darkness(c, 560, 840, 800, dark=0.5, tint=0.0)
    glitch(c, t, 0.3 * math.exp(-lt * 8), seed=4)
    return 0.15 * math.exp(-lt * 12)


# =============================================================== S5 7.8-9.6 the P.S.
def s5(c, t, f):
    lt = t - 7.8
    rules_focus(c, t, lt, rule_rows=(10,))
    return 0.2 * math.exp(-lt * 12)


# =============================================================== S6 9.6-12.0 Hale's voice at the office door, keys
def s6(c, t, f):
    lt = t - 9.6
    c.save()
    zoom(c, 1.05 + 0.04 * lt, 540, 1000)
    office_door(c, t, shake_amt=0.15 * (lt < 0.4), gap_light=0.6, feet=ease(seg(lt, 0.0, 0.4)), light=0.4)
    c.restore()
    darkness(c, 560, 1250, 760, dark=0.7)
    return 0.15 * math.exp(-lt * 12)


# =============================================================== S7 12.0-14.2 the deadbolt turns by itself
def s7(c, t, f):
    lt = t - 12.0
    turn = ease(seg(lt, 0.5, 1.6)) * (1 - 0.1 * (lt < 1.6) * math.sin(lt * 40) ** 2)
    c.save()
    zoom(c, 1.0 + 0.05 * lt, 540, 900)
    deadbolt(c, t, turn=turn, light=0.6, keys=1.0 if 0.2 < lt < 1.7 else 0.0)
    c.restore()
    darkness(c, 540, 900, 560, dark=0.8)
    return 0.15 * math.exp(-lt * 12)


# =============================================================== S8 14.2-16.4 ...but Hale is still by his car (fake calm)
def s8(c, t, f):
    lt = t - 14.2
    img = offscreen(lot_feed, t)
    c.save()
    zoom(c, 1.45 + 0.1 * lt, 700, 960)
    crt(c, t, img, y0=480, y1=1180, light=0.35)
    c.restore()
    darkness(c, 620, 900, 640, dark=0.75, tint=0.0)
    return 0.12 * math.exp(-lt * 12)


# =============================================================== S9 16.4-18.6 JUMP SCARE: door bangs open on the chain
def s9(c, t, f):
    lt = t - 16.4
    k = ease_out(seg(lt, 0.1, 0.22))
    c.save()
    zoom(c, lerp(1.0, 1.25, k), 760, 820)
    door_chain_gap(c, t, ajar=k, face=k, lt=max(0.0, lt - 0.1), light=0.45, hall=0.8)
    c.restore()
    if lt > 0.1:
        ask_now(c, t, lt - 0.15)
    glitch(c, t, 1.0 * math.exp(-(lt - 0.1) * 2.2) if lt > 0.1 else 0, seed=9)
    return 0.75 * math.exp(-(lt - 0.1) * 9) if lt > 0.1 else 0.0


# =============================================================== S10 18.6-23.6 the vote
def s10(c, t, f):
    lt = t - 18.6
    c.save(); zoom(c, 1.25, 760, 820)
    door_chain_gap(c, t, ajar=1.0, face=0.0, lt=3.0, light=0.3, hall=0.5)
    c.restore()
    darkness(c, 760, 900, 500, dark=0.75, tint=0.0)
    c.drawRect(FULL, paint('#000000', 0.35))
    vote_card(c, t, lt, 'THE CHAIN WON\'T HOLD.\nWHAT DO YOU DO?', 'RUN TO HALE', 'HOLD THE DOOR', 4)
    if lt < 1.6:
        ask_now(c, t, 1.0)
    return 0.12 * math.exp(-lt * 10)


# =============================================================== S11 23.6-25.4 rewatch: look under Hale
def s11(c, t, f):
    lt = t - 23.6
    img = offscreen(lot_feed, t)
    c.save()
    zoom(c, 1.4 + 0.5 * ease(seg(lt, 0.0, 1.4)), 800, 1060)
    crt(c, t, img, y0=480, y1=1180)
    c.restore()
    darkness(c, 760, 1000, 600, dark=0.55, tint=0.0)
    return 0.15 * math.exp(-lt * 10)


# =============================================================== S12 25.4-26.0 loop into Room 9's camera
def s12(c, t, f):
    lt = t - 25.4
    img = offscreen(room_feed, t, lamp=0.0, swing=0.0)
    c.save(); zoom(c, 1.6, 540, 830); crt(c, t, img, y0=480, y1=1180); c.restore()
    glitch(c, t, 0.6 * ease_in(seg(lt, 0.1, 0.6)), seed=12)
    return 0.0


SCENES = [(0.0, 1.3, s1), (1.3, 3.2, s2), (3.2, 5.4, s3), (5.4, 7.8, s4), (7.8, 9.6, s5), (9.6, 12.0, s6),
          (12.0, 14.2, s7), (14.2, 16.4, s8), (16.4, 18.6, s9), (18.6, 23.6, s10), (23.6, 25.4, s11),
          (25.4, 26.0, s12)]
