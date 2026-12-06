"""fg02-a — Night Shift Rules: Fernhill Gas, Episode 2, branch A (viewers voted UNLOCK PUMP 2). Standalone mini-story.
Frame 1: a long grey hand slaps flat on the inside of the dark car's rear window (0.3 s), big and centred. Hook = rule 3:
"DON'T LOOK IN / THE BACK SEAT." You served it: PUMP 2 flips to READY. The pump runs by itself (SALE $ spinning,
GALLONS stuck at 0.000, nobody holding the hose). The receipt prints: "PAID: 1 CLERK" (clue). In the fogged back window
a word is drawn from inside: RUN. The last clerk's name tag (DALE) is pressed to the glass. The pump clicks off: calm.
Scare 11.5 s: the rear door flies open, its face lunges out: "Your turn. Get in." Vote: A run for the road / B hide in
the cooler. Rewatch: the receipt. Loop into frame 1. Scene functions take GLOBAL time t; return = flash."""
import math
import skia
from lib import *
import horror
from horror import (darkness, flicker, glitch, zoom, ask_now, vote_card, car, car_driver, forecourt, kiosk_frame,
                    pump_console, pump_display, receipt, rear_window, back_seat_scare, FULL)

horror.CRT_FULL = True
horror.DARK_SCALE = 0.8

RECEIPT = ['FERNHILL GAS', 'PUMP 2', 'GALLONS  0.000', 'PAID:  1 CLERK', 'THANK YOU']


def slap(c, t, lt):
    k = ease_out(seg(lt, -0.15, 0.3))
    hit = lt > 0.3
    sx, sy = shake(lt, 20 * math.exp(-max(0, lt - 0.3) * 6) * hit)
    c.save(); c.translate(sx, sy)
    zoom(c, 1.02 + 0.03 * lt, 560, 900)
    rear_window(c, t, hand=k, fog=0.35 * hit * ease(seg(lt, 0.3, 1.2)), slap=math.exp(-max(0, lt - 0.3) * 8) * hit)
    c.restore()
    return hit


# =============================================================== S1 0-1.4 a hand slaps the back window from inside
def s1(c, t, f):
    lt = t
    hit = slap(c, t, lt)
    glitch(c, t, 0.6 * math.exp(-(lt - 0.3) * 5) if hit else 0.15, seed=1)
    return 0.45 * math.exp(-(lt - 0.3) * 9) if hit else 0.0


# =============================================================== S2 1.4-3.2 you served it: PUMP 2 -> READY
def s2(c, t, f):
    lt = t - 1.4
    press = ease(seg(lt, 0.0, 0.5)) * 0.9 - 0.9 * ease(seg(lt, 1.0, 1.6))
    c.save(); zoom(c, 1.05 + 0.04 * lt, 700, 1100)
    pump_console(c, t, press=max(0.0, press), light=0.75, p2_ready=1.0 if lt > 0.5 else 0.0)
    c.restore()
    darkness(c, 700, 1080, 820, dark=0.4, tint=0.0)
    glitch(c, t, 0.35 * math.exp(-(lt - 0.5) * 10) if lt > 0.5 else 0.0, seed=2)
    return 0.15 * math.exp(-lt * 12) + 0.12 * (0.5 < lt < 0.6)


# =============================================================== S3 3.2-5.0 the pump runs by itself
def s3(c, t, f):
    lt = t - 3.2
    c.save(); zoom(c, 1.0 + 0.08 * lt, 540, 640)
    pump_display(c, t, spin=1.0 + lt, light=0.75)
    c.restore()
    darkness(c, 540, 620, 760, dark=0.35, tint=0.0)
    return 0.12 * math.exp(-lt * 12)


# =============================================================== S4 5.0-6.8 the receipt prints: PAID: 1 CLERK
def s4(c, t, f):
    lt = t - 5.0
    c.save(); zoom(c, 1.0 + 0.05 * lt, 540, 700)
    receipt(c, t, lt, RECEIPT, out=seg(lt, 0.1, 1.3), hl=(3,))
    c.restore()
    darkness(c, 540, 650, 820, dark=0.35, tint=0.0)
    return 0.12 * math.exp(-lt * 12)


# =============================================================== S5 6.8-8.8 a word drawn in the fog from inside: RUN
def s5(c, t, f):
    lt = t - 6.8
    c.save(); zoom(c, 1.0 + 0.06 * lt, 560, 860)
    rear_window(c, t, fog=ease(seg(lt, 0.0, 0.4)), write=seg(lt, 0.35, 1.5), word='RUN')
    c.restore()
    return 0.12 * math.exp(-lt * 12)


# =============================================================== S6 8.8-10.0 the last clerk's name tag on the glass
def s6(c, t, f):
    lt = t - 8.8
    c.save(); zoom(c, 1.15 + 0.08 * lt, 560, 820)
    rear_window(c, t, fog=0.3, tag=ease_out(seg(lt, 0.0, 0.35)))
    c.restore()
    glitch(c, t, 0.25 * math.exp(-lt * 8), seed=6)
    return 0.12 * math.exp(-lt * 12)


def at_pump(c, t, zz=1.0, light=0.7):
    c.save(); zoom(c, zz, 760, 1150)
    forecourt(c, t, flick=0.88 + 0.12 * flicker(t, 5, dead=0.1))
    car(c, 560, 1290, 1.15, t, head=0.0, light=light)
    car_driver(c, 560, 1290, 1.15, t, who=0.0, dome=0.0)
    c.restore()
    kiosk_frame(c, t)


# =============================================================== S6b 10.0-11.4 calm: the pump clicks off, the car sits dark
def s6b(c, t, f):
    lt = t - 10.0
    at_pump(c, t, zz=1.0 + 0.06 * lt)
    darkness(c, 640, 1100, 1000, dark=0.25, tint=0.0)
    return 0.1 * math.exp(-lt * 12)


# =============================================================== S7 11.4-13.6 JUMP SCARE: the back door flies open
def s7(c, t, f):
    lt = t - 11.4
    if lt < 0.1:
        at_pump(c, t, zz=1.08)
        return 0.0
    k = seg(lt, 0.1, 0.24)
    sx, sy = shake(lt, 22 * math.exp(-(lt - 0.1) * 5))
    c.save(); c.translate(sx, sy)
    back_seat_scare(c, t, lt, k)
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
    vote_card(c, t, lt, "IT WANTS YOU IN\nTHE BACK SEAT.", 'RUN FOR THE ROAD', 'HIDE IN THE COOLER', 3)
    if lt < 1.6:
        ask_now(c, t, 1.0)
    return 0.12 * math.exp(-lt * 10)


# =============================================================== S9 18.4-19.5 rewatch: the receipt
def s9(c, t, f):
    lt = t - 18.4
    c.save(); zoom(c, 1.15 + 0.2 * ease(seg(lt, 0.0, 1.0)), 540, 560)
    receipt(c, t, 2.0, RECEIPT, out=1.0, hl=(3,))
    c.restore()
    return 0.1 * math.exp(-lt * 12)


# =============================================================== S10 19.5-20.0 loop: the hand rising to the glass again
def s10(c, t, f):
    lt = t - 19.5
    c.save(); zoom(c, 1.02, 560, 900)
    rear_window(c, t, hand=ease_in(seg(lt, 0.0, 0.5)) * 0.7)
    c.restore()
    glitch(c, t, 0.5 * ease_in(seg(lt, 0.1, 0.5)), seed=12)
    return 0.0


SCENES = [(0.0, 1.4, s1), (1.4, 3.2, s2), (3.2, 5.0, s3), (5.0, 6.8, s4), (6.8, 8.8, s5), (8.8, 10.0, s6),
          (10.0, 11.4, s6b), (11.4, 13.6, s7), (13.6, 18.4, s8), (18.4, 19.5, s9), (19.5, 20.0, s10)]
