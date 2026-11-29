"""ns02-a — Night Shift Rules, Episode 2 (branch A: viewers voted OPEN IT).
You open the office door: the hall is empty except for Hale's key ring on the carpet, every key but Room 9's.
Room 9's light comes on (rule 2: don't look). Hale's voice from inside: "Help me. It took my keys."
The light dies; the door flies open: its face. Vote: A look inside Room 9 / B don't look.
Plant: the key ring (3.3-6.0 s, again 23.6-25.4 s): key 9 is the one missing (whoever is in Room 9 has its key).
Scene functions take GLOBAL time t. Return value = white flash amount (0..1)."""
import math
import skia
from lib import *
from characters import pov_hand
from horror import (darkness, dust, flicker, corridor, scare_face, glitch, peephole_mask, key_ring, key_ring_gap, room_door,
                    rules_focus, ask_now, vote_card, zoom, RED, FULL)


def peep_hall(c, t):
    cam = Cam(horizon=960, F=1900, h=1.6)
    lamps = [(2, 0.0), (6, 0.0), (8, flicker(t, 41, rate=0.9, dead=0.3)), (14, 0.0), (18, 0.0), (22, 0.0)]
    c.save(); zoom(c, 1.1, 540, 960)
    corridor(c, t, cam, lamps=lamps, length=26, end_glow=1.0)
    c.restore()


# =============================================================== S1 0-1.3 recap: its face at the peephole (frame 1)
def s1(c, t, f):
    lt = t
    c.drawRect(FULL, paint('#000000'))
    peep_hall(c, t)
    pop = ease_out(seg(lt, 0.0, 0.3))
    scare_face(c, 540, 960 + 10 * math.sin(t * 9), lerp(0.62, 1.0, pop) + 0.05 * lt, t, open_=ease(seg(lt, 0.2, 1.0)))
    peephole_mask(c, cy=960)
    glitch(c, t, 0.9 * math.exp(-(lt - 0.3) * 3) if lt > 0.3 else 0.5, seed=1)
    return 0.55 * math.exp(-(lt - 0.3) * 9) if lt > 0.3 else 0.0


# =============================================================== S2 1.3-3.3 the door swings open: empty hall
def s2(c, t, f):
    lt = t - 1.3
    cam = Cam(horizon=900, F=950, h=1.65)
    lamps = [(z, flicker(t, 50 + i, rate=0.8, dead=0.25 + 0.1 * i)) for i, z in enumerate((2, 6, 10, 14, 18, 22))]
    c.save()
    zoom(c, 1.0 + 0.05 * lt, 540, 930)
    corridor(c, t, cam, dolly=0.15 * lt, lamps=lamps, length=26, end_glow=1.0)
    c.restore()
    # office wall around the doorway
    x0, x1, y0, y1 = 170, 910, 160, 1700
    wall = skia.Path(); wall.addRect(FULL); wall.addRect(skia.Rect(x0, y0, x1, y1)); wall.setFillType(skia.PathFillType.kEvenOdd)
    c.drawPath(wall, paint('#0b0a09'))
    c.drawRect(skia.Rect(x0 - 40, y0 - 40, x1 + 40, y0), paint('#1a140f'))
    c.drawRect(skia.Rect(x0 - 40, y0, x0, y1), paint('#1a140f')); c.drawRect(skia.Rect(x1, y0, x1 + 40, y1), paint('#1a140f'))
    # the door swinging toward you on its left hinge
    a = ease_out(seg(lt, 0.0, 0.8)) * 82
    ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
    fx = x0 + (x1 - x0) * ca
    grow = 260 * sa
    door = skia.Path()
    door.moveTo(x0, y0); door.lineTo(fx, y0 - grow); door.lineTo(fx, y1 + grow); door.lineTo(x0, y1); door.close()
    if fx > x0 + 4:
        c.drawPath(door, paint(mix('#000000', '#4a2f1b', 0.35 * (1 - 0.6 * sa))))
        c.drawPath(door, paint('#000000', 0.5, stroke=6))
        hx = lerp(x0, fx, 0.88)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(hx - 18 * ca - 6, 980, hx + 18 * ca + 6, 1060), 8, 8), paint('#6a5c44'))
    # chain hanging loose from the frame
    c.drawLine(x1 + 10, 560, x1 - 30, 700 + 20 * math.sin(t * 6), paint('#8a8478', 0.8, stroke=6))
    darkness(c, 540, 980, 760, dark=0.45)
    sx, sy = shake(lt, 8 * math.exp(-lt * 5))
    return 0.25 * math.exp(-lt * 10)


# =============================================================== S3 3.3-6.0 Hale's keys on the carpet (PLANT)
def carpet(c, t):
    c.drawRect(FULL, paint('#2a0f10'))
    r = rng_for(321)
    for k in range(26):   # diamond weave
        y = k * 80
        for j in range(14):
            x = j * 90 + (k % 2) * 45
            d = skia.Path(); d.moveTo(x, y - 30); d.lineTo(x + 30, y); d.lineTo(x, y + 30); d.lineTo(x - 30, y); d.close()
            c.drawPath(d, paint('#4a1c16', 0.6 + 0.3 * r.random()))


def s3(c, t, f):
    lt = t - 3.3
    c.save()
    k = ease(seg(lt, 1.4, 2.4))
    z = lerp(1.0, 2.1, k) + 0.03 * lt
    gx, gy = key_ring_gap(540, 640, 1.6)
    zoom(c, z, lerp(540, gx, k), lerp(900, gy, k))
    c.translate(0, 30 * (1 - ease_out(seg(lt, 0, 0.4))))
    carpet(c, t)
    key_ring(c, 540, 640, 1.6, t, light=1.0, missing=9)
    c.restore()
    lx = lerp(540, gx, k) + 20 * math.sin(t * 2)
    ly = lerp(860, gy, k)
    darkness(c, lx, ly, 620, dark=0.93)
    dust(c, t, lx, ly, 500, seed=33, a=0.35)
    pov_hand(c, 860, 1640, 1.0, t, ang=-30)
    return 0.25 * math.exp(-lt * 12)


# =============================================================== S4 6.0-8.0 Room 9's light comes on
def hall_room9(c, t, lt, dolly=0.0, on=1.0, lamps_on=0.0):
    cam = Cam(horizon=900, F=950, h=1.65)
    lamps = [(z, lamps_on * flicker(t, 60 + i, rate=1.1, dead=0.5)) for i, z in enumerate((2, 6, 10, 14, 18, 22))]
    corridor(c, t, cam, dolly=dolly, lamps=lamps, length=26, end_glow=0.8, open_door=(15, 1, 0.22 * on))
    if on > 0:   # Room 9's light spilling out across the carpet and the opposite wall
        z = 15.5 - dolly
        dx, dy = cam.p(1.6, z, 1.05)
        fx, fy = cam.p(0.6, z, 0)
        glow(c, dx, dy, cam.s(z, 2.6), '#ffcf7a', 0.75 * on)
        glow(c, fx, fy, cam.s(z, 1.6), '#ffcf7a', 0.4 * on)
        wx, wy = cam.p(-1.6, z + 0.6, 1.2)
        glow(c, wx, wy, cam.s(z, 1.3), '#ffcf7a', 0.2 * on)
        p_ = skia.Path(); a1 = cam.p(1.6, z - 0.45, 0); a2 = cam.p(1.6, z + 0.45, 0); a3 = cam.p(-0.4, z + 1.4, 0); a4 = cam.p(-0.2, z - 1.2, 0)
        p_.moveTo(*a1); p_.lineTo(*a2); p_.lineTo(*a3); p_.lineTo(*a4); p_.close()
        c.drawPath(p_, paint('#ffcf7a', 0.28 * on, blur=8))


def s4(c, t, f):
    lt = t - 6.0
    on = 0.0 if lt < 0.55 else (flicker(t, 71, rate=2.0, dead=0.5) if lt < 0.9 else 1.0)
    c.save(); zoom(c, 1.0 + 0.05 * lt, 640, 900)
    hall_room9(c, t, lt, dolly=0.0, on=on, lamps_on=0.35)
    c.restore()
    darkness(c, 700, 900, 800, dark=0.5 * (1 - on) + 0.25)
    glitch(c, t, 0.4 * math.exp(-(lt - 0.6) * 6) if lt > 0.6 else 0, seed=4)
    return 0.15 * math.exp(-(lt - 0.6) * 10) if lt > 0.6 else 0.12 * math.exp(-lt * 10)


# =============================================================== S5 8.0-10.2 rule 2
def s5(c, t, f):
    lt = t - 8.0
    rules_focus(c, t, lt, rule_rows=(3, 4))
    return 0.2 * math.exp(-lt * 12)


# =============================================================== S6 10.2-13.4 walking toward Room 9
def s6(c, t, f):
    lt = t - 10.2
    bob = 10 * math.sin(lt * 7)
    c.save()
    c.translate(0, bob)
    zoom(c, 1.0, 540, 900)
    hall_room9(c, t, lt, dolly=1.0 + 2.1 * ease(seg(lt, 0, 3.2)), on=1.0, lamps_on=0.0)
    c.restore()
    darkness(c, 660, 900, 700, dark=0.5)
    pov_hand(c, 700, 1380 + bob, 1.0, t, ang=-18)
    glitch(c, t, 0.12 * (math.sin(lt * 9) > 0.93), seed=6)
    return 0.15 * math.exp(-lt * 12)


# =============================================================== S7 13.4-16.4 Room 9's door; the light goes out
def s7(c, t, f):
    lt = t - 13.4
    inner = 1.0 if lt < 1.9 else (flicker(t, 77, rate=2.5, dead=0.6) if lt < 2.1 else 0.0)
    c.save()
    zoom(c, 1.0 + 0.04 * lt, 540, 800)
    sh = None if lt < 0.6 or lt > 1.6 else ease(seg(lt, 0.6, 1.6))
    room_door(c, t, '9', ajar=0.32, inner=inner, shadow=sh, light=0.3)
    c.restore()
    darkness(c, 560 + 20 * math.sin(t * 1.7), 640, 560, dark=0.55 + 0.35 * (inner < 0.5))
    return 0.0


# =============================================================== S8 16.4-18.6 JUMP SCARE
def s8(c, t, f):
    lt = t - 16.4
    c.drawRect(FULL, paint('#000000'))
    if lt < 0.08:
        room_door(c, t, '9', ajar=0.32, inner=0.0, light=0.25)
        darkness(c, 560, 640, 560, dark=0.9)
    else:
        k = ease_out(seg(lt, 0.08, 0.22))
        sx, sy = shake(lt, 16 * math.exp(-lt * 4))
        c.save(); c.translate(sx, sy)
        c.drawRect(FULL, paint('#050302'))
        glow(c, 540, 820, 820, '#ffcf7a', 0.22)                    # dim lamp light behind it
        for x_ in (60, 1020):                                        # the doorframe flying wide
            c.drawRect(skia.Rect(x_ - 70, -100, x_ + 70, H + 100), paint('#1a120c'))
        scare_face(c, 540, 980, lerp(0.75, 1.1, k) + 0.04 * lt, t, open_=ease(seg(lt, 0.25, 1.2)), tilt=8)
        c.restore()
        darkness(c, 540, 1000, 760, dark=0.75, tint=0.0)
        ask_now(c, t, lt - 0.1)
    glitch(c, t, 1.0 * math.exp(-(lt - 0.08) * 2.2) if lt > 0.08 else 0, seed=8)
    return 0.75 * math.exp(-(lt - 0.08) * 9) if lt > 0.08 else 0.0


# =============================================================== S9 18.6-23.6 the vote
def s9(c, t, f):
    lt = t - 18.6
    room_door(c, t, '9', ajar=0.0, inner=0.0, light=0.3, shake_amt=0.3 * math.exp(-lt * 3))
    darkness(c, 540, 560, 520, dark=0.92)
    vote_card(c, t, lt, 'DO YOU LOOK INSIDE ROOM 9?', 'LOOK INSIDE', "DON'T LOOK", 3)
    if lt < 1.6:
        ask_now(c, t, 1.0)
    return 0.12 * math.exp(-lt * 10)


# =============================================================== S10 23.6-25.4 rewatch prompt: the keys again
def s10(c, t, f):
    lt = t - 23.6
    c.save()
    gx, gy = key_ring_gap(540, 640, 1.6)
    zoom(c, 1.7 + 0.05 * lt, gx, gy)
    carpet(c, t)
    key_ring(c, 540, 640, 1.6, t, light=1.0, missing=9)
    c.restore()
    darkness(c, gx + 20 * math.sin(t * 2), gy, 620, dark=0.93)
    return 0.15 * math.exp(-lt * 10)


# =============================================================== S11 25.4-26.0 loop into the peephole
def s11(c, t, f):
    lt = t - 25.4
    c.drawRect(FULL, paint('#000000'))
    peep_hall(c, t)
    peephole_mask(c, cy=960)
    glitch(c, t, 0.5 * ease_in(seg(lt, 0.2, 0.6)), seed=11)
    return 0.0


SCENES = [(0.0, 1.3, s1), (1.3, 3.3, s2), (3.3, 6.0, s3), (6.0, 8.0, s4), (8.0, 10.2, s5), (10.2, 13.4, s6),
          (13.4, 16.4, s7), (16.4, 18.6, s8), (18.6, 23.6, s9), (23.6, 25.4, s10), (25.4, 26.0, s11)]
