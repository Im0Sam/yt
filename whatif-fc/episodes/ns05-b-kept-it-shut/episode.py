"""ns05-b — Night Shift Rules, Episode 5 (branch B: viewers voted KEEP IT SHUT on ns04-b).
Frame 1: Room 9's door bursts open on lamp light, the Visitor standing in it (rule 2: if its light is on, don't look).
You kept the office door shut; under it, Hale's feet walk away. CAM 04: Hale walks down the hall to Room 9, its door
ajar and lit. At the door: "I know you're in there." Something crosses the slit. CAM 04: the hall lights die one by one.
They come back: Hale is gone, only his key ring on the carpet in front of Room 9, and Room 9's light goes out.
Jump scare: its face fills the frame, "Come and get him." Vote: A save Hale / B wait for dawn.
Clue: Room 9's light is OFF now (rule 2 only forbids looking while it's on): 10.3-11.4 s and 18.4-19.5 s.
Growth format v2 (20 s) with a figure-in-motion opener instead of the face close-up (2026-12-02 data note).
Scene functions take GLOBAL time t; return = flash."""
import math
import skia
from lib import *
import horror
from characters import hale
from horror import (darkness, flicker, corridor, scare_face, glitch, cctv, crt, offscreen, ask_now, vote_card, zoom,
                    under_door, room_door, wall_clock, doorway, keys_on_carpet, RED, FULL, WALL)

horror.CRT_FULL = True
horror.DARK_SCALE = 0.8


def room9_burst(c, t, op, lt):
    sx, sy = shake(lt, 16 * math.exp(-max(0, lt - 0.3) * 5) * (lt > 0.3))
    c.save(); c.translate(sx, sy); zoom(c, 1.05 + 0.04 * lt, 540, 1000)
    doorway(c, t, open_=op, who='visitor', near=0.3, shadow=0.0, light=0.35, inside='room9', plate='9', room='hall')
    c.restore()
    darkness(c, 540, 1000, 900, dark=0.35, tint=0.0)


# =============================================================== S1 0-1.4 Room 9 bursts open: it's standing there
def s1(c, t, f):
    lt = t
    room9_burst(c, t, ease_out(seg(lt, 0.15, 0.45)), lt)
    glitch(c, t, 0.8 * math.exp(-(lt - 0.3) * 4) if lt > 0.3 else 0.2, seed=1)
    return 0.55 * math.exp(-(lt - 0.3) * 9) if lt > 0.3 else 0.0


# =============================================================== S2 1.4-3.0 under your door: Hale's feet walk away
def s2(c, t, f):
    lt = t - 1.4
    feet = 1.0 - ease(seg(lt, 0.7, 1.3))
    c.save(); zoom(c, 1.0 + 0.05 * lt, 540, 960)
    under_door(c, t, feet=feet, shadows=1.0, light=0.85, shuffle=0.6 * feet)
    c.restore()
    darkness(c, 540, 1000, 820, dark=0.5)
    return 0.15 * math.exp(-lt * 12)


# =============================================================== CAM 04 feed: Hale walks to Room 9; the lights die
LAMPS = (2.5, 7.0, 11.5, 16.0, 20.5)


def hall_feed(cc, t, lt, Z=8.0, door=0.12, lamps_off=0.0, hale_a=1.0, stamp='04:12:%02d'):
    cam = Cam(horizon=640, F=820, h=2.45, xoff=0.0)
    lamps = []
    for i, z in enumerate(LAMPS):   # far lamps die first
        k = clamp(lamps_off * 5 - (4 - i))
        lamps.append((z, (1 - k) * (0.85 if i != 1 else 0.85 * flicker(t, 3, dead=0.1))))
    corridor(cc, t, cam, lamps=lamps, length=26, end_glow=0.7 * (1 - lamps_off), open_door=(15, 1, door))
    if hale_a > 0:
        X = lerp(-0.2, 0.9, clamp((Z - 8) / 4))
        x, y = cam.p(X, Z)
        hale(cc, x, y, cam.s(Z, 1.7), t * 2, view='back', light=0.8 * (1 - lamps_off * 0.8), rim='#e8f5d0', rim_a=0.4)
    if lamps_off > 0:
        cc.drawRect(FULL, paint('#000000', 0.75 * lamps_off))
    cctv(cc, t, 'CAM 04  HALLWAY', stamp % (int(lt * 3) % 60))


# =============================================================== S3 3.0-5.0 CAM 04: Hale walks straight to Room 9
def s3(c, t, f):
    lt = t - 3.0
    img = offscreen(hall_feed, t, lt, Z=lerp(3.2, 9.5, ease(seg(lt, 0.0, 2.0))), door=0.35)
    c.save(); zoom(c, 1.0 + 0.04 * lt, 540, 830)
    horror.crt(c, t, img)
    c.restore()
    darkness(c, 540, 830, 800, dark=0.45, tint=0.0)
    glitch(c, t, 0.3 * math.exp(-lt * 8), seed=3)
    return 0.15 * math.exp(-lt * 12)


# =============================================================== S4 5.0-6.8 Room 9's door, ajar: something crosses the light
def s4(c, t, f):
    lt = t - 5.0
    c.save(); zoom(c, 1.0 + 0.05 * lt, 640, 900)
    room_door(c, t, num='9', ajar=lerp(0.22, 0.32, ease(seg(lt, 0.5, 1.4))), inner=1.0,
              shadow=seg(lt, 0.6, 1.5) if 0.6 < lt < 1.5 else None, light=0.4)
    c.restore()
    darkness(c, 700, 900, 760, dark=0.5, tint=0.0)
    return 0.12 * math.exp(-lt * 12)


# =============================================================== S5 6.8-8.8 CAM 04: every light goes out
def s5(c, t, f):
    lt = t - 6.8
    off = ease(seg(lt, 0.5, 1.5))
    img = offscreen(hall_feed, t, lt, Z=12.0, door=lerp(0.35, 1.0, ease(seg(lt, 0.0, 0.6))), lamps_off=off,
                    stamp='04:14:%02d')
    c.save(); zoom(c, 1.06 + 0.03 * lt, 600, 760)
    horror.crt(c, t, img)
    c.restore()
    darkness(c, 560, 800, 800, dark=0.45, tint=0.0)
    if lt > 1.6:
        c.drawRect(FULL, paint('#000000', 0.9))
    glitch(c, t, 0.7 * (1.4 < lt < 1.9) + 0.25 * math.exp(-lt * 8), seed=5)
    return 0.0


# =============================================================== S6 8.8-11.4 lights back: only his keys; Room 9 goes dark
def s6(c, t, f):
    lt = t - 8.8
    on = 0.4 + 0.6 * flicker(t, 6, dead=0.4) if lt < 0.5 else 1.0
    room = 1.0 - ease(seg(lt, 1.5, 1.7))
    c.save(); zoom(c, 1.0 + 0.05 * lt, 540, 1100)
    keys_on_carpet(c, t, room_light=room, light=0.75 * on)
    c.restore()
    darkness(c, 540, 1100, 820, dark=0.45)
    return 0.12 * math.exp(-max(0, lt - 1.5) * 12) if lt > 1.5 else 0.0


# =============================================================== S7 11.4-13.6 JUMP SCARE: its face
def s7(c, t, f):
    lt = t - 11.4
    k = seg(lt, 0.1, 0.22)
    if lt < 0.1:
        keys_on_carpet(c, t, room_light=0.0, light=0.75 * flicker(t, 9, dead=0.6))
        return 0.0
    c.drawRect(FULL, paint(mix('#000000', WALL, 0.25)))
    glow(c, 540, 820, 800, '#e8f5d0', 0.3)
    scare_face(c, 540, 860, lerp(0.7, 1.0, ease_out(k)) + 0.02 * lt, t, open_=ease(seg(lt, 0.2, 0.9)), tilt=6)
    darkness(c, 540, 800, 820, dark=0.5, tint=0.0)
    ask_now(c, t, lt - 0.15)
    glitch(c, t, 1.0 * math.exp(-(lt - 0.1) * 2.2), seed=9)
    return 0.75 * math.exp(-(lt - 0.1) * 9)


# =============================================================== S8 13.6-18.4 the vote (5:00 a.m.)
def s8(c, t, f):
    lt = t - 13.6
    wall_clock(c, t, h=5, m=0.0, light=0.4)
    darkness(c, 540, 860, 600, dark=0.7, tint=0.0)
    c.drawRect(FULL, paint('#000000', 0.35))
    vote_card(c, t, lt, "IT TOOK HALE.\nWHAT DO YOU DO?", 'SAVE HALE', 'WAIT FOR DAWN', 6)
    if lt < 1.6:
        ask_now(c, t, 1.0)
    return 0.12 * math.exp(-lt * 10)


# =============================================================== S9 18.4-19.5 rewatch: its light is off now
def s9(c, t, f):
    lt = t - 18.4
    c.save(); zoom(c, 1.1 + 0.35 * ease(seg(lt, 0.0, 1.0)), 540, 760)
    keys_on_carpet(c, t, room_light=0.0, light=0.75)
    c.restore()
    darkness(c, 540, 820, 760, dark=0.45)
    return 0.15 * math.exp(-lt * 10)


# =============================================================== S10 19.5-20.0 loop into Room 9's door, about to burst
def s10(c, t, f):
    lt = t - 19.5
    room9_burst(c, t, 0.0, 0.0)
    glitch(c, t, 0.6 * ease_in(seg(lt, 0.1, 0.5)), seed=12)
    return 0.0


SCENES = [(0.0, 1.4, s1), (1.4, 3.0, s2), (3.0, 5.0, s3), (5.0, 6.8, s4), (6.8, 8.8, s5), (8.8, 11.4, s6),
          (11.4, 13.6, s7), (13.6, 18.4, s8), (18.4, 19.5, s9), (19.5, 20.0, s10)]
