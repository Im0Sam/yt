"""fg02-b — Night Shift Rules: Fernhill Gas, Episode 2, branch B (viewers voted KILL THE LIGHTS). Standalone mini-story.
Frame 1: the canopy lights bang out (0.3 s) and in the black the Visitor is standing out on the forecourt, walking toward
the glass, lit only by the kiosk's spill. Hook = rule 2: "NEVER TURN OFF / THE LIGHTS." Your hand throws the CANOPY
breaker to OFF. The car at pump 2: dome light on, seat empty. CAM 02 (night vision): it stands by pump 1, head turning to
the camera. The back of Mae's note (clue): "If the lights ever go out, it can come inside. The breaker is out back."
The door bell rings; the door drifts open on the black. Calm: nothing there. Scare 11.5 s: its face beside you in the
register's green glow: "Dark now. I can come in." Vote: A lights back on / B hide in the cooler. Rewatch: the note.
Loop into frame 1. Scene functions take GLOBAL time t; return = flash."""
import math
import skia
from lib import *
import horror
from horror import (darkness, flicker, glitch, zoom, ask_now, vote_card, car, car_driver, forecourt, kiosk_frame, cctv,
                    note_focus, breaker_panel, lights_out, kiosk_door, inside_scare, FERN_BACK, FULL)
from characters import visitor

horror.CRT_FULL = True
horror.DARK_SCALE = 0.8


# =============================================================== S1 0-1.4 the lights bang out: it's out there, coming
def s1(c, t, f):
    lt = t
    out = 0.0 if lt < 0.3 else 1.0 - 0.25 * math.exp(-(lt - 0.3) * 14) * (int(lt * 30) % 2)
    hit = lt > 0.3
    sx, sy = shake(lt, 16 * math.exp(-max(0, lt - 0.3) * 6) * hit)
    c.save(); c.translate(sx, sy)
    zoom(c, 1.0 + 0.04 * lt, 540, 1000)
    lights_out(c, t, lt, out=out, who=1.0, near=0.5 + 0.25 * ease(seg(lt, 0.0, 1.4)))
    c.restore()
    glitch(c, t, 0.6 * math.exp(-(lt - 0.3) * 5) if hit else 0.15, seed=1)
    return 0.5 * math.exp(-(lt - 0.3) * 9) if hit else 0.0


# =============================================================== S2 1.4-3.2 your hand throws the CANOPY breaker
def s2(c, t, f):
    lt = t - 1.4
    c.save(); c.translate(0, -230); zoom(c, 1.05 + 0.04 * lt, 520, 1150)
    breaker_panel(c, t, flip=ease(seg(lt, 0.15, 0.45)), light=0.7)
    c.restore()
    darkness(c, 520, 920, 760, dark=0.55, tint=0.0)
    return 0.15 * math.exp(-lt * 12) + 0.12 * (0.45 < lt < 0.55)


# =============================================================== S3 3.2-5.0 the car: dome light on, seat empty
def s3(c, t, f):
    lt = t - 3.2
    c.save(); zoom(c, 1.15 + 0.2 * ease(seg(lt, 0.0, 1.8)), 640, 1050)
    forecourt(c, t, flick=1.0, light=0.55, lamps_off=1.0)
    car(c, 560, 1290, 1.15, t, head=0.0, light=0.45)
    car_driver(c, 560, 1290, 1.15, t, who=0.0, dome=1.0)
    c.restore()
    sp = skia.Paint(AntiAlias=True); sp.setShader(rad_shader(540, 1600, 900, [('#e8f5d0', 0.2), ('#e8f5d0', 0.0)]))
    c.drawRect(FULL, sp)
    kiosk_frame(c, t, light=0.6)
    return 0.12 * math.exp(-lt * 12)


# =============================================================== S4 5.0-6.8 CAM 02: it stands by pump 1, head turning
def s4(c, t, f):
    lt = t - 5.0
    c.save(); zoom(c, 1.25 + 0.05 * lt, 300, 900)
    forecourt(c, t, flick=1.0, light=0.75, lamps_off=0.6)
    visitor(c, 330, 1180, 820, t * 1.2, view='back', light=0.8, head_turn=ease(seg(lt, 0.6, 1.4)), rim='#e8f5d0', rim_a=0.8)
    c.restore()
    cctv(c, t, label='CAM 02  FORECOURT', stamp='03:14:07')
    glitch(c, t, 0.25 + 0.3 * (int(lt * 6) % 4 == 0), seed=4)
    return 0.12 * math.exp(-lt * 12)


# =============================================================== S5 6.8-8.8 the back of Mae's note (clue)
def s5(c, t, f):
    lt = t - 6.8
    note_focus(c, t, lt, FERN_BACK, (2, 3, 4, 6, 7), seed=307, cy=900)
    glitch(c, t, 0.3 * math.exp(-lt * 10), seed=5)
    return 0.15 * math.exp(-lt * 12)


# =============================================================== S6 8.8-10.0 the door bell rings, the door drifts open
def s6(c, t, f):
    lt = t - 8.8
    c.save(); zoom(c, 1.0 + 0.08 * lt, 560, 700)
    kiosk_door(c, t, swing=math.exp(-lt * 2.5), ajar=0.35 * ease(seg(lt, 0.1, 1.2)), light=0.6)
    c.restore()
    darkness(c, 560, 700, 820, dark=0.4, tint=0.0)
    return 0.12 * math.exp(-lt * 12)


# =============================================================== S6b 10.0-11.4 calm: nothing's there
def s6b(c, t, f):
    lt = t - 10.0
    c.save(); zoom(c, 1.1 + 0.05 * lt, 560, 900)
    kiosk_door(c, t, swing=0.0, ajar=0.35, light=0.55)
    c.restore()
    darkness(c, 560, 900, 800, dark=0.5, tint=0.0)
    return 0.1 * math.exp(-lt * 12)


# =============================================================== S7 11.4-13.6 JUMP SCARE: its face beside you
def s7(c, t, f):
    lt = t - 11.4
    if lt < 0.1:
        c.save(); zoom(c, 1.17, 560, 900)
        kiosk_door(c, t, ajar=0.35, light=0.5)
        c.restore()
        darkness(c, 560, 900, 800, dark=0.55, tint=0.0)
        return 0.0
    k = seg(lt, 0.1, 0.22)
    sx, sy = shake(lt, 22 * math.exp(-(lt - 0.1) * 5))
    c.save(); c.translate(sx, sy)
    inside_scare(c, t, lt, k)
    c.restore()
    ask_now(c, t, lt - 0.15)
    glitch(c, t, 1.0 * math.exp(-(lt - 0.1) * 2.2), seed=9)
    return 0.75 * math.exp(-(lt - 0.1) * 9)


# =============================================================== S8 13.6-18.4 the vote
def s8(c, t, f):
    lt = t - 13.6
    lights_out(c, t, lt, out=1.0, who=0.0)
    darkness(c, 540, 900, 900, dark=0.4, tint=0.0)
    vote_card(c, t, lt, "IT'S INSIDE.\nWHAT DO YOU DO?", 'LIGHTS BACK ON', 'HIDE IN THE COOLER', 3)
    if lt < 1.6:
        ask_now(c, t, 1.0)
    return 0.12 * math.exp(-lt * 10)


# =============================================================== S9 18.4-19.5 rewatch: the back of the note
def s9(c, t, f):
    lt = t - 18.4
    note_focus(c, t, 1.5 + lt, FERN_BACK, (6, 7), seed=307, cy=900)
    return 0.1 * math.exp(-lt * 12)


# =============================================================== S10 19.5-20.0 loop: the canopy flickering, about to die
def s10(c, t, f):
    lt = t - 19.5
    lights_out(c, t, lt, out=0.6 * (int(lt * 20) % 2), who=1.0, near=0.45)
    glitch(c, t, 0.5 * ease_in(seg(lt, 0.1, 0.5)), seed=12)
    return 0.0


SCENES = [(0.0, 1.4, s1), (1.4, 3.2, s2), (3.2, 5.0, s3), (5.0, 6.8, s4), (6.8, 8.8, s5), (8.8, 10.0, s6),
          (10.0, 11.4, s6b), (11.4, 13.6, s7), (13.6, 18.4, s8), (18.4, 19.5, s9), (19.5, 20.0, s10)]
