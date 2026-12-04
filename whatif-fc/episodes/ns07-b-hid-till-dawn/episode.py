"""ns07-b — Night Shift Rules, Episode 7: THE ENDING (viewers' choice on ns06-a: B, HIDE TILL DAWN). No vote.
Frame 1: Room 9's bathroom door bangs open on black. You and Mr. Hale hide under the bed. Its long legs walk out of the
bathroom and stop at the bedside ("Stay with us."). The clock radio: 5:59. Hale: "Don't breathe." Silence; the legs
are gone. Jump scare: its face slides in sideways at floor level under the bed, "Found you." Then 6:00: a bar of sunrise
slides under the curtain and across the carpet, and it's gone. Twist: the clock radio flicks back to 3:00, and three
knocks (the very first night). THE END? card, then the arc03 tease: FERNHILL GAS, a car rolling in with its headlights
off. "New shift. New rules." Follow card.
Scene functions take GLOBAL time t; return = flash."""
import math
import skia
from lib import *
import horror
from horror import (darkness, flicker, scare_face, glitch, zoom, bath_door, under_bed, clock_radio, end_card,
                    gas_station, FULL, WALL, RED)

horror.CRT_FULL = True
horror.DARK_SCALE = 0.8
horror.HALE_KEYS = False


# =============================================================== S1 0-1.4 the bathroom door bangs open on black
def s1(c, t, f):
    lt = t
    op = ease_out(seg(lt, 0.2, 0.4))
    sx, sy = shake(lt, 20 * math.exp(-max(0, lt - 0.3) * 5) * (lt > 0.3))
    c.save(); c.translate(sx, sy); zoom(c, 1.08 - 0.05 * lt, 540, 900)
    aj = lerp(0.2, 1.6, op)
    bath_door(c, t, ajar=aj, light=0.75, beam=(540, 880, 520))
    if op > 0:   # it is standing in the black
        from characters import visitor
        c.save(); c.clipRect(skia.Rect(230, 140, 230 + 320 * aj, 1680))
        visitor(c, 470, 1720, 1200, t, view='front', light=0.32, rim='#fff4d8', rim_a=0.35 * op)
        c.restore()
    c.restore()
    glitch(c, t, 0.8 * math.exp(-(lt - 0.3) * 4) if lt > 0.3 else 0.15, seed=1)
    return 0.55 * math.exp(-(lt - 0.3) * 9) if lt > 0.3 else 0.0


# =============================================================== S2 1.4-3.2 under the bed with Hale
def s2(c, t, f):
    lt = t - 1.4
    c.save(); zoom(c, 1.0 + 0.04 * lt, 600, 900)
    under_bed(c, t, light=0.55, bath=1.0)
    c.restore()
    return 0.15 * math.exp(-lt * 12)


# =============================================================== S3 3.2-5.0 its legs walk out of the bathroom, to the bed
def s3(c, t, f):
    lt = t - 3.2
    w = ease(seg(lt, 0.0, 1.5))
    c.save(); zoom(c, 1.0 + 0.04 * lt, 600, 900)
    under_bed(c, t, legs_x=lerp(260, 640, w), step=lt * 1.1 * (w < 1), light=0.55, bath=1.0)
    c.restore()
    return 0.1 * math.exp(-lt * 12)


# =============================================================== S4 5.0-6.8 clock radio: 5:59
def s4(c, t, f):
    lt = t - 5.0
    c.save(); zoom(c, 1.0 + 0.06 * lt, 440, 800)
    clock_radio(c, t, '5:59', light=0.5, blink=False)
    c.restore()
    darkness(c, 440, 820, 820, dark=0.4, tint=0.0)
    return 0.12 * math.exp(-lt * 12)


# =============================================================== S5 6.8-8.8 the legs right at the bed; "Don't breathe."
def s5(c, t, f):
    lt = t - 6.8
    c.save(); zoom(c, 1.12 + 0.05 * lt, 640, 900)
    under_bed(c, t, legs_x=640, step=0.0, light=0.6, bath=1.0, legs_light=0.6)
    c.restore()
    return 0.12 * math.exp(-lt * 12)


# =============================================================== S6 8.8-11.4 silence; the legs are gone (fake-out calm)
def s6(c, t, f):
    lt = t - 8.8
    c.save(); zoom(c, 1.0 + 0.03 * lt, 600, 900)
    under_bed(c, t, light=0.5, bath=1.0)
    c.restore()
    darkness(c, 600, 900, 900, dark=0.25 * seg(lt, 0.0, 2.6), tint=0.0)
    return 0.08 * math.exp(-lt * 12)


def side_face(t, lt, k):
    def inner(cc):
        scare_face(cc, lerp(1500, 600, ease_out(k)), 900, 0.95 + 0.02 * lt, t, open_=ease(seg(lt, 0.2, 0.9)), tilt=-84)
    return inner


# =============================================================== S7 11.4-13.6 JUMP SCARE: its face, sideways, under the bed
def s7(c, t, f):
    lt = t - 11.4
    if lt < 0.1:
        under_bed(c, t, light=0.5, bath=1.0)
        return 0.0
    k = seg(lt, 0.1, 0.24)
    under_bed(c, t, light=0.55, bath=1.0, inner=side_face(t, lt, k))
    glitch(c, t, 1.0 * math.exp(-(lt - 0.1) * 2.2), seed=9)
    return 0.75 * math.exp(-(lt - 0.1) * 9)


# =============================================================== S8 13.6-15.2 6:00: sunrise slides under the bed; it's gone
def s8(c, t, f):
    lt = t - 13.6
    c.save(); zoom(c, 1.05 - 0.03 * lt, 600, 900)
    under_bed(c, t, light=0.6 + 0.2 * seg(lt, 0, 1.6), bath=1.0, dawn=ease(seg(lt, 0.0, 1.4)))
    c.restore()
    return 0.3 * math.exp(-lt * 8)


# =============================================================== S9 15.2-17.0 twist: the clock flicks back to 3:00; knocks
def s9(c, t, f):
    lt = t - 15.2
    txt = '6:00' if lt < 0.55 else '3:00'
    c.save(); zoom(c, 1.0 + 0.08 * lt, 440, 800)
    clock_radio(c, t, txt, light=0.5, blink=False)
    c.restore()
    darkness(c, 440, 820, 820, dark=0.35, tint=0.0)
    gl = 0.8 * math.exp(-max(0, lt - 0.55) * 5) * (lt > 0.55)
    for kt in (1.05, 1.43, 1.81):   # three knocks: the frame jolts
        if lt > kt:
            gl += 0.3 * math.exp(-(lt - kt) * 14)
    glitch(c, t, gl, seed=15)
    return 0.4 * math.exp(-max(0, lt - 0.55) * 10) * (lt > 0.55)


def next_label(c, lt):
    a = ease(seg(lt, 0.0, 0.25))
    f = skia.Font(FONT, 96)
    s_ = 'NEXT STORY'
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(540 - f.measureText(s_) / 2 - 30, 150, 540 + f.measureText(s_) / 2 + 30, 270), 16, 16),
                paint('#c41212', 0.95 * a))
    c.drawString(s_, 540 - f.measureText(s_) / 2, 245, f, paint('#ffffff', a))


# =============================================================== S10 17.0-18.4 tease: FERNHILL GAS, a car with its lights off
def s10(c, t, f):
    lt = t - 17.0
    c.save(); zoom(c, 1.0 + 0.04 * lt, 540, 1000)
    gas_station(c, t, car=seg(lt, 0.2, 1.4), flick=0.75 + 0.25 * flicker(t, 21, dead=0.15))
    c.restore()
    darkness(c, 540, 1000, 1100, dark=0.3, tint=0.0)
    next_label(c, lt)
    glitch(c, t, 0.5 * math.exp(-lt * 6), seed=13)
    return 0.3 * math.exp(-lt * 10)


# =============================================================== S11 18.4-20.0 THE END? + follow card
def s11(c, t, f):
    lt = t - 18.4
    gas_station(c, t, car=1.0, flick=0.7 + 0.3 * flicker(t, 21, dead=0.25))
    end_card(c, t, lt + 0.5, 'THE END?', 'NEW SHIFT. NEW RULES.', follow='FOLLOW FOR THE NEXT STORY')
    return 0.0


SCENES = [(0.0, 1.4, s1), (1.4, 3.2, s2), (3.2, 5.0, s3), (5.0, 6.8, s4), (6.8, 8.8, s5), (8.8, 11.4, s6),
          (11.4, 13.6, s7), (13.6, 15.2, s8), (15.2, 17.0, s9), (17.0, 18.4, s10), (18.4, 20.0, s11)]
