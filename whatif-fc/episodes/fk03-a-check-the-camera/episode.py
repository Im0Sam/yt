"""Finders Keepers, Ep 3A (A: CHECK THE CAMERA): the playback clears Nia and Chloe begs her not to share it. 2D layer over the Blender frames (build/frames/f_####.png
from scene3d.py via tools/render3d.py). Captions, hook, badge, the 'A OR B? COMMENT NOW' banner, the vote card, the clue
rewatch (the ceiling camera) and the loop. Scene functions take GLOBAL time t; return = flash."""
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


def cut(at, k=0.12):
    def s(c, t, f):
        F3.draw(c, EP, t)
        return k * math.exp(-(t - at) * 8)
    return s


def playback(c, t, f):
    """CCTV playback of CAM 3 on the office monitor, full screen: desaturated, scanlines, PLAYBACK + running timecode,
    ZOOM 4X on the second half (the fifth note falls out of Chloe's wallet)."""
    F3.draw(c, EP, t)
    p = skia.Paint(); p.setBlendMode(skia.BlendMode.kSaturation); p.setColor(col('#808080')); p.setAlphaf(0.5)
    c.drawRect(skia.Rect(0, 0, W, H), p)
    for y in range(0, H, 6):
        c.drawLine(0, y, W, y, paint('#000000', 0.08, stroke=2, cap=False))
    fnt = skia.Font(horror.FONT, 60)
    c.drawString('PLAYBACK', 112, 321, fnt, paint('#f0f0f0', 0.92))
    if int(t * 2) % 2 == 0:
        path = skia.Path(); path.moveTo(70, 282); path.lineTo(98, 300); path.lineTo(70, 318); path.close()
        c.drawPath(path, paint('#ff2b2b'))
    sec = 7 + int((t - 4.9) * 1.0)
    lab = f'CAM 3 · 14:14:{sec:02d}'
    c.drawString(lab, W - 70 - fnt.measureText(lab), 321, fnt, paint('#f0f0f0', 0.9))
    if t >= 5.9:
        z = 'ZOOM 4X'
        c.drawString(z, W - 70 - fnt.measureText(z), 391, fnt, paint('#ffcc33', 0.95))
    for (x, y, dx, dy) in ((40, 240, 1, 1), (W - 40, 240, -1, 1), (40, 1180, 1, -1), (W - 40, 1180, -1, -1)):
        c.drawLine(x, y, x + 70 * dx, y, paint('#f0f0f0', 0.7, stroke=5))
        c.drawLine(x, y, x, y + 70 * dy, paint('#f0f0f0', 0.7, stroke=5))
    fl = 0.14 * math.exp(-(t - 4.9) * 8)
    if t > 5.9:
        fl += 0.1 * math.exp(-(t - 5.9) * 10)
    if t > 6.55:
        fl += 0.12 * math.exp(-(t - 6.55) * 10)   # the note lands
    return fl


def peak(c, t, f):
    lt = t - 11.4
    F3.draw(c, EP, t)
    if lt > 0.15:
        ask_now(c, t, lt - 0.15, text='A OR B? COMMENT NOW')
    return 0.3 * math.exp(-(t - 11.5) * 8) if t > 11.5 else 0.0


def vote(c, t, f):
    lt = t - 13.6
    c.save(); zoom(c, 1.06 + 0.01 * lt, 540, 900)
    F3.draw(c, EP, 12.6, blur=10)          # Nia looking into the lens, softly blurred
    c.restore()
    c.drawRect(skia.Rect(-400, -400, W + 400, H + 400), paint('#000000', 0.45))
    F3.vote_card(c, t, lt, "YOUR BULLY IS BEGGING.\nWHAT WOULD YOU DO?", [('A', 'SHOW EVERYONE', '#7a1010'), ('B', 'KEEP IT QUIET', '#1f4f7a')],
                 footer='FOLLOW SO YOU SEE EP 4')
    if lt < 1.6:
        ask_now(c, t, 1.0, text='A OR B? COMMENT NOW')
    return 0.1 * math.exp(-lt * 10)


def note(c, t, f):
    lt = t - 18.4
    c.save(); zoom(c, 1.0 + 0.12 * ease(seg(lt, 0.0, 0.45)), 540, 900)    # push in on Chloe's phone
    F3.draw(c, EP, 18.4)
    c.restore()
    return 0.1 * math.exp(-lt * 12)


def loop(c, t, f):
    F3.draw(c, EP, (t - 19.5) * 0.5)      # back to Nia striding across the reading room
    glitch(c, t, 0.4 * ease_in(seg(t, 19.75, 20.0)), seed=21)
    return 0.0


SCENES = [(0.0, 1.5, hook_shot), (1.5, 3.2, cut(1.5)), (3.2, 4.9, cut(3.2, 0.08)), (4.9, 7.0, playback), (7.0, 8.6, cut(7.0)),
          (8.6, 10.0, cut(8.6)), (10.0, 11.4, cut(10.0, 0.08)), (11.4, 13.6, peak), (13.6, 18.4, vote), (18.4, 19.5, note),
          (19.5, 20.0, loop)]
