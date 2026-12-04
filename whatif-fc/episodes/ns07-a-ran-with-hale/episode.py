"""ns07-a — Night Shift Rules, Episode 7: THE ENDING (viewers' choice on ns06-a: A, RUN WITH HALE). No vote.
Frame 1: running down the red-carpet hallway behind Mr. Hale toward the EXIT sign; a ceiling panel bursts overhead.
Look back: the tall thing in Hale's cardigan walks after you as the lights die behind it ("Stay with us."). The hall clock:
5:59. You hit the fire exit's push bar; the door swings out onto the lot at sunrise. Six a.m. Hale, breathless, throws
a long morning shadow (the real one): "It can't follow us out here." Jump scare: its face lunges out of the dark doorway
and stops dead at the line of daylight: "See you tonight." Hale: "Same time tonight?" THE END card, then the arc03
tease: FERNHILL GAS, a car rolling in with its headlights off. "New shift. New rules." Follow card.
Scene functions take GLOBAL time t; return = flash."""
import math
import skia
from lib import *
import horror
from characters import visitor, hale
from horror import (darkness, flicker, corridor, scare_face, glitch, zoom, wall_clock, exit_door, dawn_lot,
                    end_card, gas_station, FULL, WALL, RED)

horror.CRT_FULL = True
horror.DARK_SCALE = 0.8
horror.HALE_KEYS = False

LAMPS = (2.0, 6.0, 10.0, 14.0, 18.0, 22.0)


# =============================================================== S1 0-1.4 running behind Hale; a light bursts overhead
def s1(c, t, f):
    lt = t
    d = 2.4 * lt
    bob = 14 * math.sin(lt * 15)
    cam = Cam(horizon=700 + bob, F=820, h=1.65, xoff=0.06 * math.sin(lt * 7.5))
    burst = lt > 0.3
    lamps = [(z, (0.0 if (burst and abs(z - 6.0) < 0.1) else 1.0 * (0.85 + 0.15 * flicker(t, i)))) for i, z in enumerate(LAMPS)]
    sx, sy = shake(lt, 14 * math.exp(-max(0, lt - 0.3) * 5) * burst)
    c.save(); c.translate(sx, sy)
    corridor(c, t, cam, dolly=d, lamps=lamps, length=26, end_glow=1.0)
    Z = 2.6
    x, y = cam.p(-0.25, Z)
    hale(c, x, y + 10 * math.sin(lt * 15 + 1), cam.s(Z, 1.7), t * 3, view='back', light=0.8, rim='#e8f5d0', rim_a=0.5, key=False)
    if burst:   # the panel above pops: sparks + white bloom
        px, py = cam.p(0, 6.0 - d, 2.6)
        k = math.exp(-(lt - 0.3) * 6)
        glow(c, px, py, 380 * k + 60, '#ffffff', 0.9 * k)
    c.restore()
    darkness(c, 540, 700, 1100, dark=0.25, tint=0.0)
    glitch(c, t, 0.7 * math.exp(-(lt - 0.3) * 4) if burst else 0.1, seed=1)
    return 0.55 * math.exp(-(lt - 0.3) * 9) if burst else 0.0


def hall_back(c, t, lt, Z, dead_from):
    """Looking back down the hall while running: it walks after you; lamps beyond dead_from (m) are out."""
    bob = 12 * math.sin(lt * 14)
    cam = Cam(horizon=700 + bob, F=820, h=1.65, xoff=0.05 * math.sin(lt * 7))
    lamps = [(z, 0.0 if z > dead_from else 0.9 * (0.6 + 0.4 * flicker(t, 7 + i, dead=0.2))) for i, z in enumerate(LAMPS)]
    corridor(c, t, cam, lamps=lamps, length=26, end_glow=0.0)
    x, y = cam.p(0.1, Z)
    visitor(c, x, y, cam.s(Z, 2.25), t * 1.7, view='front', light=0.75, rim='#e8f5d0', rim_a=0.6)


# =============================================================== S2 1.4-3.2 look back: it's coming, lights dying behind it
def s2(c, t, f):
    lt = t - 1.4
    hall_back(c, t, lt, Z=lerp(13.0, 10.0, lt / 1.8), dead_from=lerp(24, 15, ease(seg(lt, 0.2, 1.6))))
    darkness(c, 540, 760, 950, dark=0.35, tint=0.0)
    glitch(c, t, 0.35 * math.exp(-lt * 8), seed=2)
    return 0.15 * math.exp(-lt * 12)


# =============================================================== S3 3.2-5.0 closer: "Stay with us."
def s3(c, t, f):
    lt = t - 3.2
    Z = lerp(7.0, 4.2, ease_in(seg(lt, 0.0, 1.8)))
    c.save(); zoom(c, 1.0 + 0.05 * lt, 540, 760)
    hall_back(c, t, lt + 2, Z=Z, dead_from=lerp(11, 6.5, ease(seg(lt, 0.0, 1.6))))
    c.restore()
    darkness(c, 540, 700, 900, dark=0.4, tint=0.0)
    glitch(c, t, 0.25 * flicker(t, 19, dead=0.3), seed=3)
    return 0.12 * math.exp(-lt * 12)


# =============================================================== S4 5.0-6.8 the hall clock: 5:59
def s4(c, t, f):
    lt = t - 5.0
    c.save(); zoom(c, 1.0 + 0.07 * lt, 540, 860)
    wall_clock(c, t, h=5, m=59 + 0.9 * seg(lt, 0, 1.8), light=0.6)
    c.restore()
    darkness(c, 540, 860, 820, dark=0.4, tint=0.0)
    return 0.12 * math.exp(-lt * 12)


# =============================================================== S5 6.8-8.8 the push bar; the fire exit swings open on dawn
def s5(c, t, f):
    lt = t - 6.8
    bar = ease(seg(lt, 0.35, 0.55))
    op = ease_out(seg(lt, 0.55, 1.3))
    sx, sy = shake(lt, 22 * math.exp(-max(0, lt - 0.55) * 5) * (lt > 0.55))
    c.save(); c.translate(sx, sy); zoom(c, 1.12 - 0.1 * ease(seg(lt, 0.0, 2.0)), 540, 1000)
    exit_door(c, t, open_=op, light=0.5, dawn=1.0, bar=bar)
    c.restore()
    darkness(c, 540, 1000, 1000, dark=0.35 * (1 - op), tint=0.0)
    return 0.12 * math.exp(-lt * 12) + 0.55 * math.exp(-max(0, lt - 0.55) * 6) * (lt > 0.55)


# =============================================================== S6 6:00 a.m. outside; Hale, and his long shadow (calm)
def s6(c, t, f):
    lt = t - 8.8
    c.save(); zoom(c, 1.06 - 0.04 * lt / 2.6, 540, 1000)
    dawn_lot(c, t, dawn=0.85 + 0.15 * seg(lt, 0, 2.6), vacancy=0.9 * (1 - seg(lt, 0.6, 0.9)) * flicker(t, 4, dead=0.3),
             hale_x=360, hale_h=820)
    c.restore()
    return 0.08 * math.exp(-lt * 12)


def dark_doorway(c, t):
    """Looking back at the fire exit from the lot: the open doorway is pitch black; daylight stops at the threshold."""
    c.drawRect(FULL, paint('#7a6e66'))
    for k in range(14):
        c.drawLine(k * 90 + 20, -400, k * 90 + 20, 1560, paint('#000000', 0.08, stroke=12))
    c.drawRect(skia.Rect(-400, 1560, W + 400, H + 400), paint('#55565e'))
    c.drawRect(skia.Rect(190, 340, 890, 1560), paint('#2a2a28'))
    c.drawRect(skia.Rect(230, 380, 850, 1560), paint('#010101'))
    glow(c, 540, 1700, 700, '#ffd8a8', 0.35)


# =============================================================== S7 11.4-13.6 JUMP SCARE: its face, stopped at the daylight
def s7(c, t, f):
    lt = t - 11.4
    if lt < 0.1:
        dark_doorway(c, t)
        return 0.0
    k = seg(lt, 0.1, 0.22)
    c.save(); zoom(c, lerp(1.0, 1.25, ease_out(k)), 540, 900)
    dark_doorway(c, t)
    c.save(); c.clipRect(skia.Rect(230, 380, 850, 1560))
    glow(c, 540, 860, 600, '#fff4d8', 0.12)
    scare_face(c, 540, 900, lerp(0.55, 0.9, ease_out(k)) + 0.015 * lt, t, open_=ease(seg(lt, 0.2, 0.9)), tilt=-6)
    c.restore(); c.restore()
    glitch(c, t, 1.0 * math.exp(-(lt - 0.1) * 2.2), seed=9)
    return 0.75 * math.exp(-(lt - 0.1) * 9)


# =============================================================== S8 13.6-16.4 Hale: "Same time tonight?" THE END
def s8(c, t, f):
    lt = t - 13.6
    c.save(); zoom(c, 1.15 + 0.2 * ease(seg(lt, 0.0, 1.4)), 380, 1150)
    dawn_lot(c, t, dawn=1.0, vacancy=0.0, hale_x=380, hale_h=880)
    c.restore()
    if lt > 1.4:
        c.drawRect(FULL, paint('#000000', 0.3 * ease(seg(lt, 1.4, 1.7))))
        end_card(c, t, lt - 1.4, 'THE END', 'YOU SURVIVED THE NIGHT.', follow=None)
    return 0.1 * math.exp(-lt * 10)


def next_label(c, lt):
    a = ease(seg(lt, 0.0, 0.25))
    f = skia.Font(FONT, 96)
    s_ = 'NEXT STORY'
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(540 - f.measureText(s_) / 2 - 30, 150, 540 + f.measureText(s_) / 2 + 30, 270), 16, 16),
                paint('#c41212', 0.95 * a))
    c.drawString(s_, 540 - f.measureText(s_) / 2, 245, f, paint('#ffffff', a))


# =============================================================== S9 16.4-18.2 tease: FERNHILL GAS, a car with its lights off
def s9(c, t, f):
    lt = t - 16.4
    c.save(); zoom(c, 1.0 + 0.04 * lt, 540, 1000)
    gas_station(c, t, car=seg(lt, 0.3, 1.8), flick=0.75 + 0.25 * flicker(t, 21, dead=0.15))
    c.restore()
    darkness(c, 540, 1000, 1100, dark=0.3, tint=0.0)
    next_label(c, lt)
    glitch(c, t, 0.5 * math.exp(-lt * 6), seed=13)
    return 0.3 * math.exp(-lt * 10)


# =============================================================== S10 18.2-20.0 follow card
def s10(c, t, f):
    lt = t - 18.2
    gas_station(c, t, car=1.0, flick=0.7 + 0.3 * flicker(t, 21, dead=0.25))
    end_card(c, t, lt + 0.6, 'NEW RULES', 'A NEW NIGHT SHIFT.', follow='FOLLOW FOR THE NEXT STORY')
    return 0.0


SCENES = [(0.0, 1.4, s1), (1.4, 3.2, s2), (3.2, 5.0, s3), (5.0, 6.8, s4), (6.8, 8.8, s5), (8.8, 11.4, s6),
          (11.4, 13.6, s7), (13.6, 16.4, s8), (16.4, 18.2, s9), (18.2, 20.0, s10)]
