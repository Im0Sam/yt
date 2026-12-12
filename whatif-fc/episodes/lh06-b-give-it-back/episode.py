"""Last $100, Ep 6 (B: give it back, tie-break) — the finale vote. 2D layer over the Blender frames (build/frames/f_####.png
from scene3d.py via tools/render3d.py). Captions, hook, badge, the 'A OR B? COMMENT NOW' banner, the vote card and the loop.
Scene functions take GLOBAL time t; return = flash."""
import math
import skia
from lib import *
import horror
from horror import glitch, zoom, ask_now
import frames3d as F3

EP = F3.here(__file__)


def shot(c, t, f):
    F3.draw(c, EP, t)
    return 0.0


def hook_shot(c, t, f):
    F3.draw(c, EP, t)
    return 0.35 * math.exp(-(t - 0.25) * 9) if t > 0.25 else 0.0


def snatch(c, t, f):
    F3.draw(c, EP, t)
    return 0.15 * math.exp(-(t - 3.95) * 12) if t > 3.95 else 0.0     # the snatch


def night(c, t, f):
    F3.draw(c, EP, t)
    return 0.12 * math.exp(-(t - 7.4) * 8)


def peak(c, t, f):
    lt = t - 11.4
    F3.draw(c, EP, t)
    if lt > 0.15:
        ask_now(c, t, lt - 0.15, text='A OR B? COMMENT NOW')
    return 0.3 * math.exp(-(t - 11.5) * 8) if t > 11.5 else 0.0


def vote(c, t, f):
    lt = t - 13.6
    c.save(); zoom(c, 1.06 + 0.01 * lt, 540, 900)
    F3.draw(c, EP, 11.0, blur=10)          # Jay holding out his hand under the neon, softly blurred
    c.restore()
    c.drawRect(skia.Rect(-400, -400, W + 400, H + 400), paint('#000000', 0.45))
    F3.vote_card(c, t, lt, "JAY SAYS SORRY.\nWHAT WOULD YOU DO?", [('A', 'FORGIVE HIM', '#1f6b3a'), ('B', 'WALK AWAY', '#7a1010')],
                 footer='YOU DECIDE THE ENDING')
    if lt < 1.6:
        ask_now(c, t, 1.0, text='A OR B? COMMENT NOW')
    return 0.1 * math.exp(-lt * 10)


def note(c, t, f):
    lt = t - 18.4
    c.save(); zoom(c, 1.0 + 0.15 * ease(seg(lt, 0.0, 0.45)), 540, 1000)   # push in on the ELI tag + sticky note
    F3.draw(c, EP, 18.4)
    c.restore()
    return 0.1 * math.exp(-lt * 12)


def loop(c, t, f):
    F3.draw(c, EP, (t - 19.5) * 0.5)      # back to the door swinging open on Trent
    glitch(c, t, 0.4 * ease_in(seg(t, 19.75, 20.0)), seed=16)
    return 0.0


SCENES = [(0.0, 1.5, hook_shot), (1.5, 3.0, shot), (3.0, 4.5, snatch), (4.5, 7.4, shot), (7.4, 8.9, night), (8.9, 11.4, shot),
          (11.4, 13.6, peak), (13.6, 18.4, vote), (18.4, 19.5, note), (19.5, 20.0, loop)]
