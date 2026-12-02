"""ns05-a — Night Shift Rules, Episode 5 (branch A: viewers voted OPEN THE DOOR on ns04-b).
You open the office door. Mr. Hale stands in the hallway light and throws a long shadow across the office floor; he
steps in and locks the door behind him. "It wears my face. Keep the lights on till six." The ceiling light pops and
dies. Your flashlight finds Hale by the door (his shadow on the wall behind him). A voice right behind you, in Hale's
voice: "That's not me." A second Hale, right beside you, throws no shadow. Jump scare: its face, "Which one?"
Vote: A the one by the door / B the one behind you. Clue: the shadow on the wall (6.8-9.0 s, 18.4-19.5 s).
Growth format v2 (20 s) with a figure-in-motion opener instead of the face (2026-12-02 data note).
Scene functions take GLOBAL time t; return = flash."""
import math
import skia
from lib import *
import horror
from characters import hale
from horror import (darkness, flicker, scare_face, glitch, ask_now, vote_card, zoom, deadbolt, doorway, ceiling_tube,
                    office_dark, RED, FULL, WALL)

horror.CRT_FULL = True
horror.DARK_SCALE = 0.8

DOOR_HALE = dict(x=300, y=1460, h=820, shadow=True, sx=95, sy=-50)
NEAR_HALE = dict(x=860, y=1900, h=1500, shadow=False, light=0.8)


# =============================================================== S1 0-1.4 the door swings open: Hale, and his shadow
def s1(c, t, f):
    lt = t
    op = ease_out(seg(lt, 0.2, 0.55))
    sx, sy = shake(lt, 10 * (lt < 0.3) + 14 * math.exp(-max(0, lt - 0.3) * 5) * (lt > 0.3))
    c.save(); c.translate(sx, sy); zoom(c, 1.06 + 0.04 * lt, 540, 1000)
    doorway(c, t, open_=op, who='hale', near=0.0, shadow=1.0, light=0.42, inside='hall')
    c.restore()
    darkness(c, 540, 1100, 900, dark=0.35, tint=0.0)
    glitch(c, t, 0.7 * math.exp(-(lt - 0.3) * 4) if lt > 0.3 else 0.2, seed=1)
    return 0.5 * math.exp(-(lt - 0.3) * 9) if lt > 0.3 else 0.0


# =============================================================== S2 1.4-2.4 he steps in toward you
def s2(c, t, f):
    lt = t - 1.4
    c.save(); zoom(c, 1.1 + 0.08 * lt, 540, 900)
    doorway(c, t, open_=1.0, who='hale', near=ease(seg(lt, 0.0, 1.0)) * 0.8, shadow=1.0, light=0.5, inside='hall')
    c.restore()
    darkness(c, 540, 1000, 900, dark=0.35, tint=0.0)
    return 0.2 * math.exp(-lt * 12)


# =============================================================== S3 2.4-3.4 the deadbolt: locked behind him
def s3(c, t, f):
    lt = t - 2.4
    c.save(); zoom(c, 1.0 + 0.04 * lt, 540, 900)
    deadbolt(c, t, turn=1.0 - ease(seg(lt, 0.15, 0.5)), light=0.6)
    c.restore()
    darkness(c, 540, 900, 560, dark=0.7)
    return 0.15 * math.exp(-max(0, lt - 0.45) * 12) if lt > 0.45 else 0.0


# =============================================================== S4 3.4-5.4 Hale, close: "It wears my face."
def s4(c, t, f):
    lt = t - 3.4
    c.drawRect(FULL, paint(mix('#000000', WALL, 0.45)))
    for k in range(18):
        c.drawLine(k * 70 + 20, -400, k * 70 + 20, H + 400, paint('#000000', 0.08, stroke=10))
    glow(c, 860, 1300, 700, '#ffd9a0', 0.35)           # desk lamp off to the right
    glow(c, 540, 200, 700, '#e8f5d0', 0.35 * (0.8 + 0.2 * flicker(t, 4, dead=0.2)))
    c.save(); zoom(c, 1.0 + 0.03 * lt, 540, 800)
    hale(c, 520, 2620, 2200, t, view='front', light=0.85, rim='#e8f5d0', rim_a=0.5)
    r = rng_for(int(t * 6))
    for k in range(5):   # rain drips off his hair and shoulders
        x = 330 + r.random() * 400
        y0 = 560 + ((t * 600 + k * 170) % 700)
        c.drawLine(x, y0, x, y0 + 26, paint('#cfe3ff', 0.5, stroke=4))
    c.restore()
    darkness(c, 540, 800, 820, dark=0.45, tint=0.0)
    return 0.12 * math.exp(-lt * 12)


# =============================================================== S5 5.4-6.8 the ceiling light pops and dies
def s5(c, t, f):
    lt = t - 5.4
    dying = lt < 0.6
    on = (0.5 + 0.5 * flicker(t, 8, rate=2.0, dead=0.5)) if dying else 0.0
    sp = math.exp(-(lt - 0.6) * 5) if lt >= 0.6 else 0.0
    c.save(); zoom(c, 1.05 + 0.03 * lt, 540, 860)
    sx, sy = shake(lt, 10 * sp)
    c.translate(sx, sy)
    ceiling_tube(c, t, on=on, spark=sp)
    c.restore()
    if lt > 0.75:
        c.drawRect(FULL, paint('#000000', 0.55 * ease(seg(lt, 0.75, 1.3))))
    glitch(c, t, 0.5 * sp, seed=5)
    return 0.6 * sp


# =============================================================== S6 6.8-9.0 your light finds Hale by the door (shadow!)
def s6(c, t, f):
    lt = t - 6.8
    bx = lerp(820, 330, ease(seg(lt, 0.0, 0.8)))
    by = lerp(1000, 1060, ease(seg(lt, 0.0, 0.8)))
    c.save(); zoom(c, 1.0 + 0.05 * lt, 400, 1000)
    office_dark(c, t, beam_x=bx, beam_y=by, beam_r=440, figs=[DOOR_HALE])
    c.restore()
    return 0.1 * math.exp(-lt * 12)


# =============================================================== S7 9.0-11.4 "That's not me." Hale, right behind you
def s7(c, t, f):
    lt = t - 9.0
    whip = ease(seg(lt, 0.6, 1.0))
    bx = lerp(330, 820, whip)
    by = lerp(1060, 1050, whip)
    c.save()
    zoom(c, 1.0 + 0.04 * lt, 540, 1000)
    sx, sy = shake(lt, 10 * (0.6 < lt < 1.1))
    c.translate(sx, sy)
    office_dark(c, t, beam_x=bx, beam_y=by, beam_r=480, figs=[DOOR_HALE, NEAR_HALE])
    c.restore()
    glitch(c, t, 0.25 * math.exp(-max(0, lt - 0.6) * 6) if lt > 0.6 else 0.0, seed=7)
    return 0.15 * math.exp(-max(0, lt - 0.7) * 10) if lt > 0.7 else 0.0


# =============================================================== S8 11.4-13.6 JUMP SCARE: its face between them
def s8(c, t, f):
    lt = t - 11.4
    k = seg(lt, 0.1, 0.22)
    if lt < 0.1:
        office_dark(c, t, beam_x=540, beam_y=1000, beam_r=200 * flicker(t, 9, dead=0.6) + 1, figs=[DOOR_HALE, NEAR_HALE])
        return 0.0
    c.drawRect(FULL, paint(mix('#000000', WALL, 0.25)))
    glow(c, 540, 820, 800, '#fff4d8', 0.35)
    scare_face(c, 540, 860, lerp(0.7, 1.0, ease_out(k)) + 0.02 * lt, t, open_=ease(seg(lt, 0.2, 0.9)), tilt=-7)
    darkness(c, 540, 800, 820, dark=0.5, tint=0.0)
    ask_now(c, t, lt - 0.15)
    glitch(c, t, 1.0 * math.exp(-(lt - 0.1) * 2.2), seed=9)
    return 0.75 * math.exp(-(lt - 0.1) * 9)


# =============================================================== S9 13.6-18.4 the vote
def s9(c, t, f):
    lt = t - 13.6
    office_dark(c, t, beam_x=560, beam_y=1050, beam_r=760, figs=[DOOR_HALE, NEAR_HALE], light=0.6)
    c.drawRect(FULL, paint('#000000', 0.35))
    vote_card(c, t, lt, "TWO HALES.\nWHICH ONE IS REAL?", 'BY THE DOOR', 'BEHIND YOU', 6)
    if lt < 1.6:
        ask_now(c, t, 1.0)
    return 0.12 * math.exp(-lt * 10)


# =============================================================== S10 18.4-19.5 rewatch: watch the wall
def s10(c, t, f):
    lt = t - 18.4
    c.save(); zoom(c, 1.2 + 0.35 * ease(seg(lt, 0.0, 1.0)), 380, 900)
    office_dark(c, t, beam_x=360, beam_y=960, beam_r=460, figs=[DOOR_HALE, NEAR_HALE])
    c.restore()
    return 0.15 * math.exp(-lt * 10)


# =============================================================== S11 19.5-20.0 loop into the closed door
def s11(c, t, f):
    lt = t - 19.5
    sx, sy = shake(lt, 8 * ease_in(seg(lt, 0.0, 0.5)))
    c.save(); c.translate(sx, sy); zoom(c, 1.06, 540, 1000)
    doorway(c, t, open_=0.0, who='hale', shadow=1.0, light=0.42, inside='hall')
    c.restore()
    darkness(c, 540, 1100, 900, dark=0.35, tint=0.0)
    glitch(c, t, 0.5 * ease_in(seg(lt, 0.1, 0.5)), seed=12)
    return 0.0


SCENES = [(0.0, 1.4, s1), (1.4, 2.4, s2), (2.4, 3.4, s3), (3.4, 5.4, s4), (5.4, 6.8, s5), (6.8, 9.0, s6),
          (9.0, 11.4, s7), (11.4, 13.6, s8), (13.6, 18.4, s9), (18.4, 19.5, s10), (19.5, 20.0, s11)]
