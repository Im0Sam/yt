"""ns04-a — Night Shift Rules, Episode 4 (branch A: viewers voted RUN TO HALE on ns03-b).
You run out into the rain toward Mr. Hale, who waves you over from his car: "Over here. Get in the car."
Halfway across the lot you see his feet: the car throws a long lamp shadow, he throws none. His keys are hanging in the
car's ignition. He doesn't turn around. Jump scare: he turns, and it's the Visitor's face behind Hale's round glasses
("You noticed."). Vote: A take his car / B run back inside. Plant: the keys in the ignition (6.8-8.6 s, 18.4-19.5 s).
Growth format v2: 20 s, standalone hook (the rule), frame 1 = the face. Scene functions take GLOBAL time t.
Return value = white flash amount (0..1)."""
import math
import skia
from lib import *
import horror
from characters import pov_hand
from horror import (darkness, flicker, scare_face, glitch, ask_now, vote_card, zoom, door_chain_gap, lot_pov,
                    shadow_check, ignition, RED, FULL)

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


# =============================================================== S1 0-1.4 its face in the door gap (frame 1)
def s1(c, t, f):
    lt = t
    sx, sy = shake(lt, 16 * math.exp(-max(0, lt - 0.3) * 4) * (lt > 0.3))
    c.save(); c.translate(sx, sy)
    face_gap(c, t, 0.6 + lt)
    c.restore()
    glitch(c, t, 0.9 * math.exp(-(lt - 0.3) * 3) if lt > 0.3 else 0.4, seed=1)
    return 0.6 * math.exp(-(lt - 0.3) * 9) if lt > 0.3 else 0.0


# =============================================================== S2 1.4-3.2 you run out across the lot in the rain
def s2(c, t, f):
    lt = t - 1.4
    bob = 34 * math.sin(lt * 13)
    c.save()
    c.translate(10 * math.sin(lt * 6.5), 0)
    lot_pov(c, t, near=0.05 + 0.25 * ease(seg(lt, 0, 1.8)), bob=bob, light=0.7, rain_a=0.4)
    c.restore()
    pov_hand(c, 860, 1480 + bob * 0.6, 1.0, t, ang=-14 + 8 * math.sin(lt * 13), on=1.0)
    darkness(c, 620, 1000, 900, dark=0.45, tint=0.0)
    glitch(c, t, 0.35 * math.exp(-lt * 8), seed=2)
    return 0.2 * math.exp(-lt * 12)


# =============================================================== S3 3.2-5.0 Hale waves you over from his car
def s3(c, t, f):
    lt = t - 3.2
    c.save()
    zoom(c, 1.0 + 0.05 * lt, 640, 1000)
    lot_pov(c, t, near=0.45 + 0.05 * lt, light=0.8, rain_a=0.3)
    c.restore()
    darkness(c, 640, 1000, 900, dark=0.35, tint=0.0)
    return 0.15 * math.exp(-lt * 12)


# =============================================================== S4 5.0-6.8 his feet: no shadow (the rule)
def s4(c, t, f):
    lt = t - 5.0
    c.save()
    zoom(c, 1.0 + 0.06 * lt, 600, 800)
    shadow_check(c, t, beam=1.0)
    c.restore()
    darkness(c, 600, 800, 900, dark=0.35, tint=0.0)
    glitch(c, t, 0.25 * math.exp(-lt * 8), seed=4)
    return 0.15 * math.exp(-lt * 12)


# =============================================================== S5 6.8-8.6 the keys are in the car's ignition (clue)
def s5(c, t, f):
    lt = t - 6.8
    c.save()
    zoom(c, 1.05 + 0.12 * ease(seg(lt, 0, 1.8)), 780, 980)
    ignition(c, t, swing=1.0, light=0.7)
    c.restore()
    darkness(c, 760, 960, 760, dark=0.45, tint=0.0)
    return 0.15 * math.exp(-lt * 12)


# =============================================================== S6 8.6-11.4 he doesn't turn around (fake calm)
def s6(c, t, f):
    lt = t - 8.6
    c.save()
    zoom(c, 1.0 + 0.08 * lt, 600, 900)
    lot_pov(c, t, near=0.8 + 0.04 * lt, hale_back=True, light=0.65, rain_a=0.25)
    c.restore()
    darkness(c, 640, 900, 760, dark=0.6, tint=0.0)
    return 0.1 * math.exp(-lt * 12)


# =============================================================== S7 11.4-13.6 JUMP SCARE: he turns. Hale's glasses, its face
def s7(c, t, f):
    lt = t - 11.4
    k = ease_out(seg(lt, 0.1, 0.25))
    c.drawRect(FULL, paint('#06070a'))
    p = skia.Paint(AntiAlias=True)
    p.setShader(rad_shader(200, 300, 1300, [('#ffb35a', 0.25), ('#ffb35a', 0.0)]))
    c.drawRect(FULL, p)
    if lt > 0.1:
        sx, sy = shake(lt, 14 * math.exp(-(lt - 0.1) * 3))
        scare_face(c, 540 + sx, 840 + sy, lerp(0.7, 1.08, k) + 0.025 * lt, t, open_=ease(seg(lt, 0.2, 1.0)), tilt=-5,
                   glasses=1.0)
        ask_now(c, t, lt - 0.15)
    rain(c, t, n=200, a=0.3, seed=13)
    glitch(c, t, 1.0 * math.exp(-(lt - 0.1) * 2.2) if lt > 0.1 else 0, seed=7)
    return 0.75 * math.exp(-(lt - 0.1) * 9) if lt > 0.1 else 0.0


# =============================================================== S8 13.6-18.4 the vote
def s8(c, t, f):
    lt = t - 13.6
    lot_pov(c, t, near=0.5, hale_a=0.0, light=0.5, rain_a=0.25)
    darkness(c, 540, 1000, 600, dark=0.7, tint=0.0)
    c.drawRect(FULL, paint('#000000', 0.35))
    vote_card(c, t, lt, "IT'S RIGHT BEHIND YOU.\nWHAT DO YOU DO?", 'TAKE HIS CAR', 'RUN BACK INSIDE', 5)
    if lt < 1.6:
        ask_now(c, t, 1.0)
    return 0.12 * math.exp(-lt * 10)


# =============================================================== S9 18.4-19.5 rewatch: the keys
def s9(c, t, f):
    lt = t - 18.4
    c.save()
    zoom(c, 1.2 + 0.4 * ease(seg(lt, 0.0, 1.0)), 800, 1060)
    ignition(c, t, swing=1.0, light=0.7)
    c.restore()
    darkness(c, 800, 1060, 600, dark=0.5, tint=0.0)
    return 0.15 * math.exp(-lt * 10)


# =============================================================== S10 19.5-20.0 loop into the face in the gap
def s10(c, t, f):
    lt = t - 19.5
    face_gap(c, t, 0.3, a=ease_in(seg(lt, 0.1, 0.45)))
    glitch(c, t, 0.6 * ease_in(seg(lt, 0.1, 0.5)), seed=12)
    return 0.0


SCENES = [(0.0, 1.4, s1), (1.4, 3.2, s2), (3.2, 5.0, s3), (5.0, 6.8, s4), (6.8, 8.6, s5), (8.6, 11.4, s6),
          (11.4, 13.6, s7), (13.6, 18.4, s8), (18.4, 19.5, s9), (19.5, 20.0, s10)]
