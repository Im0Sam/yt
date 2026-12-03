"""ns06-b — Night Shift Rules, Episode 6, the finale (branch B: viewers voted WAIT FOR DAWN on ns05-b).
Frame 1: the office door swings open on the tall thin thing wearing Hale's cardigan, backlit, throwing no shadow.
You waited. Outside Room 9 a long grey hand picked up Hale's key ring. CAM 04: it walked up the hall to the office,
keys swinging. The deadbolt turned: "I always have my key." (the rules note's P.S.). You hid under the desk. The door
opened; its long legs walked in and stopped right beside you, no shadow in the hallway light. Silence.
Jump scare: its face hangs down upside-down under the desk edge, "Found you." Vote (decides the ending): A run for it / B don't move.
Clue: the window behind the blinds is turning blue (dawn): 13.6-19.5 s. "Look at the window."
Scene functions take GLOBAL time t; return = flash."""
import math
import skia
from lib import *
import horror
from characters import visitor
from horror import (darkness, flicker, corridor, scare_face, glitch, cctv, ask_now, vote_card, zoom, doorway, keys_on_carpet,
                    key_ring, reach_hand, deadbolt, under_desk, office_window, FULL, WALL)

horror.CRT_FULL = True
horror.DARK_SCALE = 0.8


def office_open(c, t, op, lt):
    sx, sy = shake(lt, 16 * math.exp(-max(0, lt - 0.3) * 5) * (lt > 0.3))
    c.save(); c.translate(sx, sy); zoom(c, 1.05 + 0.04 * lt, 540, 1000)
    doorway(c, t, open_=op, who='visitor', near=0.2, shadow=0.0, light=0.35, inside='hall', room='office')
    c.restore()
    darkness(c, 540, 1000, 900, dark=0.35, tint=0.0)


# =============================================================== S1 0-1.4 the office door swings open: it's standing there
def s1(c, t, f):
    lt = t
    office_open(c, t, ease_out(seg(lt, 0.15, 0.45)), lt)
    glitch(c, t, 0.8 * math.exp(-(lt - 0.3) * 4) if lt > 0.3 else 0.2, seed=1)
    return 0.55 * math.exp(-(lt - 0.3) * 9) if lt > 0.3 else 0.0


# =============================================================== S2 1.4-3.0 a long grey hand takes Hale's keys
def s2(c, t, f):
    lt = t - 1.4
    lift = ease(seg(lt, 0.8, 1.5))
    c.save(); zoom(c, 1.0 + 0.04 * lt, 540, 1000)
    keys_on_carpet(c, t, room_light=0.0, light=0.75, ring=False)
    key_ring(c, 560, lerp(1000, 560, lift), 0.9, t, light=0.9, missing=0)
    hy = lerp(-300, 900, ease_out(seg(lt, 0.0, 0.7))) - 440 * lift
    reach_hand(c, 600, hy, 1.0, ang=8, kind='it', light=0.8, curl=0.9 * seg(lt, 0.55, 0.8))
    c.restore()
    darkness(c, 560, 950, 820, dark=0.45)
    return 0.15 * math.exp(-lt * 12)


# =============================================================== CAM 04: it walks up the hall to the office
LAMPS = (2.5, 7.0, 11.5, 16.0, 20.5)


def hall_feed(cc, t, lt, Z=12.0):
    cam = Cam(horizon=640, F=820, h=2.45, xoff=0.0)
    lamps = [(z, 0.9 * (flicker(t, 3 + i, dead=0.25) if i == 1 else 1.0)) for i, z in enumerate(LAMPS)]
    corridor(cc, t, cam, lamps=lamps, length=26, end_glow=0.5)
    x, y = cam.p(0.2, Z)
    visitor(cc, x, y, cam.s(Z, 2.25), t * 1.6, view='front', light=0.85, rim='#e8f5d0', rim_a=0.6)
    hx, hy = cam.p(0.62, Z)
    key_ring(cc, hx, hy - cam.s(Z, 0.95), 0.00025 * cam.s(Z, 2.25), t, light=0.9, missing=0)
    cctv(cc, t, 'CAM 04  HALLWAY', '05:41:%02d' % (int(lt * 3) % 60))


# =============================================================== S3 3.0-5.0 CAM 04: it walks to your door
def s3(c, t, f):
    lt = t - 3.0
    img = horror.offscreen(hall_feed, t, lt, Z=lerp(10.5, 4.6, ease(seg(lt, 0.0, 2.0))))
    c.save(); zoom(c, 1.0 + 0.04 * lt, 540, 830)
    horror.crt(c, t, img)
    c.restore()
    darkness(c, 540, 830, 800, dark=0.45, tint=0.0)
    glitch(c, t, 0.3 * math.exp(-lt * 8), seed=3)
    return 0.15 * math.exp(-lt * 12)


# =============================================================== S4 5.0-6.8 the deadbolt turns: it has his key
def s4(c, t, f):
    lt = t - 5.0
    c.save(); zoom(c, 1.0 + 0.05 * lt, 540, 900)
    deadbolt(c, t, turn=1.0 - ease(seg(lt, 0.4, 1.3)), light=0.55, keys=1.0 if 0.3 < lt < 1.4 else 0.0)
    c.restore()
    darkness(c, 540, 900, 760, dark=0.5, tint=0.05)
    return 0.12 * math.exp(-lt * 12) + 0.25 * math.exp(-max(0, lt - 1.3) * 14) * (lt > 1.3)


# =============================================================== S5 6.8-8.8 under the desk: the door opens
def s5(c, t, f):
    lt = t - 6.8
    c.save(); zoom(c, 1.0 + 0.03 * lt, 640, 800)
    under_desk(c, t, door=ease(seg(lt, 0.5, 1.6)), light=0.55)
    c.restore()
    return 0.12 * math.exp(-lt * 12)


# =============================================================== S6 8.8-11.4 its legs walk in, stop beside you; no shadow
def s6(c, t, f):
    lt = t - 8.8
    w = ease(seg(lt, 0.0, 1.3))
    c.save(); zoom(c, 1.0 + 0.04 * lt, 640, 900)
    under_desk(c, t, door=1.0, legs_x=lerp(820, 400, w), step=lt * 1.1 * (w < 1), light=0.55, face=-1)
    c.restore()
    return 0.1 * math.exp(-lt * 12)


def hanging_face(c, t, lt, k):
    def inner(cc):
        scare_face(cc, 560, lerp(-300, 640, ease_out(k)), 0.95 + 0.02 * lt, t, open_=ease(seg(lt, 0.2, 0.9)), tilt=180)
    return inner


# =============================================================== S7 11.4-13.6 JUMP SCARE: its face, upside-down
def s7(c, t, f):
    lt = t - 11.4
    k = seg(lt, 0.1, 0.25)
    if lt < 0.1:
        under_desk(c, t, door=1.0, legs_x=400, light=0.55, face=-1)
        return 0.0
    under_desk(c, t, door=1.0, legs_x=400, light=0.55, face=-1, inner=hanging_face(c, t, lt, k))
    ask_now(c, t, lt - 0.15)
    glitch(c, t, 1.0 * math.exp(-(lt - 0.1) * 2.2), seed=9)
    return 0.75 * math.exp(-(lt - 0.1) * 9)


# =============================================================== S8 13.6-18.4 the vote, over the window going blue
def s8(c, t, f):
    lt = t - 13.6
    office_window(c, t, blinds=1.0, light=0.4, dawn=lerp(0.25, 0.45, lt / 4.8))
    darkness(c, 540, 860, 700, dark=0.6, tint=0.0)
    c.drawRect(FULL, paint('#000000', 0.35))
    vote_card(c, t, lt, "IT FOUND YOU. 5:59.\nWHAT DO YOU DO?", 'RUN FOR IT', "DON'T MOVE", 7,
              footer='COMMENT  A  OR  B  ·  YOU DECIDE THE ENDING')
    if lt < 1.6:
        ask_now(c, t, 1.0)
    return 0.12 * math.exp(-lt * 10)


# =============================================================== S9 18.4-19.5 rewatch: the sky behind the blinds
def s9(c, t, f):
    lt = t - 18.4
    c.save(); zoom(c, 1.1 + 0.3 * ease(seg(lt, 0.0, 1.0)), 540, 900)
    office_window(c, t, blinds=1.0, light=0.45, dawn=lerp(0.45, 0.7, lt))
    c.restore()
    darkness(c, 540, 900, 900, dark=0.35)
    return 0.15 * math.exp(-lt * 10)


# =============================================================== S10 19.5-20.0 loop into the office door, about to open
def s10(c, t, f):
    lt = t - 19.5
    office_open(c, t, 0.0, 0.0)
    glitch(c, t, 0.6 * ease_in(seg(lt, 0.1, 0.5)), seed=12)
    return 0.0


SCENES = [(0.0, 1.4, s1), (1.4, 3.0, s2), (3.0, 5.0, s3), (5.0, 6.8, s4), (6.8, 8.8, s5), (8.8, 11.4, s6),
          (11.4, 13.6, s7), (13.6, 18.4, s8), (18.4, 19.5, s9), (19.5, 20.0, s10)]
