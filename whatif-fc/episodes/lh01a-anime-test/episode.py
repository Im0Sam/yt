"""Last $100, Ep 1 — anime keyframe version (Samir's character panels, upscaled into build/up/).
Cast: Eli (curly hair, patched green hoodie), Maya (his best friend, mustard jacket, braided red bracelet), Trent (the
bully, navy varsity jacket, films everything). Shots are motion-comic sequences of the panels with pushes and cuts.
Scene functions take GLOBAL time t; return = flash."""
import math
import skia
from lib import *
from horror import glitch, zoom as zoomc, ask_now
import panels as P
import frames3d as F3

EP = F3.here(__file__)


def hook(c, t, f):            # 0-1.6 Trent laughing at his phone, then pointing; panel sits low so his face is under the hook text
    cur = 'bully5' if t < 0.75 else 'bully4'
    P.draw(c, EP, cur, 1.05, 0.5, 0.5, blur=18)
    c.drawRect(skia.Rect(0, 0, W, H), paint('#000000', 0.35))
    im = P.img(EP, cur)
    st = 0.0 if t < 0.75 else 0.75
    s = W / im.width() * (1.0 + 0.06 * math.exp(-(t - st) * 10) + 0.03 * ease(seg(t, 0, 1.6)))
    w, h = im.width() * s, im.height() * s
    y0 = H - h + 40
    c.drawImageRect(im, skia.Rect(W / 2 - w / 2, y0, W / 2 + w / 2, y0 + h), skia.SamplingOptions(skia.CubicResampler.Mitchell()), skia.Paint(AntiAlias=True))
    return 0.35 * math.exp(-(t - 0.2) * 9) if t > 0.2 else 0.0


def tickets(c, t, f):         # 1.6-4.4 Eli offers Maya the two tickets
    P.sequence(c, EP, t, 1.6, 4.4, [('tickets1', 1.6), ('tickets2', 2.25), ('tickets3', 2.95), ('tickets4', 3.65)],
               zoom=(1.0, 1.1), fx=0.42, fy=0.42)
    return 0.1 * math.exp(-(t - 1.6) * 12)


def maya(c, t, f):            # 4.4-7.2 Maya looks away and pushes the ticket back
    P.sequence(c, EP, t, 4.4, 7.2, [('friend1', 4.4), ('friend2', 5.0), ('friend3', 5.65), ('friend6', 6.45)],
               zoom=(1.02, 1.12), fx=0.5, fy=0.4)
    return 0.1 * math.exp(-(t - 4.4) * 12)


def hurt(c, t, f):            # 7.2-8.8 Eli's face as she says no
    P.sequence(c, EP, t, 7.2, 8.8, [('tickets5', 7.2), ('tickets6', 8.1)], zoom=(1.15, 1.32), fx=0.48, fy=0.3, punch=0.03)
    return 0.1 * math.exp(-(t - 7.2) * 12)


def trent(c, t, f):           # 8.8-10.4 Trent filming it, smirking
    P.sequence(c, EP, t, 8.8, 10.4, [('bully1', 8.8), ('bully2', 9.3), ('bully6', 9.8)], zoom=(1.05, 1.15), fy=0.4)
    return 0.12 * math.exp(-(t - 8.8) * 12)


CARDS = [(11.8, 'A', 'HELP WANTED · $12/HR', '#1f6b3a'), (12.35, 'B', 'LUCKY SPIN · DOUBLE IT', '#7a1010'),
         (12.95, 'C', 'NOVA COIN · +38% THIS WEEK', '#1c2a5a')]


def dorm(c, t, f):            # 10.4-13.6 night, rain: counting the last money, then the phone
    cur, lt = P.sequence(c, EP, t, 10.4, 13.6, [('dorm1', 10.4), ('dorm3', 10.95), ('dorm5', 11.25), ('dorm6', 11.5)],
                         zoom=(1.0, 1.0), fx=0.45, fy=0.4, punch=0.04)
    if t >= 11.5:             # the peak: slow push on his phone-lit face
        P.draw(c, EP, 'dorm6', 1.0 + 0.22 * ease(seg(t, 11.5, 13.6)) + 0.08 * math.exp(-(t - 11.5) * 10), 0.47, 0.36)
        ask_now(c, t, t - 11.65, text='A, B OR C? COMMENT NOW')
        for i, (st, letter, label, fill) in enumerate(CARDS):   # the three ways out pop up beside him
            a = ease_out(seg(t, st, st + 0.25))
            if a > 0:
                y = 940 + i * 128
                c.save(); c.translate(0, 30 * (1 - a))
                rr = skia.RRect.MakeRectXY(skia.Rect(90, y, 990, y + 108), 22, 22)
                c.drawRRect(rr, paint('#000000', 0.5 * a, blur=14)); c.drawRRect(rr, paint(fill, 0.9 * a))
                c.drawRRect(rr, paint('#ffffff', 0.85 * a, stroke=4))
                c.drawString(letter, 125, y + 90, skia.Font(FONT, 92), paint('#ffffff', a))
                c.drawString(label, 215, y + 80, skia.Font(FONT, 60), paint('#ffffff', a))
                c.restore()
        return 0.3 * math.exp(-(t - 11.5) * 8)
    return 0.1 * math.exp(-(t - 10.4) * 12)


def vote(c, t, f):            # 13.6-18.4
    lt = t - 13.6
    P.draw(c, EP, 'dorm6', 1.12 + 0.02 * lt, 0.47, 0.4, blur=10)
    c.drawRect(skia.Rect(-400, -400, W + 400, H + 400), paint('#000000', 0.45))
    F3.vote_card(c, t, lt, "HE HAS $100 LEFT.\nWHAT DOES HE DO?", [('A', 'FIND A JOB', '#1f6b3a'), ('B', 'GAMBLE IT', '#7a1010'),
                                                                     ('C', 'TRADE IT', '#1c2a5a')])
    if lt < 1.6:
        ask_now(c, t, 1.0, text='A, B OR C? COMMENT NOW')
    return 0.1 * math.exp(-lt * 10)


def wrist(c, t, f):           # 18.4-19.5 the clue: she still wears the braided bracelet
    lt = t - 18.4
    P.draw(c, EP, 'friend3', 1.6 + 1.2 * ease(seg(lt, 0.0, 1.0)), 0.6, 0.78)
    return 0.1 * math.exp(-lt * 12)


def loop(c, t, f):            # 19.5-20 back to Trent laughing
    P.draw(c, EP, 'bully5', 1.12, 0.5, 0.38)
    glitch(c, t, 0.4 * ease_in(seg(t, 19.75, 20.0)), seed=12)
    return 0.0


SCENES = [(0.0, 1.6, hook), (1.6, 4.4, tickets), (4.4, 7.2, maya), (7.2, 8.8, hurt), (8.8, 10.4, trent),
          (10.4, 13.6, dorm), (13.6, 18.4, vote), (18.4, 19.5, wrist), (19.5, 20.0, loop)]
