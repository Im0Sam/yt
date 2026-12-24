"""Answer Key, Ep 5: THE ENDING (A: save yourself, ak04 tied 0-0, tie-break A). 2D layer over the Blender frames: captions, hook, badge,
the 'YES OR NO? COMMENT NOW' banner, the end card (THE END + 'WOULD YOU HAVE SAVED YOURSELF?' YES / NO + 'FOLLOW FOR THE NEXT STORY'),
the clue rewatch (the retake: EARNED. - E.M.) and the loop.
Scene functions take GLOBAL time t; return = flash."""
import math
import skia
from lib import *
import horror
from horror import glitch, zoom, ask_now
import frames3d as F3

EP = F3.here(__file__)
GOLD = '#ffcc33'


def hook_shot(c, t, f):
    F3.draw(c, EP, t)
    return 0.35 * math.exp(-(t - 0.25) * 9) if t > 0.25 else 0.0


def cut(at, k=0.12):
    def s(c, t, f):
        F3.draw(c, EP, t)
        return k * math.exp(-(t - at) * 8)
    return s


def raise_(c, t, f):
    k = 0.03 * math.exp(-(t - 3.55) * 7) if t > 3.55 else 0.0
    c.save(); zoom(c, 1.0 + k, 540, 800); F3.draw(c, EP, t); c.restore()
    return 0.12 * math.exp(-(t - 3.2) * 8)


def gone(c, t, f):
    k = 0.03 * math.exp(-(t - 8.05) * 7) if t > 8.05 else 0.0
    c.save(); zoom(c, 1.0 + k + 0.012 * seg(t, 7.9, 9.4), 540, 700); F3.draw(c, EP, t); c.restore()
    return 0.12 * math.exp(-(t - 7.9) * 8)


def peak(c, t, f):
    lt = t - 11.4
    F3.draw(c, EP, t)
    if lt > 0.15:
        ask_now(c, t, lt - 0.15, text='YES OR NO? COMMENT NOW')
    return 0.3 * math.exp(-(t - 11.5) * 8) if t > 11.5 else 0.0


def pill(c, y, label, fill, a, pulse=1.0, x0=150, x1=930, size=110):
    c.save(); cx = (x0 + x1) / 2
    c.translate(cx, y + 70); c.scale(pulse, pulse); c.translate(-cx, -(y + 70))
    rr = skia.RRect.MakeRectXY(skia.Rect(x0, y, x1, y + 140), 26, 26)
    c.drawRRect(rr, paint('#000000', 0.55 * a, blur=16))
    c.drawRRect(rr, paint(fill, 0.92 * a))
    c.drawRRect(rr, paint('#ffffff', 0.9 * a, stroke=5))
    f = skia.Font(FONT, size)
    c.drawString(label, cx - f.measureText(label) / 2, y + 108, f, paint('#ffffff', a))
    c.restore()


def end_card(c, t, lt):
    """THE END (gold), the series name, the YES / NO question and the follow banner. Kept above the bottom 20%."""
    a0 = ease(seg(lt, 0.0, 0.3)); a1 = ease_out(seg(lt, 0.1, 0.45))
    f0 = skia.Font(FONT, 70); s0 = 'ANSWER KEY  ·  THE ENDING'
    c.drawString(s0, 540 - f0.measureText(s0) / 2, 390, f0, paint('#ffffff', 0.9 * a0))
    f1 = skia.Font(FONT, 230); s1 = 'THE END'
    c.save(); c.translate(540, 600); sc = 0.9 + 0.1 * a1; c.scale(sc, sc)
    c.drawString(s1, -f1.measureText(s1) / 2 + 6, 6, f1, paint('#000000', 0.6 * a1, blur=8))
    c.drawString(s1, -f1.measureText(s1) / 2, 0, f1, paint(GOLD, a1))
    c.restore()
    aq = ease(seg(lt, 0.35, 0.7)); f2 = skia.Font(FONT, 88)
    for i, ln in enumerate(('WOULD YOU HAVE', 'SAVED YOURSELF?')):
        c.drawString(ln, 540 - f2.measureText(ln) / 2 + 4, 740 + i * 92 + 5, f2, paint('#000000', 0.6 * aq, blur=6))
        c.drawString(ln, 540 - f2.measureText(ln) / 2, 740 + i * 92, f2, paint('#ffffff', aq))
    for i, (lab, col) in enumerate((('YES', '#1f6b3a'), ('NO', '#7a1010'))):
        pulse = 1 + 0.035 * math.sin(t * 6 + i * 2.1) * (lt > 1.2)
        x0, x1 = (130, 520) if i == 0 else (560, 950)
        pill(c, 900, lab, col, ease_out(seg(lt, 0.6 + 0.2 * i, 0.9 + 0.2 * i)), pulse, x0, x1)
    af = ease_out(seg(lt, 2.7, 3.0))
    if af > 0:
        follow = 'FOLLOW FOR THE NEXT STORY'
        pulse = 1 + 0.05 * math.sin(t * 8) * (lt > 3.1)
        f3 = skia.Font(FONT, 84); w = f3.measureText(follow)
        c.save(); c.translate(540, 1200); c.scale(pulse * (0.8 + 0.2 * af), pulse * (0.8 + 0.2 * af))
        rr = skia.RRect.MakeRectXY(skia.Rect(-w / 2 - 34, -78, w / 2 + 34, 34), 18, 18)
        c.drawRRect(rr, paint('#000000', 0.6 * af, blur=14))
        c.drawRRect(rr, paint('#c41212', 0.95 * af))
        c.drawRRect(rr, paint('#ffffff', 0.9 * af, stroke=5))
        c.drawString(follow, -w / 2, 8, f3, paint('#ffffff', af))
        c.restore()


def ending(c, t, f):
    lt = t - 13.6
    c.save(); zoom(c, 1.06 + 0.01 * lt, 540, 900)
    F3.draw(c, EP, 12.6, blur=10)          # Zara smiling into the lens with her retake, softly blurred
    c.restore()
    c.drawRect(skia.Rect(-400, -400, W + 400, H + 400), paint('#000000', 0.45))
    end_card(c, t, lt)
    if lt < 1.6:
        ask_now(c, t, 1.0, text='YES OR NO? COMMENT NOW')
    return 0.1 * math.exp(-lt * 10)


def note(c, t, f):
    lt = t - 18.4
    c.save(); zoom(c, 1.0 + 0.03 * ease(seg(lt, 0.0, 0.45)), 540, 1100)    # push in on what Marsh wrote
    F3.draw(c, EP, 18.4)
    c.restore()
    return 0.1 * math.exp(-lt * 12)


def loop(c, t, f):
    F3.draw(c, EP, (t - 19.5) * 0.5)      # back to Zara walking up the aisle with the retake
    glitch(c, t, 0.4 * ease_in(seg(t, 19.75, 20.0)), seed=25)
    return 0.0


SCENES = [(0.0, 1.5, hook_shot), (1.5, 3.2, cut(1.5)), (3.2, 4.8, raise_), (4.8, 6.4, cut(4.8)), (6.4, 7.9, cut(6.4)),
          (7.9, 9.4, gone), (9.4, 11.4, cut(9.4, 0.1)), (11.4, 13.6, peak), (13.6, 18.4, ending), (18.4, 19.5, note),
          (19.5, 20.0, loop)]
