"""Answer Key, Ep 2 (tie-break B: TAKE A PHOTO): Zara cheats, aces the final, and Owen gets fired for the leak. 2D layer over the
Blender frames. Clue: the results screen (JULES also 50/50). Scene functions take GLOBAL time t; return = flash."""
import math
import skia
from lib import *
import horror
from horror import glitch, zoom, ask_now
import frames3d as F3

EP = F3.here(__file__)


def hook_shot(c, t, f):
    F3.draw(c, EP, t)
    return 0.35 * math.exp(-(t - 0.25) * 9) if t > 0.25 else 0.0


def cut(at, k=0.12):
    def s(c, t, f):
        F3.draw(c, EP, t)
        return k * math.exp(-(t - at) * 8)
    return s


def photo(c, t, f):
    F3.draw(c, EP, t)
    fl = 0.12 * math.exp(-(t - 1.5) * 8)
    if t > 2.3:
        fl += 0.75 * math.exp(-(t - 2.3) * 11)       # the camera flash
    return fl


def fired(c, t, f):
    k = 0.03 * math.exp(-(t - 6.5) * 7) if t > 6.5 else 0.0
    c.save(); zoom(c, 1.0 + k, 540, 800); F3.draw(c, EP, t); c.restore()
    return 0.12 * math.exp(-(t - 6.3) * 8)


def peak(c, t, f):
    lt = t - 11.4
    F3.draw(c, EP, t)
    if lt > 0.15:
        ask_now(c, t, lt - 0.15, text='A OR B? COMMENT NOW')
    return 0.3 * math.exp(-(t - 11.5) * 8) if t > 11.5 else 0.0


def vote(c, t, f):
    lt = t - 13.6
    c.save(); zoom(c, 1.06 + 0.01 * lt, 540, 900)
    F3.draw(c, EP, 12.6, blur=10)          # Zara looking into the lens, softly blurred
    c.restore()
    c.drawRect(skia.Rect(-400, -400, W + 400, H + 400), paint('#000000', 0.45))
    F3.vote_card(c, t, lt, "OWEN GOT FIRED FOR IT.\nWHAT WOULD YOU DO?", [('A', 'CONFESS', '#1f6b3a'), ('B', 'STAY QUIET', '#7a1010')],
                 footer='FOLLOW SO YOU SEE EP 3')
    if lt < 1.6:
        ask_now(c, t, 1.0, text='A OR B? COMMENT NOW')
    return 0.1 * math.exp(-lt * 10)


def note(c, t, f):
    lt = t - 18.4
    c.save(); zoom(c, 1.0 + 0.22 * ease(seg(lt, 0.0, 0.45)), 540, 620)    # push in on ZARA 50/50, JULES 50/50
    F3.draw(c, EP, 18.4)
    c.restore()
    return 0.1 * math.exp(-lt * 12)


def loop(c, t, f):
    F3.draw(c, EP, (t - 19.5) * 0.5)      # back to Zara walking down the aisle with the 100% paper
    glitch(c, t, 0.4 * ease_in(seg(t, 19.75, 20.0)), seed=21)
    return 0.0


SCENES = [(0.0, 1.5, hook_shot), (1.5, 3.0, photo), (3.0, 4.7, cut(3.0)), (4.7, 6.3, cut(4.7)), (6.3, 7.9, fired),
          (7.9, 9.4, cut(7.9, 0.06)), (9.4, 11.4, cut(9.4, 0.06)), (11.4, 13.6, peak), (13.6, 18.4, vote), (18.4, 19.5, note),
          (19.5, 20.0, loop)]
