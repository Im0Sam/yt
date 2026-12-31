"""Table Four, Ep 2 (A: TELL HER): Jess storms in, Jade says she's Marco's cousin and holds up the ring, Jess turns on Priya. 2D layer over the Blender frames
(build/frames/f_####.png from scene3d.py via tools/render3d.py). Captions, hook, badge, the 'A OR B? COMMENT NOW' banner,
the vote card, the clue rewatch (Jade's phone on table four: M + heart, 5:14 PM, JUST SAY YOU'RE MY COUSIN.) and the loop. Scene functions take GLOBAL time t."""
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


def cut(at, k=0.12, hits=()):
    def s(c, t, f):
        F3.draw(c, EP, t)
        fl = k * math.exp(-(t - at) * 8)
        for h in hits:
            if t > h:
                fl += 0.12 * math.exp(-(t - h) * 12)
        return fl
    return s


def peak(c, t, f):
    lt = t - 11.4
    F3.draw(c, EP, t)
    if lt > 0.15:
        ask_now(c, t, lt - 0.15, text='A OR B? COMMENT NOW')
    return 0.3 * math.exp(-(t - 11.5) * 8) if t > 11.5 else 0.0


def vote(c, t, f):
    lt = t - 13.6
    c.save(); zoom(c, 1.06 + 0.01 * lt, 540, 900)
    F3.draw(c, EP, 12.6, blur=10)          # Priya looking into the lens, softly blurred
    c.restore()
    c.drawRect(skia.Rect(-400, -400, W + 400, H + 400), paint('#000000', 0.45))
    F3.vote_card(c, t, lt, "JESS WANTS AN APOLOGY.\nWHAT WOULD YOU DO?", [('A', 'SAY SORRY', '#1f4f6b'), ('B', 'SHOW THE TEXT', '#7a1010')],
                 footer='FOLLOW SO YOU SEE EP 3')
    if lt < 1.6:
        ask_now(c, t, 1.0, text='A OR B? COMMENT NOW')
    return 0.1 * math.exp(-lt * 10)


def note(c, t, f):
    lt = t - 18.4
    c.save(); zoom(c, 1.0 + 0.18 * ease(seg(lt, 0.0, 0.45)), 540, 900)    # push in on Jade's phone
    F3.draw(c, EP, 18.4)
    c.restore()
    return 0.1 * math.exp(-lt * 12)


def loop(c, t, f):
    F3.draw(c, EP, (t - 19.5) * 0.5)      # back to Priya walking at the camera with the tray
    glitch(c, t, 0.4 * ease_in(seg(t, 19.75, 20.0)), seed=21)
    return 0.0


SCENES = [(0.0, 1.5, hook_shot), (1.5, 3.2, cut(1.5)), (3.2, 4.8, cut(3.2, hits=(3.25,))), (4.8, 6.4, cut(4.8, hits=(4.95,))),
          (6.4, 8.1, cut(6.4)), (8.1, 9.95, cut(8.1, hits=(8.25,))), (9.95, 11.4, cut(9.95, 0.06, hits=(10.1,))), (11.4, 13.6, peak),
          (13.6, 18.4, vote), (18.4, 19.5, note), (19.5, 20.0, loop)]
