"""Last $100, Ep 4 (A: tell her, tie-break) — 2D layer over the Blender frames (build/frames/f_####.png from scene3d.py via tools/render3d.py).
Captions, hook, badge, the 'A OR B? COMMENT NOW' banner, the two-option vote card and the loop are drawn here.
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
    hit = t > 0.25
    return 0.35 * math.exp(-(t - 0.25) * 9) if hit else 0.0


def diner_cut(c, t, f):
    F3.draw(c, EP, t)
    return 0.25 * math.exp(-(t - 7.4) * 10)     # morning light flash on the cut from the night dorm


def peak(c, t, f):
    lt = t - 11.4
    F3.draw(c, EP, t)
    if lt > 0.15:
        ask_now(c, t, lt - 0.15, text='A OR B? COMMENT NOW')
    return 0.3 * math.exp(-(t - 11.5) * 8) if t > 11.5 else 0.0


def vote(c, t, f):
    lt = t - 13.6
    c.save(); zoom(c, 1.06 + 0.01 * lt, 540, 900)
    F3.draw(c, EP, 10.9, blur=10)         # Trent filming from the booth, softly blurred
    c.restore()
    c.drawRect(skia.Rect(-400, -400, W + 400, H + 400), paint('#000000', 0.45))
    F3.vote_card(c, t, lt, "HIS FIRST TABLE IS TRENT.\nWHAT DOES HE DO?", [('A', 'SERVE HIM', '#1f6b3a'), ('B', 'WALK OUT', '#7a1010')],
                 footer='FOLLOW SO YOU SEE EP 5')
    if lt < 1.6:
        ask_now(c, t, 1.0, text='A OR B? COMMENT NOW')
    return 0.1 * math.exp(-lt * 10)


def note(c, t, f):
    lt = t - 18.4
    c.save(); zoom(c, 1.0 + 0.2 * ease(seg(lt, 0.0, 0.45)), 540, 760)   # push in on the name tags (JAY - LINE COOK)
    F3.draw(c, EP, 18.4)
    c.restore()
    return 0.1 * math.exp(-lt * 12)


def loop(c, t, f):
    F3.draw(c, EP, (t - 19.5) * 0.5)      # back to the dorm, Eli over the phone, about to look up
    glitch(c, t, 0.4 * ease_in(seg(t, 19.75, 20.0)), seed=14)
    return 0.0


SCENES = [(0.0, 1.5, hook_shot), (1.5, 7.4, shot), (7.4, 11.4, diner_cut), (11.4, 13.6, peak), (13.6, 18.4, vote),
          (18.4, 19.5, note), (19.5, 20.0, loop)]
