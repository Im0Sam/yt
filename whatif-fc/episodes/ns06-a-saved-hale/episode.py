"""ns06-a — Night Shift Rules, Episode 6, the finale (branch A: viewers voted SAVE HALE on ns05-b).
Frame 1: Room 9's door swings open onto the dark room; your flashlight finds Mr. Hale standing inside.
You picked his key ring up off the carpet, his key 9 opened Room 9 (its light is off, so rule 2 lets you look).
Inside by flashlight: Hale, frightened, throws a hard shadow on the wall (the real one): "It wanted you to come."
The door swings shut behind you. Clock radio: 5:58, two minutes to dawn. The bathroom door stands ajar on black.
Jump scare: its face out of the bathroom dark, "Stay with us." Vote (decides the ending): A run with Hale / B hide till dawn.
Clue: Hale's shadow on the wall (5.0-6.8 s and 18.4-19.5 s): "He has a shadow. Right?"
Scene functions take GLOBAL time t; return = flash."""
import math
import skia
from lib import *
import horror
from horror import (darkness, scare_face, glitch, ask_now, vote_card, zoom, doorway, keys_on_carpet, key_ring,
                    reach_hand, key_in_lock, room9_dark, clock_radio, bath_door, FULL, WALL)

horror.CRT_FULL = True
horror.DARK_SCALE = 0.8
horror.HALE_KEYS = False   # you're holding his key ring


def room9_open(c, t, op, lt):
    sx, sy = shake(lt, 16 * math.exp(-max(0, lt - 0.3) * 5) * (lt > 0.3))
    c.save(); c.translate(sx, sy); zoom(c, 1.05 + 0.04 * lt, 540, 1000)
    doorway(c, t, open_=op, who='hale', near=0.15, shadow=1.0, light=0.55, inside='room9dark', plate='9', room='hall')
    c.restore()
    darkness(c, 540, 900, 900, dark=0.3, tint=0.04)


# =============================================================== S1 0-1.4 Room 9 swings open: Hale is in there
def s1(c, t, f):
    lt = t
    room9_open(c, t, ease_out(seg(lt, 0.15, 0.45)), lt)
    glitch(c, t, 0.7 * math.exp(-(lt - 0.3) * 4) if lt > 0.3 else 0.15, seed=1)
    return 0.5 * math.exp(-(lt - 0.3) * 9) if lt > 0.3 else 0.0


# =============================================================== S2 1.4-3.0 your hand takes his keys off the carpet
def s2(c, t, f):
    lt = t - 1.4
    lift = ease(seg(lt, 0.7, 1.4))
    c.save(); zoom(c, 1.0 + 0.04 * lt, 540, 1000)
    keys_on_carpet(c, t, room_light=0.0, light=0.75, ring=False)
    ky = lerp(1000, 640, lift)
    key_ring(c, 560, ky, 0.9, t, light=0.9, missing=0)
    hy = lerp(-200, 940, ease_out(seg(lt, 0.0, 0.6))) - 360 * lift
    reach_hand(c, 575, hy, 1.0, ang=-6, kind='you', light=0.85, curl=0.6 * seg(lt, 0.5, 0.7))
    c.restore()
    darkness(c, 560, 950, 820, dark=0.45)
    return 0.15 * math.exp(-lt * 12)


# =============================================================== S3 3.0-5.0 key 9 into Room 9's lock, turning
def s3(c, t, f):
    lt = t - 3.0
    c.save(); zoom(c, 1.0 + 0.05 * lt, 520, 980)
    key_in_lock(c, t, insert=seg(lt, 0.0, 0.7), turn=ease(seg(lt, 1.0, 1.4)), light=0.6, tag='9')
    c.restore()
    darkness(c, 560, 980, 760, dark=0.5, tint=0.05)
    return 0.12 * math.exp(-lt * 12) + 0.2 * math.exp(-max(0, lt - 1.4) * 14) * (lt > 1.4)


# =============================================================== S4 5.0-6.8 inside: Hale, and his shadow on the wall
def s4(c, t, f):
    lt = t - 5.0
    bx = lerp(380, 560, ease(seg(lt, 0.0, 0.8)))
    c.save(); zoom(c, 1.0 + 0.05 * lt, 540, 900)
    room9_dark(c, t, beam=(bx, 860, 520), hale_x=500, hale_h=1250, shadow=1.0, light=0.8)
    c.restore()
    return 0.12 * math.exp(-lt * 12)


# =============================================================== S5 6.8-8.8 the door swings shut behind you
def s5(c, t, f):
    lt = t - 6.8
    shut = ease_in(seg(lt, 0.3, 1.0))
    sx, sy = shake(lt, 18 * math.exp(-max(0, lt - 1.0) * 6) * (lt > 1.0))
    c.save(); c.translate(sx, sy); zoom(c, 1.05, 540, 900)
    doorway(c, t, open_=1.0 - shut, who=None, shadow=0.0, light=0.4, inside='hall', room='hall')
    c.restore()
    darkness(c, 540, 900, 820, dark=0.4 + 0.4 * shut, tint=0.0)
    glitch(c, t, 0.5 * math.exp(-max(0, lt - 1.0) * 6) * (lt > 1.0), seed=5)
    return 0.3 * math.exp(-(lt - 1.0) * 10) if lt > 1.0 else 0.0


# =============================================================== S6 8.8-11.4 clock radio 5:58; the bathroom door, ajar
def s6(c, t, f):
    lt = t - 8.8
    if lt < 1.4:
        c.save(); zoom(c, 1.0 + 0.06 * lt, 440, 800)
        clock_radio(c, t, '5:58', light=0.5, blink=False)
        c.restore()
        darkness(c, 440, 820, 820, dark=0.4, tint=0.0)
        return 0.12 * math.exp(-lt * 12)
    l2 = lt - 1.4
    c.save(); zoom(c, 1.0 + 0.08 * l2, 360, 900)
    bath_door(c, t, ajar=lerp(0.18, 0.24, ease(seg(l2, 0.3, 1.0))), light=0.7, beam=(lerp(700, 480, ease(seg(l2, 0, 0.6))), 900, 460))
    c.restore()
    return 0.1 * math.exp(-l2 * 12)


# =============================================================== S7 11.4-13.6 JUMP SCARE: its face out of the dark
def s7(c, t, f):
    lt = t - 11.4
    k = seg(lt, 0.1, 0.22)
    if lt < 0.1:
        bath_door(c, t, ajar=0.24, light=0.7, beam=(480, 900, 460))
        return 0.0
    c.drawRect(FULL, paint('#020202'))
    glow(c, 540, 820, 800, '#fff4d8', 0.22)
    scare_face(c, 540, 860, lerp(0.7, 1.0, ease_out(k)) + 0.02 * lt, t, open_=ease(seg(lt, 0.2, 0.9)), tilt=-8)
    darkness(c, 540, 800, 820, dark=0.5, tint=0.0)
    ask_now(c, t, lt - 0.15)
    glitch(c, t, 1.0 * math.exp(-(lt - 0.1) * 2.2), seed=9)
    return 0.75 * math.exp(-(lt - 0.1) * 9)


# =============================================================== S8 13.6-18.4 the vote: it decides the ending
def s8(c, t, f):
    lt = t - 13.6
    clock_radio(c, t, '5:59', light=0.45)
    darkness(c, 440, 820, 600, dark=0.7, tint=0.0)
    c.drawRect(FULL, paint('#000000', 0.35))
    vote_card(c, t, lt, "TWO MINUTES TO DAWN.\nWHAT DO YOU DO?", 'RUN WITH HALE', 'HIDE TILL DAWN', 7,
              footer='COMMENT  A  OR  B  ·  YOU DECIDE THE ENDING')
    if lt < 1.6:
        ask_now(c, t, 1.0)
    return 0.12 * math.exp(-lt * 10)


# =============================================================== S9 18.4-19.5 rewatch: his shadow on the wall
def s9(c, t, f):
    lt = t - 18.4
    c.save(); zoom(c, 1.05 + 0.3 * ease(seg(lt, 0.0, 1.0)), 680, 820)
    room9_dark(c, t, beam=(600, 860, 560), hale_x=500, hale_h=1250, shadow=1.0, light=0.8)
    c.restore()
    return 0.15 * math.exp(-lt * 10)


# =============================================================== S10 19.5-20.0 loop into Room 9's door, about to open
def s10(c, t, f):
    lt = t - 19.5
    room9_open(c, t, 0.0, 0.0)
    glitch(c, t, 0.6 * ease_in(seg(lt, 0.1, 0.5)), seed=12)
    return 0.0


SCENES = [(0.0, 1.4, s1), (1.4, 3.0, s2), (3.0, 5.0, s3), (5.0, 6.8, s4), (6.8, 8.8, s5), (8.8, 11.4, s6),
          (11.4, 13.6, s7), (13.6, 18.4, s8), (18.4, 19.5, s9), (19.5, 20.0, s10)]
