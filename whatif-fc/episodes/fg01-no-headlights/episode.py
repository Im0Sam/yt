"""fg01 — Night Shift Rules: Fernhill Gas, Episode 1 (arc03, standalone opener). Vote at the end.
Frame 1: a dark car with its headlights OFF rushes in under the white canopy and slams to a stop right at the kiosk
window (0.3 s), a too-tall silhouette at the wheel with two pinpoint eyes. Hook = rule 1: "NO HEADLIGHTS? / DON'T SERVE
IT." Mae's rules note at the register. The intercom: "Pump two, please." Your finger hovers over PUMP 2 (LOCKED) and
pulls back. At pump 2 its interior light clicks on: nobody's driving. Clue: the fuel gauge reads FULL. Calm, empty
forecourt ("So what does it want?"). Scare 11.5 s: its face and long hands slam onto the kiosk glass: "Pump two. Or I
come in." Vote: A unlock pump 2 / B kill the lights (both break a rule). Rewatch: the gauge. Loop into frame 1.
Scene functions take GLOBAL time t; return = flash."""
import math
import skia
from lib import *
import horror
from horror import (darkness, flicker, glitch, zoom, ask_now, vote_card, car, car_driver, forecourt, kiosk_frame, note_focus,
                    pump_console, fuel_gauge, face_on_glass, FERN_RULES, FULL)

horror.CRT_FULL = True
horror.DARK_SCALE = 0.8


def rush(c, t, lt, k):
    """The car rolling in; k 0..1 = far -> stopped at the glass."""
    sc = lerp(0.6, 2.4, k)
    x = lerp(600, 540, k)
    y = lerp(1180, 1500, k)
    forecourt(c, t, flick=0.9 + 0.1 * flicker(t, 3))
    car(c, x, y, sc, t, head=0.0, light=0.75, shadow=1.0)
    car_driver(c, x, y, sc, t, who=1.0, eyes=1.0)
    kiosk_frame(c, t)


# =============================================================== S1 0-1.4 no headlights: it slams to a stop at the glass
def s1(c, t, f):
    lt = t
    k = ease_out(seg(lt, -0.25, 0.3))
    hit = lt > 0.3
    sx, sy = shake(lt, 18 * math.exp(-max(0, lt - 0.3) * 6) * hit)
    c.save(); c.translate(sx, sy + 14 * math.exp(-max(0, lt - 0.3) * 7) * hit)
    zoom(c, 1.0 + 0.03 * lt, 540, 1000)
    rush(c, t, lt, k)
    c.restore()
    glitch(c, t, 0.6 * math.exp(-(lt - 0.3) * 5) if hit else 0.15, seed=1)
    return 0.45 * math.exp(-(lt - 0.3) * 9) if hit else 0.0


# =============================================================== S2 1.4-3.2 Mae's rules note at the register
def s2(c, t, f):
    lt = t - 1.4
    note_focus(c, t, lt, FERN_RULES, (2, 3), cy=920)
    glitch(c, t, 0.3 * math.exp(-lt * 10), seed=2)
    return 0.15 * math.exp(-lt * 12)


# =============================================================== S3 3.2-5.0 the intercom: "Pump two, please."
def s3(c, t, f):
    lt = t - 3.2
    talk = clamp(0.5 + 0.5 * math.sin(t * 22)) * (0.15 < lt < 1.6)
    c.save(); zoom(c, 1.35 - 0.06 * lt, 560, 640)
    pump_console(c, t, talk=talk, light=0.7, buttons=False)
    c.restore()
    darkness(c, 560, 600, 560, dark=0.9, tint=0.0)
    glitch(c, t, 0.2 * talk, seed=3)
    return 0.12 * math.exp(-lt * 12)


# =============================================================== S4 5.0-6.8 your finger over PUMP 2 ... and back
def s4(c, t, f):
    lt = t - 5.0
    press = ease(seg(lt, 0.0, 0.8)) * 0.85 - 0.85 * ease(seg(lt, 1.0, 1.6))
    c.save(); zoom(c, 1.05 + 0.04 * lt, 700, 1100)
    pump_console(c, t, press=max(0.0, press), talk=0.0, light=0.72)
    c.restore()
    darkness(c, 700, 1080, 820, dark=0.45, tint=0.0)
    return 0.12 * math.exp(-lt * 12)


def at_pump(c, t, dome, zz=1.0, who=0.0):
    c.save(); zoom(c, zz, 760, 1150)
    forecourt(c, t, flick=0.88 + 0.12 * flicker(t, 5, dead=0.1))
    car(c, 560, 1290, 1.15, t, head=0.0, light=0.7)
    car_driver(c, 560, 1290, 1.15, t, who=who, dome=dome)
    c.restore()
    kiosk_frame(c, t)


# =============================================================== S5 6.8-8.8 at pump 2 its light clicks on: nobody's driving
def s5(c, t, f):
    lt = t - 6.8
    dome = 1.0 if lt > 0.4 else 0.0
    at_pump(c, t, dome, zz=1.0 + 0.3 * ease(seg(lt, 0.0, 2.0)), who=0.0)
    return 0.12 * math.exp(-lt * 12) + 0.1 * (0.4 < lt < 0.5)


# =============================================================== S6 8.8-10.0 the clue: the tank is FULL
def s6(c, t, f):
    lt = t - 8.8
    c.save(); zoom(c, 1.1 + 0.08 * lt, 620, 880)
    fuel_gauge(c, t, needle=1.0, dome=1.0)
    c.restore()
    return 0.12 * math.exp(-lt * 12)


# =============================================================== S6b 10.0-11.4 calm: the car sits dark. "So what does it want?"
def s6b(c, t, f):
    lt = t - 10.0
    at_pump(c, t, 0.0, zz=1.0 + 0.05 * lt, who=0.0)
    darkness(c, 640, 1100, 1000, dark=0.25, tint=0.0)
    return 0.1 * math.exp(-lt * 12)


# =============================================================== S7 11.4-13.6 JUMP SCARE: its face slams onto the glass
def s7(c, t, f):
    lt = t - 11.4
    if lt < 0.1:
        at_pump(c, t, 0.0, zz=1.07)
        return 0.0
    k = seg(lt, 0.1, 0.22)
    sx, sy = shake(lt, 22 * math.exp(-(lt - 0.1) * 5))
    c.save(); c.translate(sx, sy)
    forecourt(c, t, flick=0.6 + 0.4 * flicker(t, 9, dead=0.3))
    car(c, 560, 1290, 1.15, t, head=0.0, light=0.5)
    c.drawRect(FULL, paint('#000000', 0.35))
    face_on_glass(c, t, lt, k)
    kiosk_frame(c, t, glare=0.5)
    c.restore()
    ask_now(c, t, lt - 0.15)
    glitch(c, t, 1.0 * math.exp(-(lt - 0.1) * 2.2), seed=9)
    return 0.75 * math.exp(-(lt - 0.1) * 9)


# =============================================================== S8 13.6-18.4 the vote
def s8(c, t, f):
    lt = t - 13.6
    forecourt(c, t, flick=0.5 + 0.5 * flicker(t, 13, dead=0.35))
    car(c, 560, 1290, 1.15, t, head=0.0, light=0.45)
    kiosk_frame(c, t, light=0.5)
    darkness(c, 540, 900, 900, dark=0.5, tint=0.0)
    vote_card(c, t, lt, "IT WANTS PUMP 2.\nWHAT DO YOU DO?", 'UNLOCK PUMP 2', 'KILL THE LIGHTS', 2)
    if lt < 1.6:
        ask_now(c, t, 1.0)
    return 0.12 * math.exp(-lt * 10)


# =============================================================== S9 18.4-19.5 rewatch: the gauge
def s9(c, t, f):
    lt = t - 18.4
    c.save(); zoom(c, 1.2 + 0.25 * ease(seg(lt, 0.0, 1.0)), 760, 760)
    fuel_gauge(c, t, needle=1.0, dome=1.0)
    c.restore()
    return 0.1 * math.exp(-lt * 12)


# =============================================================== S10 19.5-20.0 loop: it's rolling in again
def s10(c, t, f):
    lt = t - 19.5
    rush(c, t, lt, ease_in(seg(lt, 0.0, 0.5)) * 0.6)
    glitch(c, t, 0.5 * ease_in(seg(lt, 0.1, 0.5)), seed=12)
    return 0.0


SCENES = [(0.0, 1.4, s1), (1.4, 3.2, s2), (3.2, 5.0, s3), (5.0, 6.8, s4), (6.8, 8.8, s5), (8.8, 10.0, s6),
          (10.0, 11.4, s6b), (11.4, 13.6, s7), (13.6, 18.4, s8), (18.4, 19.5, s9), (19.5, 20.0, s10)]
