"""Last $100, Ep 1 — anime keyframe version, 60 s cut (Samir's character panels, sliced and upscaled into build/up/:
bully1-6 = Trent, tickets1-6 = Eli with the tickets, friend1-6 = Maya, dorm1-6 = Eli's dorm at night).
Cast: Eli (curly hair, patched green hoodie), Maya (his best friend, mustard shirt, braided red bracelet), Trent (the
bully, navy varsity jacket, films everything). Motion-comic sequences of the panels with pushes and cuts, plus drawn
inserts (Trent's post going viral, the $100 note, Mom's note, the three phone screens). Scene functions take GLOBAL t."""
import math
import skia
from lib import *
from horror import glitch, ask_now
import panels as P
import frames3d as F3

EP = F3.here(__file__)
TEX = EP / 'build' / 'tex'
SAMP = skia.SamplingOptions(skia.CubicResampler.Mitchell())
_T = {}


def tex(name):
    if name not in _T:
        _T[name] = skia.Image.open(str(TEX / f'{name}.png'))
    return _T[name]


def tint(c, col, a):
    c.drawRect(skia.Rect(0, 0, W, H), paint(col, a))


def flash_in(t, t0, k=0.1):
    return k * math.exp(-(t - t0) * 12) if t >= t0 else 0.0


def phone_frame(c, cx, cy, w, h, scale=1.0):
    """Black phone body; returns the screen rect (the caller clips to it)."""
    c.save(); c.translate(cx, cy); c.scale(scale, scale); c.translate(-cx, -cy)
    body = skia.Rect(cx - w / 2 - 22, cy - h / 2 - 22, cx + w / 2 + 22, cy + h / 2 + 22)
    c.drawRRect(skia.RRect.MakeRectXY(body.makeOffset(0, 26), 70, 70), paint('#000000', 0.6, blur=30))
    c.drawRRect(skia.RRect.MakeRectXY(body, 70, 70), paint('#111114'))
    c.drawRRect(skia.RRect.MakeRectXY(body, 70, 70), paint('#3a3a42', 1.0, stroke=4))
    scr = skia.Rect(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2)
    return scr


# ------------------------------------------------------------------ cafeteria
def hook(c, t, f):            # 0-2.4 cold open on the conflict (data 2026-12-07): Maya, whole face, saying "Not here"
    cur = 'friend3' if t < 1.45 else 'tickets6'     # then Eli's face as it lands; panel sits low under the hook text
    P.draw(c, EP, cur, 1.05, 0.5, 0.5, blur=18)
    tint(c, '#000000', 0.35)
    im = P.img(EP, cur)
    st = 0.0 if t < 1.45 else 1.45
    s = W / im.width() * (1.0 + 0.06 * math.exp(-(t - st) * 10) + 0.03 * ease(seg(t, 0, 2.4)))
    w, h = im.width() * s, im.height() * s
    y0 = H - h + 40
    c.drawImageRect(im, skia.Rect(W / 2 - w / 2, y0, W / 2 + w / 2, y0 + h), SAMP, skia.Paint(AntiAlias=True))
    return 0.35 * math.exp(-(t - 0.2) * 9) if t > 0.2 else 0.0


def saved(c, t, f):           # 2.4-6.1 Eli with the two tickets
    P.sequence(c, EP, t, 2.4, 6.1, [('tickets1', 2.4), ('tickets2', 4.3)], zoom=(1.0, 1.1), fx=0.42, fy=0.42)
    return flash_in(t, 2.4)


def two(c, t, f):             # 6.1-7.8 close on the tickets: one for him, one for Maya
    P.sequence(c, EP, t, 6.1, 7.8, [('tickets2', 6.1)], zoom=(1.9, 2.1), fx=0.5, fy=0.6, punch=0.06, drift=3)
    return flash_in(t, 6.1, 0.08)


def maya_intro(c, t, f):      # 7.8-10.0 Maya at the table
    P.sequence(c, EP, t, 7.8, 10.0, [('friend1', 7.8)], zoom=(1.0, 1.12), fx=0.5, fy=0.38)
    return flash_in(t, 7.8)


def offer(c, t, f):           # 10.0-14.0 Eli holds the tickets out to her
    P.sequence(c, EP, t, 10.0, 14.0, [('tickets3', 10.0), ('tickets4', 12.0)], zoom=(1.0, 1.1), fx=0.42, fy=0.42)
    return flash_in(t, 10.0)


def not_here(c, t, f):        # 14.0-17.5 Maya glances at the room: "Not here."
    P.sequence(c, EP, t, 14.0, 17.5, [('friend2', 14.0), ('friend3', 15.3)], zoom=(1.02, 1.14), fx=0.5, fy=0.4)
    return flash_in(t, 14.0)


def viewfinder(c, t, t0):
    a = ease_out(seg(t, t0, t0 + 0.2))
    if a <= 0:
        return
    pt = paint('#ffffff', 0.85 * a, stroke=6)
    m, L = 70, 90
    for (x, y, dx, dy) in ((m, 260, 1, 1), (W - m, 260, -1, 1), (m, 1220, 1, -1), (W - m, 1220, -1, -1)):
        c.drawLine(x, y, x + dx * L, y, pt); c.drawLine(x, y, x, y + dy * L, pt)
    if int(t * 2) % 2 == 0:
        c.drawCircle(m + 40, 345, 18, paint('#ff2b2b', a))
    secs = int(max(0, t - t0)) + 7
    c.drawString(f'REC 00:{secs:02d}', m + 72, 366, skia.Font(FONT, 64), paint('#ffffff', a))


def filming(c, t, f):         # 17.5-20.0 Trent across the room, phone up
    P.sequence(c, EP, t, 17.5, 20.0, [('bully1', 17.5), ('bully2', 18.4), ('bully3', 19.2)], zoom=(1.05, 1.15), fy=0.4)
    viewfinder(c, t, 18.4)
    return flash_in(t, 17.5, 0.12)


def slide_back(c, t, f):      # 20.0-22.1 she pushes the ticket back across the table
    P.sequence(c, EP, t, 20.0, 22.1, [('friend4', 20.0), ('friend5', 21.0)], zoom=(1.0, 1.08), fx=0.45, fy=0.5)
    return flash_in(t, 20.0)


def sorry(c, t, f):           # 22.1-24.0 "I'm sorry."
    P.sequence(c, EP, t, 22.1, 24.0, [('friend6', 22.1)], zoom=(1.15, 1.3), fx=0.5, fy=0.3, punch=0.03)
    return flash_in(t, 22.1)


def hurt(c, t, f):            # 24.0-26.5 Eli's face: "Yeah. It's fine."
    P.sequence(c, EP, t, 24.0, 26.5, [('tickets5', 24.0), ('tickets6', 25.2)], zoom=(1.15, 1.32), fx=0.48, fy=0.3, punch=0.03)
    return flash_in(t, 24.0)


def mock(c, t, f):            # 26.5-30.5 Trent pointing and laughing
    P.sequence(c, EP, t, 26.5, 30.5, [('bully4', 26.5), ('bully5', 27.6), ('bully6', 29.2)], zoom=(1.05, 1.16), fy=0.4)
    return flash_in(t, 26.5, 0.15)


# ------------------------------------------------------------------ the post goes viral
COMMENTS = [(31.3, 'CHARITY CASE GOT REJECTED', '#ffffff'), (32.0, '"NOT HERE" LMAOOO', '#ffffff'),
            (32.7, 'BRO SPENT HIS RENT ON THAT', '#ffffff'), (33.4, 'THIS ISNT FUNNY GUYS', '#9fd8ff')]


def viral(c, t, f):           # 30.5-35.0 Trent's post, views climbing, comments piling in
    lt = t - 30.5
    P.draw(c, EP, 'dorm1', 1.1, 0.5, 0.4, blur=24)
    tint(c, '#05060c', 0.55)
    sc = 1.0 + 0.04 * ease(seg(lt, 0, 4.5)) + 0.05 * math.exp(-lt * 10)
    cx, cy, w, h = 540, 720, 600, 1000
    c.save()
    scr = phone_frame(c, cx, cy, w, h, sc)
    c.clipRRect(skia.RRect.MakeRectXY(scr, 52, 52), skia.ClipOp.kIntersect, True)
    c.drawRect(scr, paint('#0c0c10'))
    x0, y0 = scr.left(), scr.top()
    c.drawString('11:58 PM', x0 + 40, y0 + 58, skia.Font(FONT, 36), paint('#dddddd'))
    c.drawCircle(x0 + 70, y0 + 120, 30, paint('#2a5bd7'))
    c.drawString('T', x0 + 58, y0 + 136, skia.Font(FONT, 46), paint('#ffffff'))
    c.drawString('@TRENT.VIDS', x0 + 115, y0 + 138, skia.Font(FONT, 48), paint('#ffffff'))
    # the clip: Maya pushing the ticket back, with a sticker
    vid = skia.Rect(x0 + 24, y0 + 165, x0 + w - 24, y0 + 575)
    c.save(); c.clipRRect(skia.RRect.MakeRectXY(vid, 22, 22), skia.ClipOp.kIntersect, True)
    im = P.img(EP, 'friend5')
    s = vid.width() / im.width() * 1.05
    c.drawImageRect(im, skia.Rect(vid.left(), vid.top() - 0.10 * im.height() * s, vid.left() + im.width() * s,
                                  vid.top() + 0.90 * im.height() * s), SAMP, skia.Paint(AntiAlias=True))
    c.restore()
    c.save(); c.translate(x0 + w / 2, y0 + 270); c.rotate(-6)
    f1 = skia.Font(FONT, 84); txt = 'REJECTED LOL'; tw = f1.measureText(txt)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-tw / 2 - 24, -78, tw / 2 + 24, 22), 16, 16), paint('#ffde00'))
    c.drawString(txt, -tw / 2, 0, f1, paint('#111111'))
    c.restore()
    c.drawCircle(vid.centerX(), vid.centerY() + 60, 54, paint('#000000', 0.45))
    tri = skia.Path(); tri.moveTo(vid.centerX() - 18, vid.centerY() + 30); tri.lineTo(vid.centerX() + 30, vid.centerY() + 60)
    tri.lineTo(vid.centerX() - 18, vid.centerY() + 90); tri.close()
    c.drawPath(tri, paint('#ffffff'))
    # views ticking up
    v = int(1204 + (48712 - 1204) * ease_in(seg(lt, 0.2, 4.3)))
    c.drawString(f'{v:,} VIEWS', x0 + 30, y0 + 650, skia.Font(FONT, 70), paint('#ffffff'))
    likes = int(80 + 6100 * ease_in(seg(lt, 0.2, 4.3)))
    lf = skia.Font(FONT, 50); lt_ = f'{likes:,} LIKES'
    c.drawString(lt_, x0 + w - 30 - lf.measureText(lt_), y0 + 648, lf, paint('#ff4d6d'))
    c.drawLine(x0 + 24, y0 + 675, x0 + w - 24, y0 + 675, paint('#2a2a33', 1, stroke=3))
    for i, (st, txt, col) in enumerate(COMMENTS):
        a = ease_out(seg(t, st, st + 0.2))
        if a > 0:
            y = y0 + 740 + i * 74
            c.save(); c.translate(40 * (1 - a), 0)
            c.drawCircle(x0 + 54, y - 16, 22, paint(['#88aa55', '#cc6644', '#5588cc', '#aa77cc'][i], a))
            c.drawString(txt, x0 + 92, y, skia.Font(FONT, 46), paint(col, a))
            c.restore()
    c.restore()
    return flash_in(t, 30.5, 0.15)


def silent(c, t, f):          # 35.0-38.5 Maya alone, looking down; colder, quieter
    P.sequence(c, EP, t, 35.0, 38.5, [('friend1', 35.0)], zoom=(1.3, 1.4), fx=0.5, fy=0.32, punch=0.02, drift=2)
    tint(c, '#0a1630', 0.22)
    return flash_in(t, 35.0, 0.06)


# ------------------------------------------------------------------ the dorm, night
def counting(c, t, f):        # 38.5-41.5 counting the money in the rain-lit room
    P.sequence(c, EP, t, 38.5, 41.5, [('dorm1', 38.5), ('dorm2', 40.0)], zoom=(1.0, 1.08), fx=0.45, fy=0.4)
    return flash_in(t, 38.5)


def hundred(c, t, f):         # 41.5-44.5 his hand on the last bills; the $100 note slides up
    P.sequence(c, EP, t, 41.5, 44.5, [('dorm3', 41.5)], zoom=(1.45, 1.6), fx=0.45, fy=0.62, punch=0.03, drift=2)
    a = ease_out(seg(t, 42.0, 42.45))
    if a > 0:
        im = tex('bill')
        c.save(); c.translate(540, 1000 + 120 * (1 - a)); c.rotate(-5 + 3 * ease(seg(t, 42.0, 44.5)))
        bw, bh = 820, 820 * im.height() / im.width()
        r = skia.Rect(-bw / 2, -bh / 2, bw / 2, bh / 2)
        c.drawRect(r.makeOffset(0, 24), paint('#000000', 0.5 * a, blur=26))
        p = skia.Paint(AntiAlias=True); p.setAlphaf(a)
        c.drawImageRect(im, r, SAMP, p)
        c.restore()
    return flash_in(t, 41.5)


def note(c, t, f):            # 44.5-48.3 Mom's note, read in her voice
    lt = t - 44.5
    P.draw(c, EP, 'dorm2', 1.3, 0.5, 0.7, blur=20)
    tint(c, '#000000', 0.45)
    im = tex('note')
    z = 1.0 + 0.1 * ease(seg(lt, 0, 3.8)) + 0.05 * math.exp(-lt * 10)
    c.save(); c.translate(540, 760); c.scale(z, z); c.rotate(-3)
    nw, nh = 900, 900 * im.height() / im.width()
    r = skia.Rect(-nw / 2, -nh / 2, nw / 2, nh / 2)
    c.drawRect(r.makeOffset(0, 26), paint('#000000', 0.55, blur=30))
    c.drawImageRect(im, r, SAMP, skia.Paint(AntiAlias=True))
    c.restore()
    warm = skia.Paint(); warm.setColor(skia.Color4f(1.0, 0.75, 0.4, 0.08)); warm.setBlendMode(skia.BlendMode.kScreen)
    c.drawRect(skia.Rect(0, 0, W, H), warm)
    return flash_in(t, 44.5)


def phone_up(c, t, f):        # 48.3-50.0 his hand goes to the phone
    P.sequence(c, EP, t, 48.3, 50.0, [('dorm4', 48.3), ('dorm5', 49.1)], zoom=(1.0, 1.08), fx=0.5, fy=0.45)
    return flash_in(t, 48.3)


APPS = [('app_job', 50.0), ('app_spin', 50.7), ('app_trade', 51.3)]


def screens(c, t, f):         # 50.0-52.0 the three ways out, one screen each
    cur, st = APPS[0]
    for n, s in APPS:
        if t >= s:
            cur, st = n, s
    P.draw(c, EP, 'dorm5', 1.2, 0.5, 0.4, blur=22)
    tint(c, '#000000', 0.5)
    sc = 1.0 + 0.06 * math.exp(-(t - st) * 12) + 0.02 * (t - st)
    cx, cy, w, h = 540, 700, 508, 1100
    c.save()
    scr = phone_frame(c, cx, cy, w, h, sc)
    c.clipRRect(skia.RRect.MakeRectXY(scr, 48, 48), skia.ClipOp.kIntersect, True)
    c.drawImageRect(tex(cur), scr, SAMP, skia.Paint(AntiAlias=True))
    c.restore()
    return flash_in(t, st, 0.12)


CARDS = [(52.3, 'A', 'HELP WANTED · $12/HR', '#1f6b3a'), (52.85, 'B', 'LUCKY SPIN · DOUBLE IT', '#7a1010'),
         (53.45, 'C', 'NOVA COIN · +38% THIS WEEK', '#1c2a5a')]


def peak(c, t, f):            # 52.0-54.5 his phone-lit face, the vote banner and the three options
    P.draw(c, EP, 'dorm6', 1.0 + 0.22 * ease(seg(t, 52.0, 54.5)) + 0.08 * math.exp(-(t - 52.0) * 10), 0.47, 0.36)
    ask_now(c, t, t - 52.1, text='A, B OR C? COMMENT NOW')
    for i, (st, letter, label, fill) in enumerate(CARDS):
        a = ease_out(seg(t, st, st + 0.25))
        if a > 0:
            y = 900 + i * 128
            c.save(); c.translate(0, 30 * (1 - a))
            rr = skia.RRect.MakeRectXY(skia.Rect(90, y, 990, y + 108), 22, 22)
            c.drawRRect(rr, paint('#000000', 0.5 * a, blur=14)); c.drawRRect(rr, paint(fill, 0.9 * a))
            c.drawRRect(rr, paint('#ffffff', 0.85 * a, stroke=4))
            c.drawString(letter, 125, y + 90, skia.Font(FONT, 92), paint('#ffffff', a))
            c.drawString(label, 215, y + 80, skia.Font(FONT, 60), paint('#ffffff', a))
            c.restore()
    return 0.3 * math.exp(-(t - 52.0) * 8)


def vote(c, t, f):            # 54.5-58.7
    lt = t - 54.5
    P.draw(c, EP, 'dorm6', 1.12 + 0.02 * lt, 0.47, 0.4, blur=10)
    c.drawRect(skia.Rect(-400, -400, W + 400, H + 400), paint('#000000', 0.45))
    F3.vote_card(c, t, lt, "HE HAS $100 LEFT.\nWHAT DOES HE DO?", [('A', 'FIND A JOB', '#1f6b3a'), ('B', 'GAMBLE IT', '#7a1010'),
                                                                     ('C', 'TRADE IT', '#1c2a5a')],
                 footer='FOLLOW SO YOU SEE EP 2', y=430)
    if lt < 1.6:
        ask_now(c, t, 1.0, text='A, B OR C? COMMENT NOW')
    return 0.1 * math.exp(-lt * 10)


def wrist(c, t, f):           # 58.7-59.6 the clue: she still wears the braided bracelet
    lt = t - 58.7
    P.draw(c, EP, 'friend3', 1.6 + 1.0 * ease(seg(lt, 0.0, 0.9)), 0.6, 0.78)
    return 0.1 * math.exp(-lt * 12)


def loop(c, t, f):            # 59.6-60 back into frame 1 (Maya)
    P.draw(c, EP, 'friend3', 1.12, 0.5, 0.38)
    glitch(c, t, 0.4 * ease_in(seg(t, 59.75, 60.0)), seed=12)
    return 0.0


SCENES = [(0.0, 2.4, hook), (2.4, 6.1, saved), (6.1, 7.8, two), (7.8, 10.0, maya_intro), (10.0, 14.0, offer),
          (14.0, 17.5, not_here), (17.5, 20.0, filming), (20.0, 22.1, slide_back), (22.1, 24.0, sorry),
          (24.0, 26.5, hurt), (26.5, 30.5, mock), (30.5, 35.0, viral), (35.0, 38.5, silent), (38.5, 41.5, counting),
          (41.5, 44.5, hundred), (44.5, 48.3, note), (48.3, 50.0, phone_up), (50.0, 52.0, screens), (52.0, 54.5, peak),
          (54.5, 58.7, vote), (58.7, 59.6, wrist), (59.6, 60.0, loop)]
