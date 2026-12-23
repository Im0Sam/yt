"""Answer Key, Ep 4 (tie-break A: TELL THE TRUTH) - FINAL VOTE: Zara hands Marsh Jules's own answer key, Jules is expelled, begs her
to take the blame and admits he pushed her so she'd be the one caught. 2D layer over the Blender frames. Clue: Jules's sticky note
on the folder (IF I FAIL, DAD CUTS ME OFF. - J).
Scene functions take GLOBAL time t; return = flash."""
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


def confess(c, t, f):
    k = 0.025 * math.exp(-(t - 1.7) * 7) if t > 1.7 else 0.0       # the slap on the desk
    c.save(); zoom(c, 1.0 + k, 540, 900); F3.draw(c, EP, t); c.restore()
    return 0.12 * math.exp(-(t - 1.5) * 8)


def raise_(c, t, f):
    k = 0.03 * math.exp(-(t - 3.55) * 7) if t > 3.55 else 0.0
    c.save(); zoom(c, 1.0 + k, 540, 800); F3.draw(c, EP, t); c.restore()
    return 0.12 * math.exp(-(t - 3.2) * 8)


def smirk(c, t, f):
    k = 0.03 * math.exp(-(t - 8.05) * 7) if t > 8.05 else 0.0
    c.save(); zoom(c, 1.0 + k + 0.012 * seg(t, 7.9, 9.4), 540, 700); F3.draw(c, EP, t); c.restore()
    return 0.12 * math.exp(-(t - 7.9) * 8)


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
    F3.vote_card(c, t, lt, "YOUR BEST FRIEND USED YOU.\nWHAT WOULD YOU DO?", [('A', 'SAVE YOURSELF', '#1f6b3a'), ('B', 'SAVE JULES', '#1f4f7a')],
                 footer='FINAL VOTE · FOLLOW FOR THE ENDING')
    if lt < 1.6:
        ask_now(c, t, 1.0, text='A OR B? COMMENT NOW')
    return 0.1 * math.exp(-lt * 10)


def note(c, t, f):
    lt = t - 18.4
    c.save(); zoom(c, 1.0 + 0.03 * ease(seg(lt, 0.0, 0.45)), 540, 900)    # push in on the note
    F3.draw(c, EP, 18.4)
    c.restore()
    return 0.1 * math.exp(-lt * 12)


def loop(c, t, f):
    F3.draw(c, EP, (t - 19.5) * 0.5)      # back to Zara walking in with the folder
    glitch(c, t, 0.4 * ease_in(seg(t, 19.75, 20.0)), seed=23)
    return 0.0


SCENES = [(0.0, 1.5, hook_shot), (1.5, 3.2, confess), (3.2, 4.8, raise_), (4.8, 6.4, cut(4.8)), (6.4, 7.9, cut(6.4)),
          (7.9, 9.4, smirk), (9.4, 11.4, cut(9.4, 0.06)), (11.4, 13.6, peak), (13.6, 18.4, vote), (18.4, 19.5, note),
          (19.5, 20.0, loop)]
