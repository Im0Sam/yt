"""Horror shot kit (built for arc02 'Night Shift Rules', ep101+).
Darkness + flashlight, one-point-perspective motel corridor with flickering lights, doors, CCTV look,
RGB-split glitch, peephole, the Visitor puppet and its scare face, neon sign, handwritten notes.
All functions draw at the current canvas transform; call glitch()/cctv() last, with no transform active."""
import math
import skia
from lib import *

# The Visitor: looks like the motel manager from behind (grey hair, brown cardigan), too tall and too thin.
KITS['visitor'] = dict(jersey='#4a3424', sleeve='#3e2b1e', shorts='#1c1a18', socks='#1c1a18', skin='#b9b3a6',
                       glove=None, trim=None, hair='#8d8a84', beard=None, streak=None, coat=True)
KITS['visitor_back'] = dict(KITS['visitor'], skin='#1f1b17')   # from behind: trousers, no pale skin showing
KITS['guard'] = dict(jersey='#1f2a3a', sleeve='#1a2433', shorts='#14181f', socks='#14181f', skin='#3a2a20',
                     glove=None, trim=None, hair='#141414', beard=None, streak=None)

FULL = skia.Rect(-400, -400, W + 400, H + 400)
RED = '#ff2b2b'

# Growth format (2026-11-30 analysis): episodes from ns03 set these at import time.
# CRT_FULL: security-camera feeds fill the whole phone screen (no monitor bezel); the feed is lifted by CRT_LIFT px so
# its middle sits above the captions. DARK_SCALE scales every darkness() vignette (lower = brighter frames).
CRT_FULL = False
CRT_LIFT = 140
DARK_SCALE = 1.0
HALE_KEYS = True    # ns06: False once his key ring is off his belt (dropped outside Room 9)


# ---------------------------------------------------------------- light
def darkness(c, x, y, r, dark=0.94, warm='#ffe7b8', tint=0.10):
    """Black out everything except a soft flashlight circle at (x, y)."""
    dark = dark * DARK_SCALE
    p = skia.Paint()
    p.setShader(rad_shader(x, y, r * 1.7, [('#000000', 0.0), ('#000000', 0.25 * dark), ('#000000', dark)],
                           [0, 0.5, 1]))
    c.drawRect(FULL, p)
    if tint:
        glow(c, x, y, r, warm, tint)


def dust(c, t, x, y, r, n=60, seed=1, a=0.5):
    """Dust motes drifting inside a light circle."""
    rr = rng_for(seed)
    for i in range(n):
        px = x + (rr.random() * 2 - 1) * r + 20 * math.sin(t * (0.3 + rr.random()) + i)
        py = y + (rr.random() * 2 - 1) * r + ((t * (12 + 20 * rr.random())) % (2 * r)) - r
        d = math.hypot(px - x, py - y) / r
        if d < 1:
            c.drawCircle(px, py, 1.2 + rr.random() * 2.4, paint('#fff1d6', a * (1 - d) * (0.4 + 0.6 * rr.random())))


def flicker(t, seed=0, rate=1.0, dead=0.0):
    """0..1 fluorescent flicker. dead: 0 = steady, 1 = mostly off."""
    k = int(t * 24 * rate) + seed * 97
    r = rng_for(k).random()
    on = 1.0 if r > dead * 0.85 else 0.0
    if 0.0 < dead and rng_for(k + 5).random() < 0.15:
        on *= 0.35
    return on


# ---------------------------------------------------------------- corridor
WALL = '#4b4a36'      # sickly wallpaper
CARPET = '#3a1416'    # old red carpet
CEIL = '#1d1c18'
DOORC = '#3a2618'


def corridor(c, t, cam, dolly=0.0, lamps=None, length=26.0, hw=1.6, hh=2.6, end_glow=0.6, door_nums=True,
             open_door=None):
    """One-point-perspective hallway. cam: lib.Cam (h = eye height). dolly: camera moved forward (m).
    lamps: list of (z, brightness 0..1) ceiling panels. open_door: (z, side, amount) a door ajar with light."""
    if lamps is None:
        lamps = [(z, 1.0) for z in (2, 6, 10, 14, 18, 22)]

    def light(z):
        v = 0.05
        for lz, b in lamps:
            v += b * 0.95 * math.exp(-abs(z - lz) * 0.55)
        return min(1.0, v) * math.exp(-max(0, z - dolly) * 0.03)

    c.drawRect(FULL, paint('#000000'))
    zs = []
    z = length
    while z > dolly + 0.25:
        zs.append(z)
        z -= 0.5
    zs.append(dolly + 0.25)
    # far end wall + exit sign
    ze = length - dolly
    a1, a2 = cam.p(-hw, ze, hh), cam.p(hw, ze, 0)
    c.drawRect(skia.Rect(a1[0], a1[1], a2[0], a2[1]), paint(mix('#000000', WALL, light(length) * 0.6)))
    ex, ey = cam.p(0, ze, hh - 0.25)
    sw = cam.s(ze, 0.5)
    c.drawRect(skia.Rect(ex - sw / 2, ey - sw * 0.2, ex + sw / 2, ey + sw * 0.2), paint('#ff2020', 0.9))
    glow(c, ex, ey, sw * 3, '#ff2020', 0.5 * end_glow)
    for i in range(len(zs) - 1):
        z1w, z2w = zs[i], zs[i + 1]          # far, near (world)
        z1, z2 = z1w - dolly, z2w - dolly
        lv = light((z1w + z2w) / 2)
        for X, base in ((-hw, WALL), (hw, WALL)):
            q = [cam.p(X, z1, 0), cam.p(X, z2, 0), cam.p(X, z2, hh), cam.p(X, z1, hh)]
            path = skia.Path(); path.moveTo(*q[0]); [path.lineTo(*p_) for p_ in q[1:]]; path.close()
            c.drawPath(path, paint(mix('#000000', base, lv * (0.85 if X > 0 else 0.75))))
        # floor (carpet with a diamond stripe every other band)
        q = [cam.p(-hw, z1, 0), cam.p(hw, z1, 0), cam.p(hw, z2, 0), cam.p(-hw, z2, 0)]
        path = skia.Path(); path.moveTo(*q[0]); [path.lineTo(*p_) for p_ in q[1:]]; path.close()
        band = int(z1w * 2) % 4 == 0
        c.drawPath(path, paint(mix('#000000', '#5a2a1c' if band else CARPET, lv * 0.9)))
        # ceiling
        q = [cam.p(-hw, z1, hh), cam.p(hw, z1, hh), cam.p(hw, z2, hh), cam.p(-hw, z2, hh)]
        path = skia.Path(); path.moveTo(*q[0]); [path.lineTo(*p_) for p_ in q[1:]]; path.close()
        c.drawPath(path, paint(mix('#000000', CEIL, lv)))
        # skirting
        for X in (-hw, hw):
            pa, pb = cam.p(X, z1, 0.12), cam.p(X, z2, 0.12)
            c.drawLine(*pa, *pb, paint(mix('#000000', '#2a2016', lv), 1, stroke=max(1, cam.s(z2, 0.05)), cap=False))
    # doors on both walls every 3 m (drawn far to near)
    k = 0
    for zd in [z_ for z_ in range(int(length) - 2, 0, -3)]:
        for side in (-1, 1):
            z0w, z1w = zd, zd + 0.95
            z0, z1 = z0w - dolly, z1w - dolly
            if z0 < 0.3:
                continue
            X = side * hw
            lv = light(zd + 0.5)
            q = [cam.p(X, z0, 0), cam.p(X, z1, 0), cam.p(X, z1, 2.1), cam.p(X, z0, 2.1)]
            path = skia.Path(); path.moveTo(*q[0]); [path.lineTo(*p_) for p_ in q[1:]]; path.close()
            c.drawPath(path, paint(mix('#000000', DOORC, lv)))
            c.drawPath(path, paint(mix('#000000', '#1a120c', lv), 1, stroke=max(1, cam.s(z0, 0.04))))
            if open_door and abs(open_door[0] - zd) < 0.1 and open_door[1] == side:
                amt = open_door[2]
                q2 = [cam.p(X, z0, 0), cam.p(X, z0 + 0.95 * amt, 0), cam.p(X, z0 + 0.95 * amt, 2.1), cam.p(X, z0, 2.1)]
                path = skia.Path(); path.moveTo(*q2[0]); [path.lineTo(*p_) for p_ in q2[1:]]; path.close()
                c.drawPath(path, paint('#ffd27a', 0.9))
                gx, gy = cam.p(X * 0.6, z0 + 0.5, 0)
                glow(c, gx, gy, cam.s(z0, 1.6), '#ffd27a', 0.35 * amt)
            hx, hy = cam.p(X, z0 + 0.8, 1.0)
            c.drawCircle(hx, hy, max(1, cam.s(z0, 0.035)), paint('#c9a24a', lv))
            if door_nums and cam.s(z0, 0.2) > 8:
                nx, ny = cam.p(X, z0 + 0.47, 1.65)
                num = str(2 + k) if side < 0 else str(3 + k)
                f = skia.Font(FONT, cam.s(z0 + 0.47, 0.16))
                c.save(); c.translate(nx, ny); c.scale(0.55 if True else 1, 1)
                c.drawString(num, -f.measureText(num) / 2, 0, f, paint(mix('#000000', '#c9a24a', lv)))
                c.restore()
        k += 2
    # ceiling panels
    for lz, b in lamps:
        z_ = lz - dolly
        if z_ < 0.3:
            continue
        q = [cam.p(-0.35, z_ - 0.6, hh - 0.01), cam.p(0.35, z_ - 0.6, hh - 0.01),
             cam.p(0.35, z_ + 0.6, hh - 0.01), cam.p(-0.35, z_ + 0.6, hh - 0.01)]
        path = skia.Path(); path.moveTo(*q[0]); [path.lineTo(*p_) for p_ in q[1:]]; path.close()
        c.drawPath(path, paint(mix('#2a2a24', '#f4fbe8', b)))
        if b > 0.05:
            gx, gy = cam.p(0, z_, hh - 0.1)
            glow(c, gx, gy, cam.s(z_, 1.6), '#e8f5d0', 0.45 * b)
            fx, fy = cam.p(0, z_, 0)
            glow(c, fx, fy, cam.s(z_, 1.4), '#e8f5d0', 0.12 * b)
    # depth fog
    vx, vy = cam.p(0, 40, cam.h)
    p = skia.Paint()
    p.setShader(rad_shader(vx, vy, 520, [('#05070a', 0.75), ('#05070a', 0.0)]))
    c.drawRect(FULL, p)


# ---------------------------------------------------------------- the Visitor
def visitor(c, x, y, s, t, back=True, eyes=0.0, pose=None, rim_col='#e8f5d0', rim_a=0.6, stretch=1.18, thin=0.82,
            alpha=1.0, blur=0, shade=0.0):
    """Tall, thin figure; (x, y) = feet on the floor. back=True: we see the back of its head (grey hair)."""
    pz = pose or dict(torso=180, head=0, uaL=-3, faL=-1, uaR=3, faR=1, thL=-2, shL=-1, thR=2, shR=1)
    c.save()
    c.translate(x, y)
    c.scale(thin, stretch)
    c.translate(-x, -y)
    hip_y = y - 92 * s
    figure(c, pz, x, hip_y, s, kit='visitor_back' if back else 'visitor', front=True, beard=False, rim=(3, -3), rim_col=rim_col, rim_a=rim_a,
           alpha=alpha, blur=blur, shade=shade)
    from shots import head_pos
    hx, hy = head_pos(pz, x, hip_y, s)
    if back:
        c.drawCircle(hx, hy + 0.5 * s, 12.8 * s, paint(mix('#8d8a84', '#000000', shade), alpha, blur=blur))
        c.drawCircle(hx - 3 * s, hy - 3 * s, 6 * s, paint(mix('#b5b1a9', '#000000', shade), 0.5 * alpha, blur=blur + 2))
    elif eyes > 0:
        for dx in (-4.2, 4.2):
            c.drawCircle(hx + dx * s, hy - 0.5 * s, 2.6 * s, paint('#000000', alpha))
            c.drawCircle(hx + dx * s, hy - 0.5 * s, 0.9 * s, paint('#ffffff', eyes * alpha))
            glow(c, hx + dx * s, hy - 0.5 * s, 4 * s, '#ffffff', 0.4 * eyes * alpha)
    c.restore()
    return hx, hy


def scare_face(c, cx, cy, sc, t, open_=1.0, tilt=-11, glasses=0.0):
    """The Visitor's face pressed to the lens: long, grey-pale, uneven hollow eyes with pinpoint pupils,
    a thin grin that runs too far. PG: no blood, no wounds."""
    c.save()
    c.translate(cx, cy)
    c.rotate(tilt)
    c.scale(sc, sc * 1.08)
    j = 4 * math.sin(t * 61) * math.sin(t * 17)
    c.translate(j, -j * 0.5)
    face = skia.Path()
    face.addOval(skia.Rect(-300, -470, 300, 520))
    c.drawPath(face, paint('#cfc9bb', 1, blur=4))
    p = skia.Paint(AntiAlias=True)
    p.setShader(rad_shader(-40, -80, 560, [('#000000', 0.0), ('#000000', 0.25), ('#000000', 0.9)], [0, 0.45, 1]))
    c.drawPath(face, p)
    # hair: thin grey strands hanging over the forehead
    hair = skia.Path()   # thin grey hair plastered to the skull (was a soft blurred oval)
    hair.moveTo(-300, -230); hair.quadTo(-330, -520, 0, -540); hair.quadTo(330, -520, 300, -230)
    hair.quadTo(150, -330, 0, -320); hair.quadTo(-150, -330, -300, -230); hair.close()
    c.drawPath(hair, paint('#6b675f', 1, blur=3))
    r = rng_for(77)
    for k in range(26):
        x0 = -260 + k * 21 + r.random() * 10
        c.drawLine(x0, -380, x0 + r.random() * 30 - 15, -250 + r.random() * 120, paint('#5f5b54', 0.8, stroke=5))
    # sunken sockets (uneven), pinpoint pupils staring into the lens
    for dx, rx, ry, py in ((-120, 78, 66, -40), (125, 66, 82, -30)):
        c.drawOval(skia.Rect(dx - rx - 30, py - ry - 25, dx + rx + 30, py + ry + 35), paint('#3a3631', 0.8, blur=24))
        c.drawOval(skia.Rect(dx - rx, py - ry, dx + rx, py + ry), paint('#030303'))
        c.drawCircle(dx + 6, py + 4, 11, paint('#ffffff'))
        glow(c, dx + 6, py + 4, 40, '#ffffff', 0.3)
    # nose shadow
    c.drawPath(_tri(0, 70, 24, 150), paint('#3a3631', 0.6, blur=10))
    # the grin: a thin dark crescent running past the cheeks
    m = 18 + 90 * open_
    path = skia.Path()
    path.moveTo(-270, 250); path.quadTo(0, 250 + m * 1.6, 270, 235); path.quadTo(0, 250 + m * 0.5, -270, 250)
    c.drawPath(path, paint('#050505'))
    for k in range(9):  # faint vertical creases inside the grin
        x = -160 + k * 40
        c.drawLine(x, 262, x, 262 + m * 0.6, paint('#2a2622', 0.7, stroke=3))
    # cardigan collar
    c.drawRect(skia.Rect(-420, 470, 420, 900), paint('#3e2b1e'))
    if glasses > 0:   # ns04-a: Hale's round glasses, sitting on the wrong face
        for dx, py in ((-120, -40), (125, -30)):
            c.drawCircle(dx, py, 118, paint('#1e1e1e', glasses, stroke=16))
            c.drawCircle(dx - 30, py - 40, 34, paint('#ffffff', 0.18 * glasses, blur=6))
        c.drawLine(-4, -40, 9, -36, paint('#1e1e1e', glasses, stroke=14))
    c.restore()


def _tri(x, y, w, h):
    p = skia.Path()
    p.moveTo(x, y); p.lineTo(x + w, y + h); p.lineTo(x - w * 0.6, y + h); p.close()
    return p


# ---------------------------------------------------------------- door (from the inside, POV)
def office_door(c, t, shake_amt=0.0, handle=0.0, gap_light=0.7, feet=0.0, peephole=True, light=0.35):
    """Wooden door filling the frame. handle: 0..1 lever pressed down. feet: 0..1 shadows in the gap."""
    sx, sy = shake(t, shake_amt * 14)
    c.save()
    c.translate(sx, sy)
    c.drawRect(FULL, paint('#0b0a09'))
    x0, x1, y0, y1 = 170, 910, 160, 1700
    c.drawRect(skia.Rect(x0 - 40, y0 - 40, x1 + 40, y1), paint('#1a140f'))          # frame
    d = skia.Paint()
    d.setShader(lin_shader(x0, 0, x1, 0, [mix('#000000', '#5a3a22', light), mix('#000000', '#4a2f1b', light * 0.8)]))
    c.drawRect(skia.Rect(x0, y0, x1, y1), d)
    for (a, b, cc, dd) in ((230, 240, 850, 860), (230, 960, 850, 1620)):            # panels
        c.drawRect(skia.Rect(a, b, cc, dd), paint(mix('#000000', '#2a1a0e', light * 1.5), 1, stroke=10))
    r = rng_for(301)
    for k in range(30):                                                             # grain
        xx = x0 + r.random() * (x1 - x0)
        c.drawLine(xx, y0, xx + r.random() * 6 - 3, y1, paint('#000000', 0.12, stroke=2 + r.random() * 3))
    # gap under the door
    c.drawRect(skia.Rect(x0, y1 - 6, x1, y1 + 14), paint('#ffd9a0', gap_light))
    glow(c, 540, y1 + 40, 380, '#ffd9a0', 0.3 * gap_light)
    if feet > 0:
        for fx in (430, 640):
            c.drawRect(skia.Rect(fx - 70 * feet, y1 - 6, fx + 70 * feet, y1 + 14), paint('#000000', 0.95))
    c.drawRect(skia.Rect(-400, y1 + 14, W + 400, H + 400), paint('#0e0c0b'))
    # peephole
    if peephole:
        c.drawCircle(540, 700, 26, paint('#c9a24a', light * 2))
        c.drawCircle(540, 700, 14, paint('#050505'))
    # lever handle
    hx, hy = 820, 1000
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(hx - 34, hy - 110, hx + 34, hy + 110), 14, 14),
                paint(mix('#000000', '#9a8a6a', light * 2)))
    c.save(); c.translate(hx, hy); c.rotate(-180 + 32 * handle)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-14, -14, 200, 14), 12, 12), paint(mix('#000000', '#d8c08a', light * 2.2)))
    c.restore()
    # deadbolt + chain
    c.drawCircle(820, 820, 30, paint(mix('#000000', '#9a8a6a', light * 2)))
    c.drawLine(560, 560, 790, 600, paint(mix('#000000', '#b8b0a0', light * 2), 1, stroke=6))
    c.restore()


# ---------------------------------------------------------------- CCTV / glitch / peephole post-effects
def cctv(c, t, label='CAM 04  HALLWAY', stamp='03:00:00', rec=True):
    p = skia.Paint()
    p.setBlendMode(skia.BlendMode.kSaturation)
    p.setColor(col('#808080'))
    c.drawRect(FULL, p)
    c.drawRect(FULL, paint('#3cff9a', 0.06, blend=skia.BlendMode.kOverlay))
    for y in range(0, H, 6):
        c.drawLine(0, y, W, y, paint('#000000', 0.12, stroke=2, cap=False))
    band = (t * 380) % (H + 300) - 150
    c.drawRect(skia.Rect(0, band, W, band + 70), paint('#ffffff', 0.05))
    f = skia.Font(FONT, 64)
    c.drawString(label, 60, 1265, f, paint('#e8e8e8', 0.85))
    c.drawString(stamp, W - 60 - f.measureText(stamp), 1265, f, paint('#e8e8e8', 0.85))
    if rec and int(t * 2) % 2 == 0:
        c.drawCircle(76, 210, 16, paint(RED))
        c.drawString('REC', 104, 232, skia.Font(FONT, 64), paint('#e8e8e8', 0.85))
    for (x, y, dx, dy) in ((40, 140, 1, 1), (W - 40, 140, -1, 1), (40, 1520, 1, -1), (W - 40, 1520, -1, -1)):
        c.drawLine(x, y, x + 70 * dx, y, paint('#e8e8e8', 0.7, stroke=5))
        c.drawLine(x, y, x, y + 70 * dy, paint('#e8e8e8', 0.7, stroke=5))


_RED_M = [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0]
_CYAN_M = [0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0]


def glitch(c, t, amt, seed=0):
    """RGB split + displaced slices of what is already on the canvas. Call with no transform active."""
    if amt <= 0.02:
        return
    surf = c.getSurface()
    if surf is None:
        return
    img = surf.makeImageSnapshot()
    r = rng_for(int(t * 30) * 7 + seed)
    for m, dx in ((_RED_M, -18 * amt), (_CYAN_M, 18 * amt)):
        p = skia.Paint()
        p.setColorFilter(skia.ColorFilters.Matrix(m))
        p.setBlendMode(skia.BlendMode.kScreen)
        p.setAlphaf(min(1.0, 0.6 * amt))
        c.drawImage(img, dx, 0, skia.SamplingOptions(), p)
    for k in range(int(3 + 7 * amt)):
        y = r.random() * H
        h = 12 + r.random() * 110 * amt
        dx = (r.random() - 0.5) * 220 * amt
        c.save()
        c.clipRect(skia.Rect(0, y, W, y + h))
        c.drawImage(img, dx, 0)
        c.restore()


def peephole_mask(c, cx=540, cy=820, r=400):
    """Black out everything outside the round peephole lens, with a brass ring and lens vignette."""
    path = skia.Path()
    path.addRect(FULL)
    path.addCircle(cx, cy, r)
    path.setFillType(skia.PathFillType.kEvenOdd)
    c.drawPath(path, paint('#020202'))
    p = skia.Paint()
    p.setShader(rad_shader(cx, cy, r, [('#000000', 0.0), ('#000000', 0.0), ('#000000', 0.85)], [0, 0.62, 1]))
    c.drawCircle(cx, cy, r, p)
    c.drawCircle(cx, cy, r + 10, paint('#6a5a3a', 0.8, stroke=18))
    c.drawCircle(cx - r * 0.35, cy - r * 0.4, r * 0.25, paint('#ffffff', 0.05, blur=20))


# ---------------------------------------------------------------- exterior + props
def neon_text(c, s, x, y, size, colr, on=1.0, center=True):
    f = skia.Font(FONT, size)
    if center:
        x -= f.measureText(s) / 2
    if on > 0.05:
        c.drawString(s, x, y, f, paint(colr, 0.55 * on, blur=size * 0.18))
        c.drawString(s, x, y, f, paint(colr, 0.35 * on, blur=size * 0.45))
    c.drawString(s, x, y, f, paint(mix('#1a1a1a', '#ffffff', 0.15 + 0.85 * on), 1, stroke=size * 0.05))
    c.drawString(s, x, y, f, paint(mix('#2a1515', colr, on), 1))


def note(c, x, y, ang, sc, lines, a=1.0, tape=True):
    """A taped sheet of lined paper; lines = [(text, size, colour), ...] drawn top-down."""
    c.save()
    c.translate(x, y); c.rotate(ang); c.scale(sc, sc)
    c.save(); c.translate(16, 24); c.drawRect(skia.Rect(-300, -400, 300, 400), paint('#000000', 0.55 * a, blur=22))
    c.restore()
    c.drawRect(skia.Rect(-300, -400, 300, 400), paint('#e6dfcf', a))
    for k in range(14):
        yy = -300 + k * 52
        c.drawLine(-290, yy, 290, yy, paint('#7fa3c8', 0.35 * a, stroke=2))
    c.drawLine(-230, -400, -230, 400, paint('#d06060', 0.4 * a, stroke=2))
    yy = -330
    for txt, size, colr in lines:
        f = skia.Font(FONT, size)
        c.drawString(txt, -215, yy + size * 0.8, f, paint(colr, a))
        yy += size * 1.05 + 6
    if tape:
        for tx in (-260, 260):
            c.save(); c.translate(tx, -395); c.rotate(-35 if tx < 0 else 35)
            c.drawRect(skia.Rect(-70, -22, 70, 22), paint('#e8e2c0', 0.75 * a))
            c.restore()
    c.restore()


# ================================================================ added for ns02 (vote card, keys, Room 9, phone, monitor)
RULES_NOTE = [("NIGHT SHIFT RULES", 70, '#141414'),
              ("1. NEVER OPEN THE OFFICE", 46, '#1b1b1b'), ("    DOOR AFTER 3 A.M.", 46, '#1b1b1b'),
              ("2. ROOM 9 IS EMPTY. IF ITS", 46, '#1b1b1b'), ("    LIGHT IS ON, DON'T LOOK.", 46, '#1b1b1b'),
              ("3. IF SOMEONE SAYS YOUR", 46, '#1b1b1b'), ("    NAME, DON'T ANSWER.", 46, '#1b1b1b'),
              ("", 20, '#000000'),
              ("- HALE", 52, '#1b1b1b'),
              ("", 30, '#000000'),
              ("P.S. I ALWAYS HAVE MY KEY.", 44, '#9a1a1a')]


def rules_focus(c, t, lt, rule_rows=(3, 4), dur=2.0, seed=301):
    """The rules note on the desk, flashlight settling on the given rows (indices into RULES_NOTE), others dimmed red."""
    rows = [(txt, sz, ('#b01818' if i in rule_rows else colr)) for i, (txt, sz, colr) in enumerate(RULES_NOTE)]
    c.save()
    k = ease_out(seg(lt, 0, 0.5))
    zoom(c, 1.7 - 0.25 * k + 0.03 * lt, 540, 820)
    c.drawRect(FULL, paint('#17110d'))
    r = rng_for(seed)
    for i in range(40):
        y = i * 52 + r.random() * 20
        c.drawLine(-100, y, W + 100, y + r.random() * 30 - 15, paint('#22180f', 0.9, stroke=4))
    note(c, 540, 900, -2.5, 1.12, rows)
    c.restore()
    # flashlight centred on the rule rows
    ry = 900 - 330 * 1.12 + sum(sz * 1.05 + 6 for _, sz, _ in RULES_NOTE[:rule_rows[0]]) * 1.12
    ry = 820 + (ry - 820) * (1.7 - 0.25 * k)
    darkness(c, 520 + 15 * math.sin(t * 2), ry + 30, 420, dark=0.9)


def zoom(c, z, cx, cy):
    c.translate(cx, cy); c.scale(z, z); c.translate(-cx, -cy)


def ask_now(c, t, lt, text='A OR B? COMMENT NOW'):
    """Top banner shown at the jump scare (growth rule 10)."""
    a = ease_out(seg(lt, 0.0, 0.15))
    pulse = 1 + 0.06 * math.sin(t * 10)
    f = skia.Font(FONT, 104)
    w = f.measureText(text)
    c.save()
    c.translate(540, 245); c.scale(pulse * (0.8 + 0.2 * a), pulse * (0.8 + 0.2 * a)); c.rotate(-2)
    rr = skia.RRect.MakeRectXY(skia.Rect(-w / 2 - 34, -86, w / 2 + 34, 44), 18, 18)
    c.drawRRect(rr, paint('#000000', 0.6 * a, blur=14))
    c.drawRRect(rr, paint('#c41212', 0.95 * a))
    c.drawRRect(rr, paint('#ffffff', 0.9 * a, stroke=5))
    c.drawString(text, -w / 2, 18, f, paint('#ffffff', a))
    c.restore()


def vote_option(c, y, letter, label, fill, a, pulse=1.0, size=96):
    c.save()
    c.translate(540, y + 70); c.scale(pulse, pulse); c.translate(-540, -(y + 70))
    rr = skia.RRect.MakeRectXY(skia.Rect(110, y, 970, y + 140), 26, 26)
    c.drawRRect(rr, paint('#000000', 0.55 * a, blur=16))
    c.drawRRect(rr, paint(fill, 0.92 * a))
    c.drawRRect(rr, paint('#ffffff', 0.9 * a, stroke=5))
    f1 = skia.Font(FONT, 120)
    c.drawString(letter, 150, y + 117, f1, paint('#ffffff', a))
    c.drawLine(250, y + 22, 250, y + 118, paint('#ffffff', 0.7 * a, stroke=4))
    f2 = skia.Font(FONT, size)
    c.drawString(label, 285, y + 106, f2, paint('#ffffff', a))
    c.restore()


def vote_card(c, t, lt, question, a_label, b_label, next_ep, footer=None):
    """Overlay: question, A (red) / B (dark) option cards, 'COMMENT A OR B · YOU DECIDE EP n'. Draw over a dark bg."""
    c.drawRect(FULL, paint('#000000', 0.35))
    al = ease(seg(lt, 0.0, 0.3))
    y = 470
    for ln in question.split('\n'):
        f = skia.Font(FONT, 92)
        c.drawString(ln, 540 - f.measureText(ln) / 2 + 4, y + 6, f, paint('#000000', 0.6 * al, blur=6))
        c.drawString(ln, 540 - f.measureText(ln) / 2, y, f, paint('#ffffff', al))
        y += 96
    y0 = y - 6
    pa = 1 + 0.04 * math.sin(t * 6) * (lt > 1.2)
    vote_option(c, y0, 'A', a_label, '#7a1010', ease_out(seg(lt, 0.15, 0.45)), pa)
    vote_option(c, y0 + 200, 'B', b_label, '#1c1c22', ease_out(seg(lt, 0.45, 0.75)), 2 - pa)
    f3 = skia.Font(FONT, 64)
    s_ = footer or ('COMMENT  A  OR  B  ·  YOU DECIDE EP %d' % next_ep)
    c.drawString(s_, 540 - f3.measureText(s_) / 2, y0 + 460, f3, paint(RED, ease(seg(lt, 0.9, 1.3))))


def offscreen(fn, *a, **k):
    """Draw fn(canvas, ...) on a fresh full-size surface and return the image (for monitors / picture-in-picture)."""
    s = skia.Surface.MakeRaster(skia.ImageInfo.Make(W, H, skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType))
    cc = s.getCanvas()
    cc.clear(skia.ColorBLACK)
    fn(cc, *a, **k)
    return s.makeImageSnapshot()


# ---------------------------------------------------------------- Hale's key ring (the missing Room 9 key)
def key_ring(c, x, y, sc, t, light=1.0, missing=9, n=12):
    """Brass ring lying on the carpet with numbered keys fanned out below it; key `missing` is gone (empty gap)."""
    c.save()
    c.translate(x, y); c.scale(sc, sc)
    L = lambda h: mix('#000000', h, light)
    c.drawCircle(0, 0, 120, paint('#000000', 0.5, blur=18))
    c.drawCircle(0, 0, 110, paint(L('#b8913a'), 1, stroke=16))
    c.drawCircle(-30, -40, 60, paint('#fff1c0', 0.15 * light, blur=20))
    for i in range(1, n + 1):
        ang = math.radians(198 + (i - 1) * (144 / (n - 1)))   # fan below the ring, left to right
        ax, ay = 110 * math.cos(ang), -110 * math.sin(ang)
        dx, dy = math.cos(ang), -math.sin(ang)
        rot = math.degrees(math.atan2(dy, dx)) - 90 + 4 * math.sin(t * 2 + i)
        c.save()
        c.translate(ax, ay); c.rotate(rot)
        c.drawCircle(0, 18, 16, paint(L('#8a6a2a'), 1, stroke=5))
        if i != missing:
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-26, 34, 26, 90), 12, 12), paint(L('#c9a24a')))
            c.drawCircle(0, 58, 9, paint('#000000', 0.7))
            c.drawRect(skia.Rect(-9, 88, 9, 200), paint(L('#c9a24a')))
            for k in range(3):
                c.drawRect(skia.Rect(9, 150 + k * 16, 22, 160 + k * 16), paint(L('#c9a24a')))
            ty = 232
        else:
            ty = 70     # the key is gone; only its paper tag is left on the split ring
            c.drawLine(0, 34, 0, ty - 30, paint(L('#8a6a2a'), 1, stroke=4))
        # paper tag with the room number, kept upright so 6 and 9 can't be confused
        c.save(); c.translate(0, ty); c.rotate(-rot)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-34, -30, 34, 30), 8, 8), paint(L('#e6dfcf' if i != missing else '#f2ead8')))
        if i == missing:
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-34, -30, 34, 30), 8, 8), paint(L('#b01818'), 1, stroke=4))
        f = skia.Font(FONT, 46)
        s_ = str(i)
        c.drawString(s_, -f.measureText(s_) / 2, 17, f, paint(L('#2a1a10')))
        c.restore()
        c.restore()
    c.restore()


def key_ring_gap(x, y, sc, missing=9, n=12):
    """Canvas position of the missing key's tag (for zooming onto the clue)."""
    ang = math.radians(198 + (missing - 1) * (144 / (n - 1)))
    return x + sc * (110 + 70) * math.cos(ang), y - sc * (110 + 70) * math.sin(ang)


# ---------------------------------------------------------------- Room 9's door, close
def room_door(c, t, num='9', ajar=0.0, inner=1.0, shadow=None, light=0.3, shake_amt=0.0):
    """A motel room door filling the frame (from the hallway). ajar 0..1 opens a slit of warm light on the right edge;
    inner = light inside the room (0 = dark); shadow = 0..1 position of something crossing the slit (None = nothing)."""
    sx, sy = shake(t, shake_amt * 14)
    c.save(); c.translate(sx, sy)
    c.drawRect(FULL, paint(mix('#000000', WALL, light * 0.9)))
    for k in range(12):   # wallpaper stripes
        c.drawLine(k * 100 + 30, -400, k * 100 + 30, H + 400, paint('#000000', 0.12, stroke=14))
    x0, x1, y0, y1 = 200, 880, 150, 1720
    c.drawRect(skia.Rect(x0 - 50, y0 - 50, x1 + 50, y1), paint(mix('#000000', '#1a120c', light * 2)))
    gap = 260 * ajar
    # warm slit
    if gap > 1:
        glow(c, x1 - gap / 2, 900, 700, '#ffcf7a', 0.35 * inner)
        c.drawRect(skia.Rect(x1 - gap, y0, x1, y1), paint(mix('#140c06', '#ffcf7a', inner)))
        if shadow is not None:
            sxp = x1 - gap + gap * shadow
            c.drawRect(skia.Rect(sxp - 60, y0, sxp + 60, y1), paint('#000000', 0.9 * inner, blur=10))
        # light on the carpet
        p = skia.Path(); p.moveTo(x1 - gap, y1); p.lineTo(x1, y1); p.lineTo(x1 + 300, H + 300); p.lineTo(x1 - gap - 200, H + 300)
        p.close()
        c.drawPath(p, paint('#ffcf7a', 0.25 * inner, blur=20))
    d = skia.Paint()
    d.setShader(lin_shader(x0, 0, x1, 0, [mix('#000000', '#4a2f1b', light), mix('#000000', '#3a2414', light * 0.8)]))
    c.drawRect(skia.Rect(x0, y0, x1 - gap, y1), d)
    for (a, b, cc, dd) in ((260, 230, 820 - gap, 820), (260, 940, 820 - gap, 1640)):
        if cc > a + 20:
            c.drawRect(skia.Rect(a, b, cc, dd), paint(mix('#000000', '#24160b', light * 1.5), 1, stroke=10))
    # brass number plate
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(440, 380, 640, 640), 20, 20), paint(mix('#000000', '#8a6a2a', light * 2.2)))
    f = skia.Font(FONT, 230)
    c.drawString(num, 540 - f.measureText(num) / 2, 600, f, paint(mix('#000000', '#e8c46a', light * 2.4)))
    # knob
    kx = x1 - gap - 80
    c.drawCircle(kx, 1000, 34, paint(mix('#000000', '#c9a24a', light * 2.2)))
    c.drawRect(skia.Rect(-400, y1, W + 400, H + 400), paint(mix('#000000', CARPET, light * 1.2)))
    c.restore()


# ---------------------------------------------------------------- the office desk phone
def desk_phone(c, x, y, sc, t, ring=0.0, lcd='ROOM 9', lcd_on=1.0, lifted=0.0, light=0.6):
    """Old beige desk phone, top-down-ish 3/4 view. ring 0..1 makes the receiver rattle. lifted 0..1 removes it."""
    L = lambda h: mix('#000000', h, light)
    c.save(); c.translate(x, y); c.scale(sc, sc)
    jx, jy = shake(t, 6 * ring, freq=40)
    c.drawOval(skia.Rect(-330, 120, 330, 230), paint('#000000', 0.6, blur=20))
    base = skia.Path()
    base.moveTo(-300, 180); base.lineTo(300, 180); base.lineTo(240, -120); base.lineTo(-240, -120); base.close()
    c.drawPath(base, paint(L('#cfc3a8')))
    c.drawPath(base, paint('#000000', 0.25, stroke=6))
    # keypad
    for r_ in range(4):
        for k in range(3):
            bx, by = -150 + k * 70, -10 + r_ * 44
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(bx - 26, by - 16, bx + 26, by + 16), 6, 6), paint(L('#e8dfca')))
    # LCD
    c.drawRect(skia.Rect(60, -40, 250, 40), paint('#0c140c'))
    if lcd_on > 0:
        c.drawRect(skia.Rect(60, -40, 250, 40), paint('#9cff8a', 0.18 * lcd_on))
        f = skia.Font(FONT, 52)
        c.drawString(lcd, 155 - f.measureText(lcd) / 2, 20, f, paint('#b8ff9a', lcd_on))
        glow(c, 155, 0, 140, '#9cff8a', 0.2 * lcd_on)
    # ring light
    if ring > 0 and int(t * 8) % 2 == 0:
        c.drawCircle(-230, -60, 16, paint(RED))
        glow(c, -230, -60, 60, RED, 0.6)
    # receiver in the cradle
    if lifted < 1:
        c.save(); c.translate(jx, jy - 300 * lifted); c.rotate(-3 * ring * math.sin(t * 50))
        rcv = skia.Path()
        rcv.addRRect(skia.RRect.MakeRectXY(skia.Rect(-300, -240, 300, -150), 40, 40))
        c.drawPath(rcv, paint(L('#bfb399')))
        for ex in (-250, 250):
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(ex - 70, -270, ex + 70, -130), 50, 50), paint(L('#b3a68b')))
        c.drawPath(rcv, paint('#000000', 0.25, stroke=5))
        c.restore()
    # coiled cord
    for k in range(14):
        c.drawCircle(-300 - k * 8, -150 + k * 22, 18, paint(L('#a89c82'), 1, stroke=5))
    c.restore()


# ---------------------------------------------------------------- CRT security monitor on the desk
def crt(c, t, img, x0=110, y0=360, x1=970, y1=1060, light=0.5):
    """An old monitor filling most of the frame; img (full-frame image, already cctv()'d) is shown on its screen.
    With CRT_FULL the feed fills the whole frame instead (no bezel), lifted by CRT_LIFT."""
    if CRT_FULL:
        c.drawRect(FULL, paint('#050505'))
        c.drawImageRect(img, skia.Rect(0, 0, W, H), skia.Rect(-60, -CRT_LIFT - 40, W + 60, H - CRT_LIFT + 40),
                        skia.SamplingOptions(skia.FilterMode.kLinear))
        p = skia.Paint()
        p.setShader(rad_shader(W / 2, H / 2 - CRT_LIFT, H * 0.62, [('#000000', 0.0), ('#000000', 0.0), ('#000000', 0.55)],
                               [0, 0.6, 1]))
        c.drawRect(FULL, p)
        c.drawRect(FULL, paint('#9cffc8', 0.03))
        return
    c.drawRect(FULL, paint('#0b0908'))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x0 - 70, y0 - 70, x1 + 70, y1 + 150), 40, 40),
                paint(mix('#000000', '#3b3a36', light)))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x0 - 70, y0 - 70, x1 + 70, y1 + 150), 40, 40), paint('#000000', 0.4, stroke=6))
    scr = skia.RRect.MakeRectXY(skia.Rect(x0, y0, x1, y1), 50, 50)
    c.save()
    c.clipRRect(scr, True)
    sw, sh = x1 - x0, y1 - y0
    # crop the source to the screen's aspect around the middle of the frame
    ch = W * sh / sw
    src = skia.Rect(0, 900 - ch / 2, W, 900 + ch / 2)
    c.drawImageRect(img, src, skia.Rect(x0, y0, x1, y1), skia.SamplingOptions(skia.FilterMode.kLinear))
    p = skia.Paint()
    p.setShader(rad_shader((x0 + x1) / 2, (y0 + y1) / 2, sw * 0.75, [('#000000', 0.0), ('#000000', 0.0), ('#000000', 0.7)],
                           [0, 0.55, 1]))
    c.drawRect(skia.Rect(x0, y0, x1, y1), p)
    c.drawRect(skia.Rect(x0, y0, x1, y1), paint('#9cffc8', 0.04))
    c.restore()
    c.drawRRect(scr, paint('#000000', 0.8, stroke=10))
    glow(c, (x0 + x1) / 2, (y0 + y1) / 2, sw * 0.8, '#bfe8ff', 0.12)
    c.drawCircle(x1 - 10, y1 + 80, 12, paint('#3cff6a', 0.8))


# ---------------------------------------------------------------- Room 9 from its ceiling camera
def room9_cam(c, t, swing=1.0, fig=0.0, lamp=1.0):
    """Motel room seen from a high corner: bed, nightstand, lamp on, phone receiver hanging off the stand on its cord.
    lamp 0..1: the bedside lamp (0 = the room goes dark)."""
    c.drawRect(FULL, paint('#2a2418'))
    # floor (perspective)
    p = skia.Path(); p.moveTo(-200, 1500); p.lineTo(1280, 1500); p.lineTo(900, 820); p.lineTo(180, 820); p.close()
    c.drawPath(p, paint('#3a1e16'))
    c.drawRect(skia.Rect(180, 420, 900, 820), paint('#4b4a36'))                    # back wall
    q = skia.Path(); q.moveTo(-200, 260); q.lineTo(180, 420); q.lineTo(180, 820); q.lineTo(-200, 1500); q.close()
    c.drawPath(q, paint('#3e3d2c'))
    q = skia.Path(); q.moveTo(1280, 260); q.lineTo(900, 420); q.lineTo(900, 820); q.lineTo(1280, 1500); q.close()
    c.drawPath(q, paint('#424130'))
    # bed
    c.drawRect(skia.Rect(300, 560, 780, 700), paint('#2a1a10'))                      # headboard
    b = skia.Path(); b.moveTo(280, 700); b.lineTo(800, 700); b.lineTo(900, 1180); b.lineTo(180, 1180); b.close()
    c.drawPath(b, paint('#8a8270'))
    c.drawRect(skia.Rect(330, 700, 520, 780), paint('#d8d2c0')); c.drawRect(skia.Rect(560, 700, 750, 780), paint('#d8d2c0'))
    c.drawRect(skia.Rect(180, 1180, 900, 1240), paint('#5a5240'))
    # nightstand + lamp
    c.drawRect(skia.Rect(820, 720, 960, 900), paint('#2a1a10'))
    c.drawRect(skia.Rect(860, 620, 900, 720), paint('#1a120c'))
    lp_ = skia.Path(); lp_.moveTo(830, 560); lp_.lineTo(930, 560); lp_.lineTo(960, 640); lp_.lineTo(800, 640); lp_.close()
    c.drawPath(lp_, paint(mix('#3a3428', '#f2deb0', lamp)))
    glow(c, 880, 620, 520, '#ffd27a', 0.55 * lamp)
    # phone on the stand, receiver hanging on its coiled cord, swinging
    c.drawRect(skia.Rect(890, 690, 950, 720), paint('#cfc3a8'))
    ang = 0.35 * swing * math.sin(t * 2.6)
    rx, ry = 920 + 260 * math.sin(ang), 720 + 260 * math.cos(ang)
    for k in range(12):
        u = k / 11
        c.drawCircle(lerp(920, rx, u), lerp(720, ry, u), 8, paint('#a89c82', 1, stroke=3))
    c.save(); c.translate(rx, ry); c.rotate(math.degrees(-ang) + 90)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-70, -18, 70, 18), 14, 14), paint('#bfb399'))
    c.restore()
    if fig > 0:
        from characters import visitor as _v
        _v(c, 540, 1300, 1150, t, view='front', light=0.6, alpha=fig, rim_a=0.3)
    if lamp < 1:
        c.drawRect(FULL, paint('#000000', 0.82 * (1 - lamp)))



# ================================================================ added for ns03 (lot, car, lock, chain, torn note, LCD)
def _poly(c, pts, p):
    path = skia.Path(); path.moveTo(*pts[0]); [path.lineTo(*q) for q in pts[1:]]; path.close()
    c.drawPath(path, p)


def car(c, x, y, sc, t, head=1.0, light=0.5, shadow=1.0):
    """Boxy old sedan seen from the front-left 3/4; (x, y) = middle of the front bumper on the ground."""
    L = lambda h: mix('#000000', h, light)
    c.save(); c.translate(x, y); c.scale(sc, sc)
    if shadow > 0:
        c.drawOval(skia.Rect(-260, -30, 520, 60), paint('#000000', 0.75 * shadow, blur=18))
    _poly(c, [(-230, -40), (230, -40), (480, -70), (480, -200), (230, -190), (-230, -190)], paint(L('#2b3036')))   # body
    _poly(c, [(230, -40), (480, -70), (480, -200), (230, -190)], paint(L('#22262b')))                              # side
    _poly(c, [(-170, -190), (170, -190), (130, -300), (-130, -300)], paint(L('#1b1e22')))                          # cabin front
    _poly(c, [(-150, -200), (150, -200), (118, -288), (-118, -288)], paint(mix('#0b1016', '#4a6070', light * 0.5)))  # windscreen
    _poly(c, [(170, -190), (420, -195), (380, -290), (130, -300)], paint(L('#1f2328')))                            # roof side
    c.drawRect(skia.Rect(-230, -70, 230, -40), paint(L('#8a8d90')))                                                # bumper
    for wx in (-170, 170, 420):
        c.drawOval(skia.Rect(wx - 45, -60, wx + 45, 0), paint('#0b0b0b'))
    for hx in (-170, 170):
        c.drawOval(skia.Rect(hx - 42, -140, hx + 42, -96), paint(mix('#3a3a30', '#fff6d8', head)))
        if head > 0.05:
            glow(c, hx, -118, 220, '#fff6d8', 0.6 * head)
    c.restore()
    if head > 0.05:   # beams on the asphalt
        for hx in (-170, 170):
            p = skia.Paint(AntiAlias=True)
            p.setShader(rad_shader(x + hx * sc, y + 40 * sc, 700 * sc, [('#fff6d8', 0.35 * head), ('#fff6d8', 0.0)]))
            _poly(c, [(x + (hx - 30) * sc, y - 100 * sc), (x + (hx + 30) * sc, y - 100 * sc),
                      (x + (hx + 420) * sc, y + 700 * sc), (x + (hx - 420) * sc, y + 700 * sc)], p)


def motel_front(c, t, cam_y=0.0, vacancy=1.0, light=1.0, dawn=0.0):
    """Night exterior: dark sky, the long low motel with lit doors, the red WREN MOTEL neon and a green VACANCY sign.
    dawn 0..1 (ns07): the sky goes deep blue with a pale peach horizon behind the building."""
    sky(c, mix('#020308', '#24365e', dawn), mix('#0b1220', '#e8b48a', dawn), 0, 1100)
    if dawn > 0:
        glow(c, 200, 700, 900, '#ffd2a0', 0.35 * dawn)
    c.save(); c.translate(0, cam_y)
    # building
    c.drawRect(skia.Rect(-400, 700, W + 400, 1120), paint(mix('#000000', '#2a2a22', light)))
    c.drawRect(skia.Rect(-400, 660, W + 400, 710), paint(mix('#000000', '#3a2a1a', light)))
    for k in range(9):
        dx = -260 + k * 190
        c.drawRect(skia.Rect(dx, 820, dx + 80, 1110), paint(mix('#000000', '#3a2618', light)))
        if k % 3 == 1:
            glow(c, dx + 130, 780, 70, '#ffd27a', 0.35 * light)
            c.drawRect(skia.Rect(dx + 110, 860, dx + 170, 940), paint(mix('#000000', '#ffd27a', 0.6 * light)))
    # pole sign
    c.drawRect(skia.Rect(780, 260, 800, 700), paint('#151515'))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(470, 230, 1030, 470), 20, 20), paint('#120c0c'))
    neon_text(c, 'WREN', 750, 340, 120, '#ff3030', on=0.85 + 0.15 * flicker(t, 5))
    neon_text(c, 'MOTEL', 750, 450, 110, '#ff3030', on=0.85 + 0.15 * flicker(t, 6))
    neon_text(c, 'VACANCY', 750, 560, 80, '#3cff6a', on=vacancy)
    c.restore()
    # asphalt
    g = skia.Paint(); g.setShader(lin_shader(0, 1120 + cam_y, 0, H, [mix('#0c0c0e', '#3a3e4c', dawn), mix('#17171a', '#4a4c58', dawn)]))
    c.drawRect(skia.Rect(-400, 1120 + cam_y, W + 400, H + 400), g)
    for k in range(6):
        x0 = -300 + k * 300
        c.drawLine(x0 + 120, 1130 + cam_y, x0 - 200, H + 200, paint('#d8d2b0', 0.18, stroke=10))


def lot_cam(c, t, hale_a=1.0, head=0.8, hale_shadow=0.0):
    """CAM 01 PARKING from a pole: the car parked under a sodium lamp, Mr. Hale standing next to it.
    The car throws a long lamp shadow; Hale's shadow strength is hale_shadow (0 = none: the clue)."""
    c.drawRect(FULL, paint('#0d0d10'))
    lx, ly = 300, 520           # lamp on a pole, top-left
    p = skia.Paint(AntiAlias=True)
    p.setShader(rad_shader(560, 1050, 760, [('#ffb35a', 0.32), ('#ffb35a', 0.0)]))
    c.drawRect(FULL, p)
    for k in range(5):          # parking bays
        x0 = 60 + k * 230
        c.drawLine(x0, 760, x0 - 120, 1500, paint('#d8d2b0', 0.25, stroke=8))
    c.drawRect(skia.Rect(lx - 8, ly, lx + 8, 1150), paint('#1a1a1a'))
    c.drawRect(skia.Rect(lx - 50, ly - 18, lx + 70, ly + 10), paint('#2a2a2a'))
    glow(c, lx + 10, ly + 10, 120, '#ffb35a', 0.9)
    # car shadow away from the lamp
    _poly(c, [(lx - 8, 1150), (lx + 8, 1150), (lx + 330, 1330), (lx + 300, 1345)], paint('#000000', 0.7, blur=4))   # pole shadow
    _poly(c, [(400, 1185), (760, 1150), (1120, 1330), (700, 1400)], paint('#000000', 0.85, blur=10))
    car(c, 520, 1180, 0.85, t, head=head, light=0.55, shadow=0.0)
    hx, hy = 780, 1235
    if hale_shadow > 0:
        _poly(c, [(hx - 30, hy), (hx + 30, hy), (hx + 260, hy + 120), (hx + 200, hy + 140)], paint('#000000', 0.55 * hale_shadow, blur=8))
    if hale_a > 0:
        from characters import hale as _hale
        c.save()
        _hale(c, hx, hy, 330, t, view='front', light=0.7, rim='#ffb35a', rim_a=0.5)
        c.restore()


def deadbolt(c, t, turn=0.0, light=0.5, keys=0.0):
    """Extreme close-up of the office door's brass deadbolt from inside: the thumb-turn rotates by turn*90 degrees."""
    sx, sy = shake(t, 4 * keys, freq=45)
    c.save(); c.translate(sx, sy)
    d = skia.Paint()
    d.setShader(lin_shader(0, 0, W, 0, [mix('#000000', '#5a3a22', light), mix('#000000', '#3e2716', light)]))
    c.drawRect(FULL, d)
    r = rng_for(77)
    for k in range(40):
        xx = r.random() * W
        c.drawLine(xx, -400, xx + r.random() * 10 - 5, H + 400, paint('#000000', 0.12, stroke=3 + r.random() * 5))
    cx, cy = 540, 900
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(cx - 210, cy - 330, cx + 210, cy + 330), 60, 60), paint('#000000', 0.5, blur=20))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(cx - 200, cy - 320, cx + 200, cy + 320), 60, 60), paint(mix('#000000', '#b8913a', light * 1.6)))
    c.drawCircle(cx - 60, cy - 160, 120, paint('#fff1c0', 0.12 * light, blur=30))
    for sy_ in (-250, 250):
        c.drawCircle(cx, cy + sy_, 22, paint(mix('#000000', '#6a5428', light * 1.6)))
        c.drawLine(cx - 16, cy + sy_, cx + 16, cy + sy_, paint('#000000', 0.6, stroke=5))
    c.drawCircle(cx, cy, 150, paint(mix('#000000', '#8a6a2a', light * 1.8)))
    c.save(); c.translate(cx, cy); c.rotate(90 * turn)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-46, -170, 46, 170), 40, 40), paint('#000000', 0.5, blur=10))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-40, -160, 40, 160), 36, 36), paint(mix('#000000', '#d8b45a', light * 1.8)))
    c.drawLine(-18, -130, -18, 130, paint('#fff1c0', 0.35 * light, stroke=8))
    c.restore()
    c.restore()


def door_chain_gap(c, t, ajar=0.0, face=0.0, lt=0.0, light=0.35, hall=0.6):
    """The office door forced open a few inches against its chain; dim hallway in the gap; face (0..1) pressed in it."""
    x0, x1 = 170, 910
    gap = 230 * ajar
    sx, sy = shake(lt, 10 * ajar * math.exp(-lt * 5))
    c.save(); c.translate(sx, sy)
    c.save()
    c.translate(x0, 0); c.scale(1 - gap / (x1 - x0), 1); c.translate(-x0, 0)
    office_door(c, t, light=light, gap_light=0.0, peephole=True)
    c.restore()
    if gap > 1:
        gx0, gx1 = x1 - gap, x1 + 20
        c.save(); c.clipRect(skia.Rect(gx0, 160, gx1, 1700))
        c.drawRect(skia.Rect(gx0, 120, gx1, 1740), paint(mix('#000000', WALL, 0.35 * hall * (0.6 + 0.4 * flicker(t, 13, dead=0.3)))))
        glow(c, (gx0 + gx1) / 2, 500, 400, '#e8f5d0', 0.25 * hall)
        if face > 0:
            scare_face(c, (gx0 + gx1) / 2 + 20, 820, lerp(0.45, 0.62, face) + 0.02 * lt, t, open_=ease(seg(lt, 0.1, 0.9)), tilt=-4)
        c.restore()
        c.drawRect(skia.Rect(gx0 - 26, 160, gx0, 1700), paint(mix('#000000', '#2a1a0e', light * 2)))   # door edge
        # the chain, pulled taut across the gap
        cy0 = 600
        n = 9
        for k in range(n + 1):
            u = k / n
            px, py = lerp(gx0 - 10, gx1 + 10, u), cy0 + 8 * math.sin(u * math.pi) * (1 - ajar)
            c.drawOval(skia.Rect(px - 18, py - 10, px + 18, py + 10), paint(mix('#000000', '#c8c0b0', light * 2.2), 1, stroke=6))
    c.drawRect(skia.Rect(x1 + 20, 120, W + 400, 1740), paint('#0b0a09'))
    c.restore()


def torn_note(c, x, y, ang, sc, lines, a=1.0):
    """The torn-off bottom half of Hale's note: lined paper with a ragged top edge."""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(sc, sc)
    r = rng_for(909)
    pts = [(-300, -160)]
    for k in range(1, 16):
        pts.append((-300 + k * 40, -160 + (r.random() - 0.5) * 40))
    pts += [(300, -160), (300, 200), (-300, 200)]
    path = skia.Path(); path.moveTo(*pts[0]); [path.lineTo(*q) for q in pts[1:]]; path.close()
    c.save(); c.translate(14, 20); c.drawPath(path, paint('#000000', 0.55 * a, blur=20)); c.restore()
    c.drawPath(path, paint('#e6dfcf', a))
    for k in range(7):
        yy = -120 + k * 52
        c.drawLine(-290, yy, 290, yy, paint('#7fa3c8', 0.35 * a, stroke=2))
    c.drawLine(-230, -160, -230, 200, paint('#d06060', 0.4 * a, stroke=2))
    yy = -140
    for txt, size, colr in lines:
        f = skia.Font(FONT, size)
        c.drawString(txt, -215, yy + size * 0.8, f, paint(colr, a))
        yy += size * 1.05 + 6
    c.restore()


def lcd_close(c, t, text, on=1.0, sub=''):
    """The desk phone's caller-ID display filling the frame (green LCD)."""
    c.drawRect(FULL, paint('#0a0907'))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(40, 560, 1040, 1180), 40, 40), paint('#cfc3a8'))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(100, 640, 980, 1100), 20, 20), paint('#0c140c'))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(100, 640, 980, 1100), 20, 20), paint('#9cff8a', 0.16 * on))
    for y in range(650, 1100, 8):
        c.drawLine(100, y, 980, y, paint('#000000', 0.15, stroke=2, cap=False))
    f = skia.Font(FONT, 230)
    w = f.measureText(text)
    c.drawString(text, 540 - w / 2, 900, f, paint('#b8ff9a', 0.3 * on, blur=18))
    c.drawString(text, 540 - w / 2, 900, f, paint('#b8ff9a', on))
    if sub:
        f2 = skia.Font(FONT, 90)
        c.drawString(sub, 540 - f2.measureText(sub) / 2, 1040, f2, paint('#b8ff9a', on))
    glow(c, 540, 870, 520, '#9cff8a', 0.18 * on)


# ================================================================ added for ns04 (the lot on foot, the ignition, fingers, clock,
# under the door, the office window)
def lot_pov(c, t, near=0.0, hale_a=1.0, hale_back=False, bob=0.0, light=0.75, rain_a=0.3, wave=0.0):
    """Eye-level view across the parking lot in the rain: sodium lamp on a pole, Hale's old sedan, Mr. Hale beside it.
    near 0..1 walks the camera toward the car. The car throws a lamp shadow; Hale throws none (the clue)."""
    c.drawRect(FULL, paint('#07080c'))
    sky(c, '#020308', '#0b1220', 0, 900)
    hz = 860 + bob
    g = skia.Paint(); g.setShader(lin_shader(0, hz, 0, H, ['#0c0c0f', '#1d1c1f']))
    c.drawRect(skia.Rect(-400, hz, W + 400, H + 400), g)
    sc = lerp(0.9, 2.2, near)
    gy = hz + lerp(330, 620, near)
    hx_ = lerp(860, 600, near)          # Hale stays in frame; the car sits to his left
    cx = hx_ - 380 * sc
    # sodium lamp
    lx = cx - 430 * sc
    c.drawRect(skia.Rect(lx - 8 * sc, gy - 900 * sc, lx + 8 * sc, gy), paint('#1a1a1a'))
    glow(c, lx + 40 * sc, gy - 900 * sc, 160 * sc, '#ffb35a', 0.9)
    p = skia.Paint(AntiAlias=True)
    p.setShader(rad_shader(cx, gy, 900 * sc, [('#ffb35a', 0.30 * light), ('#ffb35a', 0.0)]))
    c.drawRect(FULL, p)
    for k in range(-3, 5):   # bay lines
        x0 = cx + k * 320 * sc
        c.drawLine(x0, gy - 40 * sc, x0 + (x0 - 540) * 1.6, H + 300, paint('#d8d2b0', 0.16, stroke=6 * sc))
    # car shadow (away from the lamp) + the car
    _poly(c, [(cx - 220 * sc, gy - 20 * sc), (cx + 300 * sc, gy - 30 * sc), (cx + 900 * sc, gy + 160 * sc),
              (cx + 200 * sc, gy + 220 * sc)], paint('#000000', 0.8, blur=12))
    car(c, cx, gy, sc * 0.9, t, head=0.0, light=light * 0.8, shadow=0.0)
    if hale_a > 0:
        from characters import hale as _hale
        hx = hx_
        _hale(c, hx, gy + 30 * sc, 360 * sc, t, view='back' if hale_back else 'front', light=light,
              rim='#ffb35a', rim_a=0.55)
        if wave > 0:   # a raised hand, waving you over
            ang = -40 + 25 * math.sin(t * 9) * wave
            c.save(); c.translate(hx - 56 * sc * 0.36, gy + 30 * sc - 260 * sc * 0.36); c.rotate(ang)
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-10 * sc, -110 * sc, 10 * sc, 0), 8 * sc, 8 * sc),
                        paint(mix('#000000', '#5a3f29', light)))
            c.drawCircle(0, -118 * sc, 13 * sc, paint(mix('#000000', '#d2b49a', light)))
            c.restore()
    # the motel behind is out of shot; rain over everything
    rain(c, t, n=220, a=rain_a, seed=11)


def shadow_check(c, t, beam=1.0, light=0.75):
    """Low close-up of wet asphalt under the lamp: the car's tyre with its long shadow, Mr. Hale's shoes and trouser
    cuffs right beside it with no shadow at all; your flashlight beam sweeps across."""
    g = skia.Paint(); g.setShader(lin_shader(0, 300, 0, H, ['#16151a', '#221f22']))
    c.drawRect(FULL, g)
    r = rng_for(404)
    for k in range(70):   # wet sparkle
        x, y = r.random() * W, 400 + r.random() * 1200
        c.drawCircle(x, y, 2 + r.random() * 3, paint('#ffcf8f', 0.15 + 0.2 * r.random()))
    p = skia.Paint(AntiAlias=True)
    p.setShader(rad_shader(200, 200, 1400, [('#ffb35a', 0.28 * light), ('#ffb35a', 0.0)]))
    c.drawRect(FULL, p)
    # tyre + long shadow (lamp top-left -> shadows fall bottom-right)
    _poly(c, [(160, 820), (330, 800), (900, 1380), (640, 1430)], paint('#000000', 0.85, blur=12))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(80, 420, 340, 840), 60, 60), paint('#0b0b0b'))
    c.drawRect(skia.Rect(60, 280, 380, 460), paint(mix('#000000', '#2b3036', light)))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(140, 520, 280, 740), 40, 40), paint('#3a3a3c', 0.7, stroke=10))
    # lamp light pooled round his feet, so the missing shadow reads
    q0 = skia.Paint(AntiAlias=True)
    q0.setShader(rad_shader(700, 960, 520, [('#ffcf8f', 0.30 * light), ('#ffcf8f', 0.0)]))
    c.drawRect(FULL, q0)
    # Hale's shoes + trouser cuffs: no shadow
    for fx in (600, 790):
        c.drawPath(_shoe(fx, 900), paint('#3a2a1e'))
        c.drawPath(_shoe(fx, 900), paint('#ffcf8f', 0.35, stroke=4))
        c.drawRect(skia.Rect(fx - 58, 300, fx + 58, 880), paint(mix('#000000', '#3a3a40', light)))
        c.drawLine(fx - 40, 300, fx - 46, 870, paint('#000000', 0.3, stroke=6))
        c.drawLine(fx - 58, 870, fx + 58, 870, paint(mix('#000000', '#2a2a30', light), 1, stroke=10))
    # flashlight beam pool
    if beam > 0:
        bx = 520 + 280 * math.sin(t * 1.3)
        q = skia.Paint(AntiAlias=True)
        q.setShader(rad_shader(bx, 1060, 420, [('#fff4d8', 0.32 * beam), ('#fff4d8', 0.0)]))
        c.drawRect(FULL, q)
    rain(c, t, n=120, a=0.22, seed=12, length=40)


def _shoe(x, y):
    p = skia.Path()
    p.moveTo(x - 60, y - 40); p.lineTo(x + 60, y - 40); p.quadTo(x + 90, y + 10, x + 70, y + 40)
    p.lineTo(x - 70, y + 40); p.quadTo(x - 80, y, x - 60, y - 40); p.close()
    return p


def ignition(c, t, swing=1.0, light=0.6, head=0.0):
    """Through the driver's window: dashboard, steering wheel, and a key in the ignition with a paper tag, swinging."""
    c.drawRect(FULL, paint('#050507'))
    # dashboard
    d = skia.Paint(); d.setShader(lin_shader(0, 700, 0, 1300, [mix('#000000', '#2a2622', light), '#0b0a09']))
    _poly(c, [(-200, 760), (1280, 640), (1280, 1500), (-200, 1500)], d)
    for k in range(3):   # gauges
        gx = 220 + k * 170
        c.drawCircle(gx, 820, 70, paint('#0a0a0a'))
        c.drawCircle(gx, 820, 70, paint(mix('#000000', '#8a8070', light), 1, stroke=5))
        c.drawLine(gx, 820, gx + 50 * math.cos(-2.4 + k), 820 + 50 * math.sin(-2.4 + k), paint('#ff6a3a', 0.8, stroke=5))
    # steering wheel
    c.drawCircle(330, 980, 300, paint(mix('#000000', '#1c1a18', light * 1.2), 1, stroke=46))
    c.drawLine(80, 1000, 580, 1000, paint(mix('#000000', '#1c1a18', light * 1.2), 1, stroke=40))
    # ignition + key
    ix, iy = 760, 900
    c.drawCircle(ix, iy, 46, paint(mix('#000000', '#5a5a5a', light * 1.4)))
    c.drawCircle(ix, iy, 18, paint('#0a0a0a'))
    ang = 18 * swing * math.sin(t * 3.1)
    c.save(); c.translate(ix, iy); c.rotate(ang)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-30, -14, 70, 14), 12, 12), paint(mix('#000000', '#d8b45a', light * 1.8)))
    c.drawCircle(70, 0, 34, paint(mix('#000000', '#c9a24a', light * 1.8), 1, stroke=7))
    c.drawLine(70, 34, 60, 160, paint('#8a7a5a', 1, stroke=4))
    c.save(); c.translate(60, 230); c.rotate(-6)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-60, -70, 60, 70), 8, 8), paint('#e6dfcf'))
    f = skia.Font(FONT, 70)
    c.drawString('CAR', -f.measureText('CAR') / 2, 25, f, paint('#2a2a2a'))
    c.restore()
    c.restore()
    glow(c, ix, iy, 260, '#ffd27a', 0.25 * light)
    # window frame + rain streaks on the glass
    c.drawRect(skia.Rect(-400, -400, W + 400, 330), paint('#020203'))
    c.drawRect(skia.Rect(-400, 1500, W + 400, H + 400), paint('#020203'))
    c.drawRect(skia.Rect(0, 330, W, 1500), paint('#6a8aa0', 0.05))
    r = rng_for(66)
    for k in range(40):
        x, y0 = r.random() * W, 330 + r.random() * 900
        c.drawLine(x, y0, x + 6, y0 + 60 + r.random() * 160, paint('#cfe3ff', 0.18, stroke=3))
    if head > 0:
        glow(c, 540, 900, 900, '#fff6d8', 0.3 * head)


def door_fingers(c, t, curl=0.0, push=0.0, light=0.4):
    """Close on the door's edge where it's forced open on the chain: long grey fingers curl round from the hallway side.
    push 0..1 squeezes the gap shut (you throw your weight on it)."""
    ajar = 1.0 - 0.75 * push
    door_chain_gap(c, t, ajar=ajar, face=0.0, lt=1.5, light=light, hall=0.7)
    gx0 = 910 - 230 * ajar
    if curl > 0:
        for k in range(4):
            y = 700 + k * 74 + 10 * math.sin(t * 5 + k)
            ln = (230 - abs(k - 1.3) * 40) * curl
            c.save(); c.translate(gx0 + 20, y); c.rotate(-4 + 3 * k)
            path = skia.Path()   # long, thin, slightly bent grey finger
            path.moveTo(0, -15); path.quadTo(-ln * 0.5, -22, -ln, -8); path.quadTo(-ln - 14, 4, -ln, 12)
            path.quadTo(-ln * 0.5, 18, 0, 15); path.close()
            c.drawPath(path, paint('#000000', 0.5, blur=8))
            c.drawPath(path, paint('#bdb7a8'))
            c.drawPath(path, paint('#3a3631', 0.6, stroke=3))
            for j in (0.33, 0.66):   # knuckles
                c.drawLine(-ln * j, -14, -ln * j + 5, 12, paint('#6a6458', 0.9, stroke=3))
            c.drawOval(skia.Rect(-ln - 4, -8, -ln + 22, 9), paint('#8e877a'))   # nail
            c.restore()
        darkness(c, gx0 - 80, 800, 520, dark=0.5, tint=0.0)


def wall_clock(c, t, h=4, m=0.0, light=0.55):
    """Round office wall clock on the olive wallpaper; second hand ticking."""
    c.drawRect(FULL, paint(mix('#000000', WALL, light)))
    r = rng_for(12)
    for k in range(18):
        x = k * 70 + 20
        c.drawLine(x, -400, x, H + 400, paint('#000000', 0.08, stroke=10))
    cx, cy, R = 540, 860, 360
    c.drawCircle(cx + 14, cy + 22, R + 30, paint('#000000', 0.6, blur=24))
    c.drawCircle(cx, cy, R + 30, paint(mix('#000000', '#2a2420', light * 1.6)))
    c.drawCircle(cx, cy, R, paint(mix('#000000', '#e8e0cc', light * 1.5)))
    for k in range(60):
        a = k * math.pi / 30
        r0 = R - (50 if k % 5 == 0 else 22)
        c.drawLine(cx + r0 * math.sin(a), cy - r0 * math.cos(a), cx + (R - 10) * math.sin(a), cy - (R - 10) * math.cos(a),
                   paint('#1a1a1a', 1, stroke=12 if k % 5 == 0 else 4))
    ha = (h % 12 + m / 60) * math.pi / 6
    ma = m * math.pi / 30
    sa = int(t * 1) * math.pi / 30
    c.drawLine(cx, cy, cx + 190 * math.sin(ha), cy - 190 * math.cos(ha), paint('#111111', 1, stroke=26))
    c.drawLine(cx, cy, cx + 290 * math.sin(ma), cy - 290 * math.cos(ma), paint('#111111', 1, stroke=16))
    c.drawLine(cx, cy, cx + 310 * math.sin(sa), cy - 310 * math.cos(sa), paint(RED, 1, stroke=6))
    c.drawCircle(cx, cy, 20, paint(RED))
    glow(c, cx - 120, cy - 140, 260, '#ffffff', 0.12)


def under_door(c, t, feet=1.0, shadows=1.0, light=0.8, shuffle=0.0):
    """Lying on the carpet, looking at the gap under the office door: a bright strip of hallway light, one pair of shoes
    standing in it, and each shoe throws a shadow across the lit carpet on your side (a real person)."""
    c.drawRect(FULL, paint('#050404'))
    c.drawRect(skia.Rect(-400, -400, W + 400, 880), paint(mix('#000000', '#4a2f1b', 0.35)))     # door bottom
    for k in range(14):
        x = k * 90
        c.drawLine(x, -400, x + 5, 880, paint('#000000', 0.15, stroke=4))
    gy0, gy1 = 880, 960
    c.drawRect(skia.Rect(-400, gy0, W + 400, gy1), paint('#ffd9a0', 0.95 * light))
    g = skia.Paint(); g.setShader(lin_shader(0, gy1, 0, H, [mix('#000000', CARPET, 0.9), '#0a0405']))
    c.drawRect(skia.Rect(-400, gy1, W + 400, H + 400), g)
    # hallway light spilling under the door onto your carpet
    q = skia.Paint(AntiAlias=True)
    q.setShader(rad_shader(540, gy1, 760, [('#ffd9a0', 0.55 * light), ('#ffd9a0', 0.0)]))
    c.drawRect(skia.Rect(-400, gy1, W + 400, H + 400), q)
    r = rng_for(5)
    for k in range(400):   # carpet pile catching the light
        x, y = r.random() * W, gy1 + r.random() * 900
        c.drawCircle(x, y, 3, paint('#ffd9a0', 0.14 * light * max(0, 1 - (y - gy1) / 700)))
    for k, fx in enumerate((400, 660)):
        dx = 12 * shuffle * math.sin(t * 7 + k)
        if feet > 0 and shadows > 0:
            _poly(c, [(fx - 70 + dx, gy1), (fx + 70 + dx, gy1), (fx + 230 + dx * 2, 1460), (fx - 30 + dx * 2, 1460)],
                  paint('#000000', 0.85 * feet * shadows, blur=10))
        if feet > 0:
            sh = skia.Path()   # shoe toes in the gap
            sh.moveTo(fx - 80 + dx, gy1); sh.lineTo(fx - 80 + dx, gy0 + 18); sh.quadTo(fx + dx, gy0 - 4, fx + 80 + dx, gy0 + 18)
            sh.lineTo(fx + 80 + dx, gy1); sh.close()
            c.drawPath(sh, paint('#0a0806', feet))
    glow(c, 540, gy0, 600, '#ffd9a0', 0.25 * light)


def office_window(c, t, face=0.0, lt=0.0, blinds=1.0, light=0.45, dawn=0.0):
    """The office's back window from inside: venetian blinds, the dark lot behind; face 0..1 pressed between the slats."""
    c.drawRect(FULL, paint(mix('#000000', WALL, light)))
    x0, x1, y0, y1 = 120, 960, 300, 1320
    c.drawRect(skia.Rect(x0 - 40, y0 - 40, x1 + 40, y1 + 40), paint(mix('#000000', '#2a2016', light * 1.6)))
    c.drawRect(skia.Rect(x0, y0, x1, y1), paint(mix('#05070b', '#4a6a9a', dawn)))
    glow(c, 300, 1250, 500, '#ffb35a', 0.25 * (1 - dawn))       # the lot lamp far away
    if dawn > 0:   # first light: a pale blue band low on the horizon
        g = skia.Paint(); g.setShader(lin_shader(0, y0, 0, y1, [mix('#05070b', '#3a5480', dawn), mix('#05070b', '#c9d8f0', dawn)]))
        c.drawRect(skia.Rect(x0, y0, x1, y1), g)
        glow(c, 540, y1, 700, '#bcd2ff', 0.35 * dawn)
    if face > 0:
        c.save(); c.clipRect(skia.Rect(x0, y0, x1, y1))
        scare_face(c, 560, 820, lerp(0.55, 0.95, ease_out(face)) + 0.02 * lt, t, open_=ease(seg(lt, 0.1, 0.8)), tilt=-3)
        c.restore()
    n = 22
    for k in range(n):   # slats (pulled half open)
        y = y0 + k * (y1 - y0) / n
        hgt = (y1 - y0) / n * (0.55 * blinds)
        c.drawRect(skia.Rect(x0, y, x1, y + hgt), paint(mix('#000000', '#d8d0b8', light * 1.3)))
        c.drawLine(x0, y + hgt, x1, y + hgt, paint('#000000', 0.4, stroke=3))
    for sx in (x0 + 160, x1 - 160):
        c.drawLine(sx, y0, sx, y1, paint('#bfb59a', 0.6, stroke=4))
    c.drawRect(skia.Rect(x0 - 60, y1 + 40, x1 + 60, y1 + 80), paint(mix('#000000', '#3a2a1a', light * 1.6)))   # sill


# ================================================================ added for ns05 (open doorways, the ceiling tube, the
# office in the dark by flashlight, Hale's keys on the hall carpet, Hale close)
def silhouette(c, draw, alpha=0.7, blur=8):
    """Run draw(c) into a layer and flatten it to a black shadow shape (for shadows thrown on walls)."""
    p = skia.Paint()
    p.setColorFilter(skia.ColorFilters.Blend(skia.ColorBLACK, skia.BlendMode.kSrcIn))
    p.setAlphaf(alpha)
    if blur:
        p.setImageFilter(skia.ImageFilters.Blur(blur, blur))
    c.saveLayer(None, p)
    draw(c)
    c.restore()


def doorway(c, t, open_=1.0, who='hale', near=0.0, shadow=1.0, light=0.45, inside='hall', plate=None, room='office'):
    """A door seen square-on, swung open inward (hinge left) onto a lit space with a figure standing in it, backlit.
    inside: 'hall' (fluorescent hallway: from the office) or 'room9' (warm lamp light: Room 9 from the hallway).
    who: 'hale' | 'visitor' | None. near 0..1: the figure steps toward you. shadow 0..1: the long shadow it throws
    toward you across the floor (the thing wearing Hale throws none). room: what's on our side ('office' | 'hall')."""
    fx0, fx1, fy0, fy1 = 250, 830, 300, 1500
    near_wall = mix('#000000', WALL, 0.22 if room == 'hall' else 0.16)
    c.drawRect(FULL, paint(near_wall))
    for k in range(14):
        c.drawLine(k * 90 + 20, -400, k * 90 + 20, fy1, paint('#000000', 0.12, stroke=12))
    floor_c = CARPET if room == 'hall' else '#1c1410'
    c.drawRect(skia.Rect(-400, fy1, W + 400, H + 400), paint(mix('#000000', floor_c, 0.6)))
    warm = '#ffcf7a' if inside == 'room9' else ('#fff4d8' if inside == 'room9dark' else '#e8f5d0')
    # what's beyond the door
    c.save(); c.clipRect(skia.Rect(fx0, fy0, fx1, fy1))
    if inside == 'room9dark':
        c.drawRect(skia.Rect(fx0, fy0, fx1, fy1), paint('#2a2418'))
        c.drawRect(skia.Rect(fx0, 1220, fx1, fy1), paint('#2a140e'))
        c.drawRect(skia.Rect(fx0 + 380, 1080, fx1 + 40, 1320), paint('#4a4638'))
    elif inside == 'room9':
        c.drawRect(skia.Rect(fx0, fy0, fx1, fy1), paint('#6a5434'))
        c.drawRect(skia.Rect(fx0, 1220, fx1, fy1), paint('#4a2418'))
        c.drawRect(skia.Rect(fx0 + 380, 1080, fx1 + 40, 1320), paint('#8a8270'))        # bed corner
        c.drawRect(skia.Rect(fx0 + 380, 1040, fx1 + 40, 1090), paint('#d8d2c0'))
        glow(c, 690, 820, 420, '#ffd27a', 0.8)
    else:
        c.drawRect(skia.Rect(fx0, fy0, fx1, fy1), paint(mix(WALL, '#e8f5d0', 0.25)))
        c.drawRect(skia.Rect(fx0, 1300, fx1, fy1), paint(mix(CARPET, '#000000', 0.1)))
        c.drawRect(skia.Rect(fx0 + 300, 520, fx0 + 520, 1300), paint(DOORC))           # a door across the hall
        f = skia.Font(FONT, 70)
        c.drawString('6', fx0 + 410 - f.measureText('6') / 2, 680, f, paint('#c9a24a', 0.8))
        glow(c, 540, fy0 + 40, 520, '#e8f5d0', 0.6 * (0.7 + 0.3 * flicker(t, 5, dead=0.1)))
    c.restore()
    # light spilling through the doorway across our floor, and the figure's shadow inside it
    sp = skia.Path(); sp.moveTo(fx0, fy1); sp.lineTo(fx1, fy1); sp.lineTo(fx1 + 420, H + 200); sp.lineTo(fx0 - 420, H + 200)
    sp.close()
    c.drawPath(sp, paint(warm, 0.28 * open_, blur=18))
    hh = lerp(1000, 1650, ease(near))
    gy = fy1 + lerp(0, 260, ease(near))
    if who and shadow > 0:
        sh = skia.Path(); w0 = 0.14 * hh
        sh.moveTo(540 - w0, gy); sh.lineTo(540 + w0, gy); sh.lineTo(540 + 2.4 * w0, H + 200); sh.lineTo(540 - 2.4 * w0, H + 200)
        sh.close()
        c.drawPath(sh, paint('#000000', 0.8 * shadow * open_, blur=10))
    if who == 'hale':
        from characters import hale as _hale
        _hale(c, 540, gy, hh, t, view='front', light=light, rim=warm, rim_a=0.85, key=HALE_KEYS)
    elif who == 'visitor':
        from characters import visitor as _vis
        _vis(c, 540, gy, hh * 0.95, t, view='front', light=light, rim=warm, rim_a=0.9)
    if inside == 'room9dark':   # only your flashlight inside: a beam circle on the figure's chest
        c.save(); c.clipRect(skia.Rect(fx0, fy0, fx1, fy1))
        q = skia.Paint(AntiAlias=True)
        q.setShader(rad_shader(540, gy - hh * 0.62, 330, [('#000000', 0.0), ('#000000', 0.15), ('#000000', 0.88)], [0, 0.55, 1]))
        c.drawRect(skia.Rect(fx0, fy0, fx1, fy1), q)
        glow(c, 540, gy - hh * 0.62, 300, '#fff4d8', 0.18)
        c.restore()
    # frame + the door leaf swinging in toward the hinge side
    c.drawRect(skia.Rect(fx0 - 40, fy0 - 40, fx0, fy1), paint('#1a120c'))
    c.drawRect(skia.Rect(fx1, fy0 - 40, fx1 + 40, fy1), paint('#1a120c'))
    c.drawRect(skia.Rect(fx0 - 40, fy0 - 40, fx1 + 40, fy0), paint('#1a120c'))
    ex = lerp(fx1, fx0 - 200, ease_out(open_))
    ty, by = lerp(fy0, fy0 - 160, open_), lerp(fy1, fy1 + 210, open_)
    leaf = [(fx0, fy0), (ex, ty), (ex, by), (fx0, fy1)]
    _poly(c, leaf, paint(mix('#000000', '#4a2f1b', 0.5 if open_ < 0.5 else 0.3)))
    _poly(c, leaf, paint('#000000', 0.5, stroke=6))
    if plate and open_ < 0.98:
        px = lerp(fx0, ex, 0.5); pw = abs(ex - fx0) * 0.3
        c.drawRect(skia.Rect(px - pw / 2, 520, px + pw / 2, 700), paint('#8a6a2a'))
        f = skia.Font(FONT, 160)
        c.save(); c.translate(px, 670); c.scale(max(0.05, abs(ex - fx0) / (fx1 - fx0)), 1)
        c.drawString(plate, -f.measureText(plate) / 2, 0, f, paint('#e8c46a')); c.restore()


def ceiling_tube(c, t, on=1.0, spark=0.0):
    """Looking straight up at the office's fluorescent light: stained ceiling tiles, a long tube in a metal housing.
    on 0..1, spark 0..1: a pop of white at the end cap as it dies."""
    c.drawRect(FULL, paint(mix('#0a0a08', '#9a957e', 0.15 + 0.6 * on)))
    for k in range(-2, 14):
        c.drawLine(k * 160 - 80, -400, k * 160 + 40, H + 400, paint('#000000', 0.25, stroke=6))
    for k in range(-2, 16):
        c.drawLine(-400, k * 160, W + 400, k * 160 - 60, paint('#000000', 0.25, stroke=6))
    r = rng_for(31)
    for k in range(6):   # water stains
        c.drawCircle(r.random() * W, r.random() * H, 60 + 90 * r.random(), paint('#5a4a2a', 0.25 * (0.3 + on), blur=30))
    c.save(); c.translate(540, 860); c.rotate(-58)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-760, -120, 760, 120), 18, 18), paint('#3a3a36'))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-760, -120, 760, 120), 18, 18), paint('#000000', 0.5, stroke=8))
    for dy in (-45, 45):
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-700, dy - 26, 700, dy + 26), 26, 26), paint(mix('#55554e', '#fbfff0', on)))
        if on > 0.05:
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-700, dy - 26, 700, dy + 26), 26, 26), paint('#f4fbe8', 0.6 * on, blur=26))
    for ex in (-720, 720):
        c.drawRect(skia.Rect(ex - 30, -100, ex + 30, 100), paint('#22221f'))
    c.restore()
    glow(c, 540, 860, 900, '#e8f5d0', 0.55 * on)
    if spark > 0:
        sx, sy = 540 + 720 * math.cos(math.radians(-58)), 860 + 720 * math.sin(math.radians(-58))
        glow(c, sx, sy, 260 * spark, '#ffffff', 0.9 * spark)
        rr = rng_for(int(t * 30))
        for k in range(12):
            a = rr.random() * 6.28; L = 60 + 220 * rr.random() * spark
            c.drawLine(sx, sy, sx + L * math.cos(a), sy + L * math.sin(a), paint('#fff6d0', spark, stroke=4))


def office_dark(c, t, beam_x=540, beam_y=900, beam_r=360, figs=(), light=0.75):
    """The office with the power out, lit only by your flashlight. figs: list of dicts
    dict(x, y, h, shadow=True, sx=60, sy=-30): Mr. Hale figures; one with shadow=True throws a hard flashlight shadow on
    the wall behind him (the real one), shadow=False throws none (the thing wearing him)."""
    c.drawRect(FULL, paint(mix('#000000', WALL, light)))
    for k in range(18):
        c.drawLine(k * 70 + 20, -400, k * 70 + 20, 1420, paint('#000000', 0.08, stroke=10))
    c.drawRect(skia.Rect(-400, 1420, W + 400, H + 400), paint(mix('#000000', '#2a1e16', light)))
    c.drawRect(skia.Rect(-400, 1405, W + 400, 1425), paint(mix('#000000', '#1a120c', light)))
    # the office door (left) with its chain, a rules note pinned beside it; the desk + dead monitor (right)
    c.drawRect(skia.Rect(-60, 300, 330, 1420), paint(mix('#000000', '#4a2f1b', light)))
    c.drawLine(40, 700, 250, 730, paint(mix('#000000', '#b8b0a0', light), 1, stroke=6))
    c.drawCircle(260, 860, 18, paint(mix('#000000', '#c9a24a', light)))
    c.drawRect(skia.Rect(380, 520, 560, 760), paint(mix('#000000', '#e6dfcf', light * 0.9)))
    for k in range(5):
        c.drawLine(400, 560 + k * 36, 400 + 120 - 15 * (k % 3), 560 + k * 36, paint('#141414', 0.6 * light, stroke=5))
    c.drawRect(skia.Rect(760, 1080, 1180, 1440), paint(mix('#000000', '#6a5a44', light)))
    c.drawRect(skia.Rect(800, 840, 1080, 1080), paint(mix('#000000', '#3b3a36', light)))
    c.drawRect(skia.Rect(830, 870, 1050, 1040), paint('#0a0c0b'))
    from characters import hale as _hale
    for fg in figs:
        if fg.get('shadow'):
            silhouette(c, lambda cc, fg=fg: _hale(cc, fg['x'] + fg.get('sx', 70), fg['y'] + fg.get('sy', -40),
                                                  fg['h'] * 1.12, t, view='front', light=1.0, rim_a=0.0), 0.85, 6)
    for fg in sorted(figs, key=lambda d: d['h']):
        _hale(c, fg['x'], fg['y'], fg['h'], t, view='front', light=fg.get('light', light), rim='#fff4d8', rim_a=0.3)
    # flashlight beam pool
    q = skia.Paint(AntiAlias=True)
    q.setShader(rad_shader(beam_x, beam_y, beam_r, [('#fff4d8', 0.30), ('#fff4d8', 0.0)]))
    c.drawRect(FULL, q)
    darkness(c, beam_x, beam_y, beam_r, dark=0.97, tint=0.06)


def keys_on_carpet(c, t, room_light=0.0, light=0.7, ring=True):
    """Lying low on the hallway carpet outside Room 9: Mr. Hale's key ring dropped in front of the shut door;
    room_light 0..1 = the strip of lamp light under Room 9's door (0 = dark: the clue)."""
    c.drawRect(FULL, paint(mix('#000000', WALL, light * 0.7)))
    c.drawRect(skia.Rect(160, -400, 920, 760), paint(mix('#000000', '#4a2f1b', light)))      # Room 9's door, lower half
    c.drawRect(skia.Rect(240, -200, 840, 600), paint(mix('#000000', '#2a1a0e', light * 1.4), 1, stroke=10))
    c.drawRect(skia.Rect(160, 740, 920, 772), paint(mix('#0a0604', '#ffcf7a', room_light)))
    if room_light > 0:
        glow(c, 540, 772, 420, '#ffcf7a', 0.35 * room_light)
    g = skia.Paint(); g.setShader(lin_shader(0, 772, 0, H, [mix('#000000', CARPET, light * 0.9), mix('#000000', '#5a2a1c', light)]))
    c.drawRect(skia.Rect(-400, 772, W + 400, H + 400), g)
    for k in range(-6, 8):   # diamond carpet pattern in perspective
        c.drawLine(540 + k * 60, 772, 540 + k * 420, H + 200, paint('#000000', 0.18, stroke=5))
    for k in range(6):
        y = 772 + (k + 1) ** 1.8 * 30
        c.drawLine(-400, y, W + 400, y, paint('#000000', 0.15, stroke=4))
    if ring:
        key_ring(c, 560, 1000, 0.9, t, light=light * 1.2, missing=0)


# ================================================================ added for ns06 (the finale: Room 9 by flashlight, the key
# in Room 9's lock, the clock radio, the bathroom door, hiding under the desk, hands on Hale's keys, dawn in the blinds)
def reach_hand(c, x, y, sc, ang=0.0, kind='you', light=0.7, curl=0.3):
    """A hand reaching down into frame from above, fingers toward (x, y). kind 'you' = your hand (navy sleeve, normal
    proportions); 'it' = the Visitor's (brown cardigan cuff, grey-pale skin, fingers far too long and thin)."""
    it = kind == 'it'
    skin = '#b9b3a6' if it else '#8a6a52'
    cuff = '#3e2b1e' if it else '#1f2a3a'
    fl, fw = (330, 20) if it else (120, 30)
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(sc, sc)
    c.drawRect(skia.Rect(-110, -1400, 110, -360), paint(mix('#000000', cuff, light)))          # sleeve
    c.drawRect(skia.Rect(-120, -420, 120, -350), paint(mix('#000000', mix(cuff, '#000000', 0.3), light)))
    palm = skia.Path(); palm.addRRect(skia.RRect.MakeRectXY(skia.Rect(-95, -360, 95, -160), 50, 50))
    c.drawPath(palm, paint(mix('#000000', skin, light)))
    for k in range(4):
        fx = -72 + k * 48
        L = fl * (0.85 + 0.15 * (k in (1, 2)))
        ex = fx * (1.9 if it else 1.3)                # fingers fan out from the palm
        p = skia.Path(); p.moveTo(fx, -175)
        p.cubicTo(fx, -175 + L * 0.45, ex + 10 * curl, -175 + L * 0.85, ex - 40 * curl, -175 + L - 30 * curl)
        c.drawPath(p, paint(mix('#000000', skin, light), 1, stroke=fw))
        c.drawCircle(ex - 40 * curl, -175 + L - 30 * curl, fw * 0.42, paint(mix('#000000', mix(skin, '#000000', 0.25), light)))
        if it:   # knuckle creases
            for u in (0.35, 0.7):
                c.drawLine(fx - fw / 2, -175 + L * u, fx + fw / 2, -175 + L * u, paint('#5a554c', 0.6, stroke=3))
    tp = skia.Path(); tp.moveTo(85, -300); tp.quadTo(170, -240, 150, -120 if it else -170)
    c.drawPath(tp, paint(mix('#000000', skin, light), 1, stroke=fw * 1.1))
    c.drawPath(palm, paint('#000000', 0.25, stroke=4))
    c.restore()


def key_in_lock(c, t, insert=1.0, turn=0.0, light=0.55, tag='9'):
    """Extreme close-up of Room 9's brass doorknob and keyhole from the hallway, Hale's key ring sliding in, the paper
    tag swinging; turn 0..1 turns the key a quarter."""
    d = skia.Paint()
    d.setShader(lin_shader(0, 0, W, 0, [mix('#000000', '#4a2f1b', light), mix('#000000', '#3a2414', light)]))
    c.drawRect(FULL, d)
    r = rng_for(19)
    for k in range(36):
        xx = r.random() * W
        c.drawLine(xx, -400, xx + r.random() * 10 - 5, H + 400, paint('#000000', 0.12, stroke=3 + r.random() * 5))
    cx, cy = 520, 820
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(cx - 150, cy - 420, cx + 150, cy + 420), 70, 70), paint('#000000', 0.5, blur=20))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(cx - 140, cy - 410, cx + 140, cy + 410), 70, 70), paint(mix('#000000', '#a8842e', light * 1.7)))
    c.drawCircle(cx, cy - 170, 210, paint('#000000', 0.5, blur=18))
    c.drawCircle(cx, cy - 170, 200, paint(mix('#000000', '#c9a24a', light * 1.8)))
    c.drawCircle(cx - 70, cy - 240, 70, paint('#fff1c0', 0.25 * light, blur=24))
    ky = cy + 160
    c.drawCircle(ky * 0 + cx, ky - 24, 26, paint('#050403'))
    c.drawRect(skia.Rect(cx - 12, ky - 20, cx + 12, ky + 40), paint('#050403'))
    # the key: comes in from the right, bow + shank; tag on the ring hangs below
    off = lerp(380, 0, ease_out(insert))
    c.save(); c.translate(cx + off, ky)
    sw = 1.0 - 0.85 * turn                     # bow foreshortens as it turns
    c.drawRect(skia.Rect(-10, -14, 150, 14), paint(mix('#000000', '#d8b45a', light * 1.8)))
    c.drawOval(skia.Rect(150, -70 * sw - 10, 290, 70 * sw + 10), paint(mix('#000000', '#d8b45a', light * 1.8)))
    c.drawCircle(220, 0, 22 * sw + 4, paint(mix('#000000', '#3a2414', light)))
    sway = 8 * math.sin(t * 3.1) * (1 - turn * 0.5)
    c.save(); c.translate(250, 40); c.rotate(sway)
    c.drawCircle(0, 60, 64, paint(mix('#000000', '#b8913a', light * 1.6), 1, stroke=10))   # ring
    for k, a in enumerate((40, 70, 110, 140)):
        aa = math.radians(a)
        x0, y0 = 64 * math.cos(aa), 60 + 64 * math.sin(aa)
        c.drawLine(x0, y0, x0 + 30 * math.cos(aa), y0 + 150, paint(mix('#000000', '#9a7a32', light * 1.6), 1, stroke=14))
    c.drawLine(0, 124, 10, 230, paint('#d8d0b8', 0.8, stroke=3))
    c.save(); c.translate(10, 230); c.rotate(-8)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-60, 0, 60, 120), 8, 8), paint(mix('#000000', '#e6dcc0', light * 1.6)))
    f = skia.Font(FONT, 96)
    c.drawString(tag, -f.measureText(tag) / 2, 98, f, paint('#8a1010'))
    c.restore(); c.restore(); c.restore()


def clock_radio(c, t, text='5:58', light=0.45, blink=True):
    """The bedside clock radio in dark Room 9: red digits glowing on the nightstand, the dead lamp's base beside it."""
    c.drawRect(FULL, paint(mix('#000000', '#2a2418', light * 0.6)))
    c.drawRect(skia.Rect(-400, 1000, W + 400, H + 400), paint(mix('#000000', '#2a1a10', light)))   # nightstand top
    c.drawRect(skia.Rect(-400, 990, W + 400, 1010), paint(mix('#000000', '#4a3020', light)))
    c.drawRect(skia.Rect(820, 520, 900, 1000), paint(mix('#000000', '#1a120c', light)))              # lamp stem
    _poly(c, [(740, 330), (980, 330), (1060, 540), (660, 540)], paint(mix('#000000', '#3a3428', light)))
    x0, y0, x1, y1 = 120, 620, 760, 1000
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x0 + 10, y0 + 20, x1 + 10, y1 + 10), 30, 30), paint('#000000', 0.6, blur=16))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x0, y0, x1, y1), 30, 30), paint(mix('#000000', '#3a342c', light * 1.4)))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x0 + 50, y0 + 60, x1 - 50, y1 - 70), 14, 14), paint('#0c0303'))
    on = 1.0 if not blink or int(t * 2) % 2 == 0 else 0.0
    f = skia.Font(FONT, 250)
    w = f.measureText(text)
    tx, ty = (x0 + x1) / 2 - w / 2, y0 + 270
    c.drawString(text, tx, ty, f, paint('#ff2b2b', 0.9, blur=14))
    c.drawString(text, tx, ty, f, paint('#ff4a3a'))
    glow(c, (x0 + x1) / 2, y0 + 170, 420, '#ff2b2b', 0.35)
    for k in range(5):
        c.drawCircle(x0 + 90 + k * 26, y1 - 36, 6, paint('#000000', 0.7))


def bath_door(c, t, ajar=0.2, light=0.6, beam=(540, 860, 420)):
    """Room 9's bathroom door by flashlight: white-painted panels gone yellow, ajar onto pure black."""
    c.drawRect(FULL, paint(mix('#000000', WALL, light * 0.8)))
    for k in range(14):
        c.drawLine(k * 90 + 20, -400, k * 90 + 20, H + 400, paint('#000000', 0.12, stroke=12))
    x0, x1, y0, y1 = 230, 850, 140, 1680
    c.drawRect(skia.Rect(x0 - 40, y0 - 40, x1 + 40, y1), paint(mix('#000000', '#d8d0b8', light * 0.9)))
    gap = 320 * ajar
    c.drawRect(skia.Rect(x0, y0, x0 + gap, y1), paint('#020202'))
    leaf = skia.Rect(x0 + gap, y0, x1, y1)
    c.drawRect(leaf, paint(mix('#000000', '#cfc5a2', light)))
    for (a, b, cc, dd) in ((x0 + gap + 60, 260, x1 - 60, 820), (x0 + gap + 60, 920, x1 - 60, 1580)):
        if cc > a + 20:
            c.drawRect(skia.Rect(a, b, cc, dd), paint('#000000', 0.25, stroke=10))
    c.drawCircle(x0 + gap + 70, 960, 30, paint(mix('#000000', '#c9a24a', light * 1.6)))
    c.drawRect(skia.Rect(-400, y1, W + 400, H + 400), paint(mix('#000000', '#3a1e16', light)))
    darkness(c, beam[0], beam[1], beam[2], dark=0.92, tint=0.05)


def room9_dark(c, t, beam=(540, 820, 380), hale_a=1.0, hale_x=540, hale_h=1250, shadow=1.0, light=0.75, sx=110, sy=-40):
    """Inside Room 9 with the lamp dead, lit only by your flashlight: wallpaper, headboard, the dead lamp, Mr. Hale
    standing by the bed facing you. shadow 0..1 = the hard flashlight shadow he throws on the wall (the real one)."""
    c.drawRect(FULL, paint(mix('#000000', WALL, light)))
    for k in range(18):
        c.drawLine(k * 70 + 20, -400, k * 70 + 20, 1450, paint('#000000', 0.08, stroke=10))
    c.drawRect(skia.Rect(-400, 1450, W + 400, H + 400), paint(mix('#000000', '#3a1e16', light)))
    c.drawRect(skia.Rect(-120, 980, 300, 1300), paint(mix('#000000', '#2a1a10', light)))           # headboard (left)
    _poly(c, [(-200, 1300), (420, 1300), (520, 1600), (-200, 1600)], paint(mix('#000000', '#8a8270', light)))
    c.drawRect(skia.Rect(860, 1150, 1120, 1450), paint(mix('#000000', '#2a1a10', light)))           # nightstand
    _poly(c, [(890, 960), (1050, 960), (1090, 1080), (850, 1080)], paint(mix('#000000', '#3a3428', light)))
    c.drawRect(skia.Rect(955, 1080, 985, 1150), paint(mix('#000000', '#1a120c', light)))
    c.drawRect(skia.Rect(400, 420, 700, 640), paint(mix('#000000', '#2a2016', light)))              # a framed print
    c.drawRect(skia.Rect(420, 440, 680, 620), paint(mix('#000000', '#5a6a5a', light * 0.7)))
    from characters import hale as _hale
    gy = 1480
    if hale_a > 0 and shadow > 0:
        silhouette(c, lambda cc: _hale(cc, hale_x + sx, gy + sy, hale_h * 1.12, t, view='front', light=1.0, rim_a=0.0, key=HALE_KEYS),
                   0.85 * shadow * hale_a, 6)
    if hale_a > 0:
        _hale(c, hale_x, gy, hale_h, t, view='front', light=light * hale_a, rim='#fff4d8', rim_a=0.3, key=HALE_KEYS)
    q = skia.Paint(AntiAlias=True)
    q.setShader(rad_shader(beam[0], beam[1], beam[2], [('#fff4d8', 0.28), ('#fff4d8', 0.0)]))
    c.drawRect(FULL, q)
    darkness(c, beam[0], beam[1], beam[2], dark=0.95, tint=0.06)


def _legs(c, x, top, floor, h, t, step=0.0, light=0.6, face=1):
    """Two long, too-thin trouser legs (the Visitor's) from `top` down to the floor at x; step 0..1 walk phase."""
    for k, dx in enumerate((-55, 55)):
        ph = math.sin((step + k * 0.5) * math.pi * 2)
        lx = x + dx + 30 * ph
        lift = max(0, ph) * 40
        c.drawRect(skia.Rect(lx - 26, top, lx + 26, floor - 50 - lift), paint(mix('#000000', '#5a524a', light)))
        c.drawLine(lx + 20, top, lx + 20, floor - 60 - lift, paint('#e8f5d0', 0.45 * light, stroke=6))   # door-light rim
        c.drawLine(lx - 12, top, lx - 10, floor - 60 - lift, paint('#000000', 0.3, stroke=4))
        sh = skia.Path()
        sh.moveTo(lx - 34, floor - 60 - lift); sh.lineTo(lx + 30, floor - 60 - lift)
        sh.quadTo(lx + 30 + 90 * face, floor - 40 - lift, lx + 40 + 110 * face, floor - lift)
        sh.lineTo(lx - 34, floor - lift); sh.close()
        c.drawPath(sh, paint(mix('#000000', '#3a2e24', light * 1.5)))
        c.drawPath(sh, paint('#e8f5d0', 0.3 * light, stroke=3))


def under_desk(c, t, door=0.0, legs_x=None, step=0.0, light=0.55, dawn=0.0, face=1, inner=None):
    """Hiding under the office desk, looking out: the desk's underside and side panels frame the view; across the dark
    office the door stands open onto the lit hallway, its light spilling across the floor. legs_x: the Visitor's long
    legs standing in that light, and they throw no shadow (a real person would). dawn tints the room blue-grey."""
    c.drawRect(FULL, paint(mix('#060504', '#1a2230', dawn * 0.6)))
    fl = 1250
    g = skia.Paint(); g.setShader(lin_shader(0, 760, 0, H, [mix('#000000', '#2a1e16', light * 0.7), mix('#000000', '#3a2a1e', light)]))
    c.drawRect(skia.Rect(-400, 760, W + 400, H + 400), g)
    c.drawRect(skia.Rect(-400, 300, W + 400, 760), paint(mix('#000000', WALL, light * 0.5)))
    dx0, dx1 = 600, 860                         # the office door, far wall
    c.drawRect(skia.Rect(dx0 - 20, 330, dx1 + 20, 770), paint(mix('#000000', '#1a120c', light)))
    if door > 0:
        c.drawRect(skia.Rect(dx0, 350, dx0 + (dx1 - dx0) * door, 760), paint('#dfe8c8', 0.95))
        glow(c, dx0 + 120, 560, 380, '#e8f5d0', 0.45 * door)
        sp = skia.Path(); sp.moveTo(dx0, 760); sp.lineTo(dx0 + (dx1 - dx0) * door, 760)
        sp.lineTo(dx0 + (dx1 - dx0) * door + 520, fl + 400); sp.lineTo(dx0 - 380, fl + 400); sp.close()
        c.drawPath(sp, paint('#e8f5d0', 0.32 * door, blur=16))
    c.drawRect(skia.Rect(dx0 + (dx1 - dx0) * door, 350, dx1, 760), paint(mix('#000000', '#4a2f1b', light * 0.8)))
    if legs_x is not None:   # near the desk: legs huge, cut off by the desk underside
        _legs(c, legs_x, 200, 1180, 1, t, step, light=0.55 + 0.3 * door, face=face)
    if inner:   # anything in the opening, in front of the room but behind the desk frame (e.g. a face hanging down)
        inner(c)
    # desk underside (top) and side panels (left/right), very close and dark
    c.drawRect(skia.Rect(-400, -400, W + 400, 300), paint('#0b0806'))
    c.drawRect(skia.Rect(-400, 260, W + 400, 300), paint('#1c140e'))
    _poly(c, [(-400, -400), (110, 300), (110, H + 400), (-400, H + 400)], paint('#0d0a07'))
    _poly(c, [(W + 400, -400), (970, 300), (970, H + 400), (W + 400, H + 400)], paint('#0d0a07'))
    c.drawLine(110, 300, 110, H + 400, paint('#2a1e14', 1, stroke=8))
    c.drawLine(970, 300, 970, H + 400, paint('#2a1e14', 1, stroke=8))
    darkness(c, 600, 900, 1000, dark=0.45, tint=0.0)


# ================================================================ added for ns07 (the endings: the fire exit at dawn,
# the motel lot at sunrise, hiding under Room 9's bed, the end card, and the arc03 tease: Fernhill Gas)
def exit_door(c, t, open_=0.0, light=0.5, dawn=1.0, bar=0.0):
    """The hallway's fire exit seen head-on from inside: grey metal door with a push bar, red EXIT sign above.
    open_ 0..1 swings it outward onto the parking lot at dawn (pale blue sky, peach horizon); bar 0..1 = bar pushed in."""
    c.drawRect(FULL, paint(mix('#000000', WALL, light)))
    for k in range(14):
        c.drawLine(k * 90 + 20, -400, k * 90 + 20, 1560, paint('#000000', 0.12, stroke=12))
    c.drawRect(skia.Rect(-400, 1560, W + 400, H + 400), paint(mix('#000000', CARPET, light)))
    x0, x1, y0, y1 = 230, 850, 380, 1560
    # outside (seen through the opening)
    g = skia.Paint(); g.setShader(lin_shader(0, y0, 0, y1, [mix('#05070b', '#5a78b0', dawn), mix('#05070b', '#f2c8a0', dawn)]))
    c.drawRect(skia.Rect(x0, y0, x1, y1), g)
    c.drawRect(skia.Rect(x0, 1260, x1, y1), paint(mix('#08080a', '#5a5c66', dawn)))     # asphalt
    c.drawRect(skia.Rect(x0 + 60, 1150, x0 + 330, 1265), paint(mix('#000000', '#2b3036', 0.4 + 0.3 * dawn)))  # Hale's car
    glow(c, 540, 1240, 520, '#ffe0b8', 0.55 * dawn * open_)
    # light pouring in across the carpet
    sp = skia.Path(); sp.moveTo(x0, y1); sp.lineTo(x1, y1); sp.lineTo(x1 + 500, H + 300); sp.lineTo(x0 - 500, H + 300); sp.close()
    c.drawPath(sp, paint('#ffe6c8', 0.38 * open_ * dawn, blur=18))
    # frame + sign
    c.drawRect(skia.Rect(x0 - 40, y0 - 40, x1 + 40, y0), paint('#2a2a28'))
    c.drawRect(skia.Rect(x0 - 40, y0, x0, y1), paint('#2a2a28')); c.drawRect(skia.Rect(x1, y0, x1 + 40, y1), paint('#2a2a28'))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(400, 200, 680, 320), 10, 10), paint('#1a0404'))
    neon_text(c, 'EXIT', 540, 296, 110, '#ff2020', on=0.9 + 0.1 * flicker(t, 4))
    # the door leaf swinging outward (hinge right): shrinks toward the right jamb
    ex = lerp(x0, x1 - 60, ease_out(open_))
    if open_ < 0.995:
        leaf = [(ex, y0 + 30 * open_), (x1, y0), (x1, y1), (ex, y1 - 30 * open_)]
        _poly(c, leaf, paint(mix('#000000', '#6a6e70', light * (1 - 0.5 * open_))))
        _poly(c, leaf, paint('#000000', 0.5, stroke=6))
        by = 1020
        bw = (x1 - ex) * 0.8
        bx = ex + (x1 - ex) * 0.1
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(bx, by - 26 + 12 * bar, bx + bw, by + 26 + 12 * bar), 12, 12),
                    paint(mix('#000000', '#b8bcbe', light * 1.5)))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(bx, by - 26 + 12 * bar, bx + bw, by + 26 + 12 * bar), 12, 12), paint('#000000', 0.4, stroke=4))


def dawn_lot(c, t, dawn=1.0, vacancy=0.0, hale_a=1.0, hale_x=330, hale_h=760, hale_view='front', walk=0.0):
    """The Wren's lot at sunrise: the motel behind (neon fading out), and Mr. Hale close in the foreground on the
    asphalt with a long morning shadow stretching toward you (the real one has a shadow)."""
    motel_front(c, t, cam_y=60, vacancy=vacancy, light=0.6 + 0.3 * dawn, dawn=dawn)
    from characters import hale as _hale
    gy = 1560 + 20 * math.sin(walk * math.pi * 2)
    if hale_a > 0:
        silhouette(c, lambda cc: (cc.save(), cc.translate(hale_x, gy), cc.scale(1.0, -0.55), cc.rotate(-24),
                                  _hale(cc, 0, 0, hale_h, t, view='front', light=1.0, rim_a=0.0, key=False), cc.restore()),
                   0.7 * dawn * hale_a, 6)
        _hale(c, hale_x, gy, hale_h, t, view=hale_view, light=0.55 + 0.4 * dawn, rim='#ffd2a0', rim_a=0.7, key=False)
    q = skia.Paint(); q.setShader(lin_shader(0, 0, 0, H, [('#ffcf9a', 0.10 * dawn), ('#000000', 0.0)]))
    c.drawRect(FULL, q)


def under_bed(c, t, legs_x=None, step=0.0, light=0.5, dawn=0.0, bath=0.8, inner=None, legs_light=0.55):
    """Lying under Room 9's bed, looking out across the floor: the box spring a hand's width above you, the bedspread's
    fringe hanging at the edge; across the room the bathroom door stands open on black and the curtained window.
    legs_x: the Visitor's long legs standing at the bedside (no shadow). dawn 0..1: a bar of sunrise slides in under the
    curtain and across the carpet toward you."""
    c.drawRect(FULL, paint(mix('#050403', '#1a2230', dawn * 0.5)))
    floor_y = 900
    g = skia.Paint(); g.setShader(lin_shader(0, floor_y, 0, H, [mix('#000000', '#3a1e16', light * 0.6), mix('#000000', '#4a2a1e', light)]))
    c.drawRect(skia.Rect(-400, floor_y, W + 400, H + 400), g)
    c.drawRect(skia.Rect(-400, 420, W + 400, floor_y), paint(mix('#000000', WALL, light * 0.55)))
    # bathroom door (left, open on black) and curtained window (right) across the room
    c.drawRect(skia.Rect(140, 460, 420, floor_y), paint(mix('#000000', '#cfc5a2', light * 0.7)))
    c.drawRect(skia.Rect(170, 480, 170 + 230 * bath, floor_y), paint('#010101'))
    c.drawRect(skia.Rect(620, 440, 1010, floor_y - 60), paint(mix('#000000', '#4a2a2a', light * 0.8)))
    for k in range(7):
        c.drawLine(640 + k * 55, 440, 640 + k * 55, floor_y - 60, paint('#000000', 0.25, stroke=8))
    if dawn > 0:
        c.drawRect(skia.Rect(780, 440, 800 + 30 * dawn, floor_y - 60), paint('#ffe0b0', 0.8 * dawn))       # gap in curtains
        glow(c, 800, 600, 260, '#ffd8a8', 0.5 * dawn)
        sb = skia.Path(); sb.moveTo(760, floor_y); sb.lineTo(840, floor_y)
        sb.lineTo(lerp(840, 700, dawn), lerp(floor_y, H + 200, dawn)); sb.lineTo(lerp(760, 300, dawn), lerp(floor_y, H + 200, dawn)); sb.close()
        c.drawPath(sb, paint('#ffd8a8', 0.45 * dawn, blur=14))
    if legs_x is not None:
        _legs(c, legs_x, 120, 1320, 1, t, step, light=legs_light, face=-1)
    if inner:
        inner(c)
    # bed underside (top, close), fringe of the bedspread, the bed's legs, the floor right under your chin
    c.drawRect(skia.Rect(-400, -400, W + 400, 330), paint('#0a0806'))
    for k in range(9):
        c.drawLine(-100 + k * 150, 0, -60 + k * 150, 330, paint('#1c140e', 1, stroke=18))
    r = rng_for(7)
    for k in range(70):
        x = -20 + k * 16
        c.drawLine(x, 300, x + r.uniform(-6, 6), 360 + r.uniform(0, 40), paint('#3a2a20', 0.9, stroke=6))
    c.drawRect(skia.Rect(60, 330, 110, 1000), paint('#0d0a07')); c.drawRect(skia.Rect(970, 330, 1020, 1000), paint('#0d0a07'))
    darkness(c, 600, 900, 1000, dark=0.4 * (1 - 0.5 * dawn), tint=0.0)


def end_card(c, t, lt, title='THE END', sub='YOU SURVIVED THE NIGHT.', follow='FOLLOW FOR THE NEXT STORY'):
    """Ending overlay (no vote): 'NIGHT SHIFT RULES' small, a big title, a sub line, then the red follow banner.
    Kept above the bottom 20% (UI zone). Draw over a dimmed background."""
    c.drawRect(FULL, paint('#000000', 0.45 * ease(seg(lt, 0.0, 0.3))))
    a0 = ease(seg(lt, 0.0, 0.3)); a1 = ease_out(seg(lt, 0.15, 0.45)); a2 = ease(seg(lt, 0.5, 0.9))
    f0 = skia.Font(FONT, 70)
    s0 = 'NIGHT SHIFT RULES'
    c.drawString(s0, 540 - f0.measureText(s0) / 2, 470, f0, paint('#ffffff', 0.85 * a0))
    f1 = skia.Font(FONT, 230)
    c.save(); c.translate(540, 680); sc = 0.9 + 0.1 * a1; c.scale(sc, sc)
    c.drawString(title, -f1.measureText(title) / 2 + 6, 6, f1, paint('#000000', 0.6 * a1, blur=8))
    c.drawString(title, -f1.measureText(title) / 2, 0, f1, paint(RED, a1))
    c.restore()
    if sub:
        f2 = skia.Font(FONT, 84)
        c.drawString(sub, 540 - f2.measureText(sub) / 2, 810, f2, paint('#ffffff', a2))
    if follow:
        af = ease_out(seg(lt, 0.9, 1.2))
        pulse = 1 + 0.05 * math.sin(t * 8) * (lt > 1.3)
        f3 = skia.Font(FONT, 88)
        w = f3.measureText(follow)
        c.save(); c.translate(540, 1010); c.scale(pulse * (0.8 + 0.2 * af), pulse * (0.8 + 0.2 * af))
        rr = skia.RRect.MakeRectXY(skia.Rect(-w / 2 - 34, -80, w / 2 + 34, 36), 18, 18)
        c.drawRRect(rr, paint('#000000', 0.6 * af, blur=14))
        c.drawRRect(rr, paint('#c41212', 0.95 * af))
        c.drawRRect(rr, paint('#ffffff', 0.9 * af, stroke=5))
        c.drawString(follow, -w / 2, 10, f3, paint('#ffffff', af))
        c.restore()


def gas_station(c, t, car=0.0, flick=1.0, light=0.8):
    """Arc03 tease: FERNHILL GAS, a lonely 24-hour gas station on an empty highway at night. Flat white canopy light over
    two pumps, a small lit kiosk, a tall price sign; car 0..1 = a dark car rolling in with its headlights OFF."""
    sky(c, '#010205', '#070b14', 0, 1150)
    r = rng_for(41)
    for k in range(40):
        c.drawCircle(r.random() * W, r.random() * 700, 1.5 + r.random() * 1.5, paint('#ffffff', 0.25 + 0.3 * r.random()))
    c.drawRect(skia.Rect(-400, 1150, W + 400, H + 400), paint('#101012'))
    on = flick
    # kiosk
    c.drawRect(skia.Rect(620, 820, 1010, 1160), paint(mix('#000000', '#3a3a34', light)))
    c.drawRect(skia.Rect(650, 880, 980, 1060), paint(mix('#20262a', '#e8f5d0', 0.75 * on)))
    glow(c, 815, 970, 360, '#e8f5d0', 0.35 * on)
    # price sign
    c.drawRect(skia.Rect(170, 380, 190, 1150), paint('#151515'))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(40, 250, 330, 560), 14, 14), paint('#0e1a12'))
    neon_text(c, 'FERNHILL', 185, 330, 64, '#3cff6a', on=0.85 * on + 0.1)
    neon_text(c, 'GAS', 185, 410, 70, '#3cff6a', on=0.85 * on + 0.1)
    neon_text(c, 'OPEN 24H', 185, 520, 56, '#ff3030', on=0.9 * flicker(t, 11, dead=0.2))
    # canopy
    _poly(c, [(-100, 640), (1180, 640), (1180, 720), (-100, 720)], paint(mix('#000000', '#d8d8d0', 0.5 * light)))
    c.drawRect(skia.Rect(-100, 712, 1180, 728), paint('#ffffff', 0.9 * on))
    glow(c, 540, 760, 700, '#f4fbff', 0.5 * on)
    p = skia.Paint(AntiAlias=True); p.setShader(rad_shader(540, 1240, 800, [('#f4fbff', 0.30 * on), ('#f4fbff', 0.0)]))
    c.drawRect(skia.Rect(-400, 1150, W + 400, H + 400), p)
    for px in (300, 560):   # pumps + canopy posts
        c.drawRect(skia.Rect(px - 14, 720, px + 14, 1200), paint(mix('#000000', '#8a8a84', light)))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(px + 40, 1010, px + 150, 1240), 10, 10), paint(mix('#000000', '#b02020', light)))
        c.drawRect(skia.Rect(px + 55, 1040, px + 135, 1090), paint('#0b1410'))
        c.drawRect(skia.Rect(px + 30, 1240, px + 160, 1260), paint('#000000', 0.6))
    # the car rolling in from the left, lights off
    if car > 0:
        cx = lerp(-700, 160, ease_out(car))
        c.save(); c.translate(cx, 1330); c.scale(-0.75, 0.75)
        _poly(c, [(-260, -40), (260, -40), (260, -190), (-260, -190)], paint('#08090b'))
        _poly(c, [(-170, -190), (170, -190), (130, -300), (-130, -300)], paint('#060708'))
        for wx in (-170, 170):
            c.drawOval(skia.Rect(wx - 50, -60, wx + 50, 10), paint('#000000'))
        c.drawRect(skia.Rect(-260, -192, 260, -186), paint('#f4fbff', 0.35))   # canopy light on its roof edge
        c.restore()


# ================================================================ arc03: FERNHILL GAS (fg01+)
FERN_RULES = [("FERNHILL GAS - NIGHT RULES", 52, '#141414'),
              ("", 8, '#000000'),
              ("1. IF A CAR PULLS IN WITH ITS", 44, '#1b1b1b'), ("    HEADLIGHTS OFF, DON'T SERVE IT.", 44, '#1b1b1b'),
              ("2. NEVER TURN OFF THE", 44, '#1b1b1b'), ("    CANOPY LIGHTS.", 44, '#1b1b1b'),
              ("3. DON'T LOOK IN THE BACK SEAT.", 44, '#1b1b1b'),
              ("", 20, '#000000'),
              ("- MAE", 52, '#1b1b1b'),
              ("", 24, '#000000'),
              ("P.S. THE LAST CLERK SERVED IT.", 42, '#9a1a1a')]


def note_focus(c, t, lt, rows, hl_rows, seed=303, cy=900, beam=True, counter='#2a2520'):
    """A rules note taped to a counter, the given rows (indices into rows) highlighted red, the rest dimmed."""
    rr = [(txt, sz, ('#b01818' if i in hl_rows else colr)) for i, (txt, sz, colr) in enumerate(rows)]
    c.save()
    k = ease_out(seg(lt, 0, 0.5))
    z = 1.7 - 0.25 * k + 0.03 * lt
    zoom(c, z, 540, 820)
    c.drawRect(FULL, paint(counter))
    r = rng_for(seed)
    for i in range(40):   # laminate counter speckle
        c.drawCircle(r.random() * W, r.random() * H, 2 + r.random() * 3, paint('#3a332b', 0.8))
    note(c, 540, cy, -2.0, 1.12, rr)
    c.restore()
    ry = cy - 330 * 1.12 + sum(sz * 1.05 + 6 for _, sz, _ in rows[:hl_rows[0]]) * 1.12
    ry = 820 + (ry - 820) * z
    if beam:
        darkness(c, 540 + 12 * math.sin(t * 2), ry + 40, 520, dark=0.75, warm='#eef6ff', tint=0.05)


def forecourt(c, t, flick=1.0, light=0.85, lamps_off=0.0):
    """Looking out of the kiosk's front window: the white-lit canopy over two pump islands (1 left, 2 right),
    black night and an empty highway beyond. lamps_off 0..1 kills the canopy light."""
    on = flick * (1 - lamps_off)
    sky(c, '#010205', '#060a12', 0, 900)
    c.drawRect(skia.Rect(-400, 860, W + 400, 900), paint('#0c0c0e'))
    c.drawLine(-400, 880, W + 400, 880, paint('#d8c060', 0.25, stroke=4))      # far highway centre line
    g = skia.Paint(); g.setShader(lin_shader(0, 900, 0, H, [mix('#060607', '#3a3c40', on * light), mix('#0a0a0b', '#5a5c60', on * light)]))
    c.drawRect(skia.Rect(-400, 900, W + 400, H + 400), g)
    p = skia.Paint(AntiAlias=True); p.setShader(rad_shader(540, 1250, 900, [('#f4fbff', 0.28 * on), ('#f4fbff', 0.0)]))
    c.drawRect(skia.Rect(-400, 900, W + 400, H + 400), p)
    # canopy underside (top of frame) with its light strips
    _poly(c, [(-400, -400), (W + 400, -400), (W + 400, 330), (-400, 330)], paint(mix('#050505', '#c8ccd0', 0.55 * on + 0.05)))
    for lx in (120, 420, 720, 1000):
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(lx - 90, 250, lx + 90, 300), 10, 10), paint(mix('#202020', '#ffffff', on)))
        glow(c, lx, 290, 260, '#f4fbff', 0.45 * on)
    c.drawRect(skia.Rect(-400, 322, W + 400, 346), paint(mix('#000000', '#b01818', 0.6 * light)))    # red fascia stripe
    for px, num in ((250, '1'), (800, '2')):   # pump islands
        c.drawRect(skia.Rect(px - 12, 346, px + 12, 1000), paint(mix('#000000', '#8a8a84', light * 0.8)))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(px - 150, 1060, px + 150, 1110), 8, 8), paint(mix('#000000', '#6a6a64', light)))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(px - 70, 820, px + 70, 1070), 12, 12), paint(mix('#000000', '#b02020', light)))
        c.drawRect(skia.Rect(px - 50, 845, px + 50, 900), paint('#0b1410'))
        f = skia.Font(FONT, 110)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(px - 55, 640, px + 55, 780), 12, 12), paint(mix('#000000', '#f2f2ea', light * (0.4 + 0.6 * on))))
        c.drawString(num, px - f.measureText(num) / 2, 755, f, paint('#141414'))


def car_driver(c, x, y, sc, t, who=1.0, dome=0.0, eyes=1.0):
    """Drawn right after horror.car() with the same (x, y, sc): what's behind the windscreen. who 0..1 = the tall thin
    silhouette at the wheel (head touching the roof, two pinpoint eye glints); dome 0..1 = the interior light on
    (warm cabin glow, and the seat empty unless who > 0)."""
    c.save(); c.translate(x, y); c.scale(sc, sc)
    ws = skia.Path(); ws.moveTo(-150, -200); ws.lineTo(150, -200); ws.lineTo(118, -288); ws.lineTo(-118, -288); ws.close()
    c.save(); c.clipPath(ws, doAntiAlias=True)
    if dome > 0:
        c.drawRect(skia.Rect(-160, -300, 160, -190), paint('#d8a860', 0.75 * dome))
        glow(c, 0, -285, 160, '#ffe0a0', 0.8 * dome)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-108, -268, -18, -196), 14, 14), paint('#4a3424', dome))   # empty seat back
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-88, -286, -38, -262), 8, 8), paint('#3a281c', dome))      # headrest
    if who > 0:   # long narrow head bent under the roof, sloping thin shoulders
        hd = skia.Path(); hd.addOval(skia.Rect(-90, -330, -44, -234))
        c.drawPath(hd, paint("#020202", who))
        sh = skia.Path(); sh.moveTo(-104, -190); sh.lineTo(-96, -226); sh.quadTo(-72, -244, -50, -226); sh.lineTo(-30, -190); sh.close()
        c.drawPath(sh, paint('#020202', who))
        if eyes > 0:
            for ex in (-76, -56):
                c.drawCircle(ex, -272, 3.2, paint('#ffffff', who * eyes))
                glow(c, ex, -272, 14, '#ffffff', 0.5 * who * eyes)
    c.restore()
    c.drawLine(-150, -200, -118, -288, paint('#ffffff', 0.12, stroke=4))   # glare streaks on the glass
    c.drawLine(40, -200, 80, -288, paint('#ffffff', 0.10, stroke=10))
    c.restore()


def kiosk_frame(c, t, light=0.8, glare=1.0):
    """The kiosk's window frame and counter in the foreground (bottom: counter top with the register edge and a
    gum rack), faint reflections on the glass. Draw over forecourt()."""
    c.drawLine(-100, 200, 400, 1500, paint('#ffffff', 0.04 * glare, stroke=70))
    c.drawLine(650, 150, 1150, 1400, paint('#ffffff', 0.03 * glare, stroke=40))
    fr = mix('#000000', '#2a2c30', light)
    c.drawRect(skia.Rect(-400, -400, 30, H + 400), paint(fr)); c.drawRect(skia.Rect(W - 30, -400, W + 400, H + 400), paint(fr))
    c.drawRect(skia.Rect(-400, 1480, W + 400, 1530), paint(fr))
    g = skia.Paint(); g.setShader(lin_shader(0, 1530, 0, H, [mix('#000000', '#6a5a48', light), mix('#000000', '#3a3028', light)]))
    c.drawRect(skia.Rect(-400, 1530, W + 400, H + 400), g)
    c.drawRect(skia.Rect(700, 1560, 1100, 1700), paint(mix('#000000', '#c8c0b0', light * 0.8)))     # register
    c.drawRect(skia.Rect(730, 1580, 900, 1640), paint('#0b1410'))
    f = skia.Font(FONT, 46); c.drawString('$0.00', 745, 1630, f, paint('#3cff6a', 0.8))


def pump_console(c, t, press=0.0, talk=0.0, led2_on=1.0, light=0.75, buttons=True, p2_ready=0.0):
    """Close-up of the kiosk's pump control box: an intercom speaker grille with a red TALK light (talk 0..1 = it's
    speaking), and two big buttons PUMP 1 (READY, green) / PUMP 2 (LOCKED, red). press 0..1 = your finger nearing
    PUMP 2's button. p2_ready > 0.5 (fg02-a) = PUMP 2 unlocked, its LED flips to a green READY."""
    c.drawRect(FULL, paint(mix('#000000', '#3a3028', light)))
    body = skia.Rect(110, 330, 970, 1480)
    c.drawRRect(skia.RRect.MakeRectXY(body.makeOffset(14, 22), 40, 40), paint('#000000', 0.6, blur=20))
    c.drawRRect(skia.RRect.MakeRectXY(body, 40, 40), paint(mix('#000000', '#c9c2b2', light)))
    c.drawRRect(skia.RRect.MakeRectXY(body, 40, 40), paint('#000000', 0.4, stroke=6))
    # speaker grille
    for i in range(-5, 6):
        for j in range(-5, 6):
            if i * i + j * j <= 26:
                c.drawCircle(540 + i * 30, 600 + j * 30, 9, paint('#1a1815'))
    c.drawCircle(830, 420, 26, paint(mix('#300000', '#ff2020', talk)))
    if talk > 0.05:
        glow(c, 830, 420, 110, '#ff3030', 0.7 * talk)
    f = skia.Font(FONT, 40); c.drawString('TALK', 795, 490, f, paint('#2a2620'))
    # buttons
    for bx, lab, st, colr, on in ([] if not buttons else ((330, 'PUMP 1', 'READY', '#3cff6a', 1.0), (750, 'PUMP 2', 'READY' if p2_ready > 0.5 else 'LOCKED', '#3cff6a' if p2_ready > 0.5 else '#ff2b2b', led2_on))):
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(bx - 170, 930, bx + 170, 1290), 26, 26), paint('#000000', 0.35, blur=8))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(bx - 160, 920, bx + 160, 1270), 26, 26), paint(mix('#000000', '#2a2a2a', light * 1.2)))
        f1 = skia.Font(FONT, 92); c.drawString(lab, bx - f1.measureText(lab) / 2, 1060, f1, paint('#ffffff', 0.9))
        c.drawRect(skia.Rect(bx - 120, 1110, bx + 120, 1210), paint('#0a0f0c'))
        f2 = skia.Font(FONT, 78); c.drawString(st, bx - f2.measureText(st) / 2, 1190, f2, paint(colr, 0.35 + 0.65 * on))
        if on > 0.3:
            glow(c, bx, 1160, 150, colr, 0.35 * on)
    if press > 0:
        reach_hand(c, lerp(900, 760, ease(press)), lerp(700, 1040, ease(press)), 1.0, ang=-12, kind='you', light=0.75, curl=0.6)


def fuel_gauge(c, t, needle=1.0, dome=1.0, light=0.7):
    """Inside the dark car, close on the dashboard: the steering wheel's rim on the left, a big round fuel gauge
    (E ... F, pump icon) lit orange, its needle at needle (0 = E, 1 = F). The interior light is on (dome)."""
    c.drawRect(FULL, paint('#050404'))
    glow(c, 540, 200, 900, '#ffd890', 0.35 * dome)
    c.drawRect(skia.Rect(-400, 1250, W + 400, H + 400), paint(mix('#000000', '#1c1814', light)))     # dash top
    cx, cy, R = 600, 880, 330
    c.drawCircle(cx, cy, R + 40, paint('#0a0a0a'))
    c.drawCircle(cx, cy, R + 40, paint(mix('#000000', '#6a6a6a', light), 1, stroke=14))
    c.drawCircle(cx, cy, R, paint('#0d0b08'))
    glow(c, cx, cy, R, '#ff9a30', 0.18)
    a0, a1 = math.radians(215), math.radians(325)   # sweep from E (left) to F (right), across the top
    for k in range(9):
        a = a0 + (a1 - a0) * k / 8
        r0 = R * (0.78 if k % 4 == 0 else 0.86)
        c.drawLine(cx + r0 * math.cos(a), cy + r0 * math.sin(a), cx + R * 0.95 * math.cos(a), cy + R * 0.95 * math.sin(a),
                   paint('#ffb050', 0.95, stroke=12 if k % 4 == 0 else 6))
    f = skia.Font(FONT, 120)
    c.drawString('E', cx - R * 0.72 - 30, cy + 70, f, paint('#ffb050'))
    c.drawString('F', cx + R * 0.58 - 22, cy + 70, f, paint('#ffb050'))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(cx - 40, cy + 70, cx + 40, cy + 170), 8, 8), paint('#ffb050', 0.8))  # pump icon
    a = a0 + (a1 - a0) * needle + 0.02 * math.sin(t * 9)
    c.drawLine(cx, cy, cx + R * 0.9 * math.cos(a), cy + R * 0.9 * math.sin(a), paint('#ff4020', 1, stroke=16))
    glow(c, cx + R * 0.8 * math.cos(a), cy + R * 0.8 * math.sin(a), 90, '#ff6030', 0.6)
    c.drawCircle(cx, cy, 40, paint('#2a2a2a'))
    # steering wheel rim crossing the left edge
    c.drawArc(skia.Rect(-900, 300, 260, 1700), -60, 120, False, paint(mix('#000000', '#2a2622', light), 1, stroke=90))


def face_on_glass(c, t, lt, k=1.0, light=0.85):
    """Jump scare: the Visitor's face pressed to the kiosk window right in front of you, two long grey hands flat on
    the glass beside it, its breath fogging the pane. k 0..1 = how far it has lunged in."""
    sc = lerp(0.6, 1.05, ease_out(k)) + 0.01 * lt
    glow(c, 540, 820, 700, '#f4fbff', 0.15 * light)
    for side in (-1, 1):   # hands, palms flat on the glass (fingers up)
        c.save(); c.translate(540 + side * lerp(330, 420, k), lerp(1250, 1080, k)); c.rotate(180 + side * 12)
        reach_hand(c, 0, 0, 0.9 * sc, kind='it', light=light, curl=0.0)
        c.restore()
    scare_face(c, 540, 820, sc, t, open_=ease(seg(lt, 0.2, 0.9)), tilt=-4)
    fog = skia.Paint(AntiAlias=True); fog.setShader(rad_shader(540, 1080, 300, [('#dfe8ee', 0.35 * k), ('#dfe8ee', 0.0)]))
    c.drawCircle(540, 1080, 300, fog)
    c.drawLine(-100, 200, 400, 1500, paint('#ffffff', 0.05, stroke=70))


# ================================================================ fg02 shots (both branches)
def pump_display(c, t, spin=1.0, dollars=None, gallons='0.000', light=0.75, nozzle=1.0, rel=0.0):
    """Close-up of pump 2's face: red housing, number board '2' on top, a green LCD with SALE $ spinning by itself
    (spin 0..1 = speed; dollars = fixed text instead) and GALLONS stuck at 0.000, the nozzle gone from its holster and
    its black hose running off frame toward the car (nozzle 1 = hose taut, twitching)."""
    c.drawRect(FULL, paint(mix('#000000', '#2a2c30', light * 0.6)))
    glow(c, 540, 200, 900, '#f4fbff', 0.25 * light)
    body = skia.Rect(150, 260, 930, 1560)
    c.drawRRect(skia.RRect.MakeRectXY(body.makeOffset(16, 24), 30, 30), paint('#000000', 0.6, blur=20))
    g = skia.Paint(AntiAlias=True); g.setShader(lin_shader(150, 0, 930, 0, [mix('#000000', '#d02626', light), mix('#000000', '#8a1616', light)]))
    c.drawRRect(skia.RRect.MakeRectXY(body, 30, 30), g)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(400, 120, 680, 300), 16, 16), paint(mix('#000000', '#f2f2ea', light)))
    f = skia.Font(FONT, 170); c.drawString('2', 540 - f.measureText('2') / 2, 280, f, paint('#141414'))
    # LCD
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(210, 360, 870, 860), 18, 18), paint('#101010'))
    c.drawRect(skia.Rect(240, 390, 840, 830), paint('#0a1a0e'))
    glow(c, 540, 600, 420, '#3cff6a', 0.12 * light + 0.05)
    fl = skia.Font(FONT, 54); fb = skia.Font(FONT, 170)
    c.drawString('SALE $', 270, 460, fl, paint('#3cff6a', 0.7))
    if dollars is None:
        v = (t * 37.3 * spin) % 1000
        dollars = '%06.2f' % v
    c.drawString(dollars, 830 - fb.measureText(dollars), 620, fb, paint('#5cff86'))
    c.drawString('GALLONS', 270, 690, fl, paint('#3cff6a', 0.7))
    c.drawString(gallons, 830 - fb.measureText(gallons), 830 - 14, skia.Font(FONT, 130), paint('#ff4a3a', 0.95))
    # empty holster + hose leaving frame right
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(250, 980, 470, 1260), 20, 20), paint('#141414'))
    c.drawString('EMPTY', 268, 1310, skia.Font(FONT, 60), paint('#ffffff', 0.0))
    tw = 8 * math.sin(t * 31) * nozzle
    hp = skia.Path(); hp.moveTo(360, 1140); hp.cubicTo(380, 1420 + tw, 820, 1380 - tw, 1300, 1240 + tw * 2)
    c.drawPath(hp, paint('#050505', 1, stroke=46))
    c.drawPath(hp, paint('#ffffff', 0.12, stroke=6))
    # button pad
    for i in range(3):
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(560 + i * 110, 1000, 650 + i * 110, 1080), 10, 10), paint(mix('#000000', '#e8e2d0', light)))
    c.drawLine(-100, 300, 500, 1700, paint('#ffffff', 0.05, stroke=60))


def receipt(c, t, lt, lines, out=1.0, hl=(), light=0.8):
    """The register's thermal printer pushing out a receipt toward camera; out 0..1 = how much has printed. lines =
    list of strings, rows in hl printed red."""
    c.drawRect(FULL, paint(mix('#000000', '#2a2520', light)))
    r = rng_for(305)
    for i in range(40):
        c.drawCircle(r.random() * W, r.random() * H, 2 + r.random() * 3, paint('#3a332b', 0.8))
    # register body at the bottom
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(80, 1180, 1000, 1900), 40, 40), paint(mix('#000000', '#c8c0b0', light)))
    c.drawRect(skia.Rect(200, 1200, 880, 1240), paint('#141414'))   # paper slot
    c.drawRect(skia.Rect(180, 1330, 560, 1450), paint('#0b1410'))
    c.drawString('$0.00', 210, 1425, skia.Font(FONT, 96), paint('#3cff6a', 0.85))
    top = 1220 - 1000 * ease_out(out)
    c.save(); c.clipRect(skia.Rect(-400, -400, W + 400, 1222))
    c.drawRect(skia.Rect(250 + 10, top + 16, 830 + 10, 1222), paint('#000000', 0.45, blur=14))
    c.drawRect(skia.Rect(250, top, 830, 1222), paint('#f1eee6'))
    for k in range(0, 600, 30):   # zigzag tear edge
        p = skia.Path(); p.moveTo(250 + k, top); p.lineTo(265 + k, top - 12); p.lineTo(280 + k, top); p.close()
        c.drawPath(p, paint('#f1eee6'))
    y = top + 80
    for i, ln in enumerate(lines):
        big = i in hl
        f = skia.Font(FONT, 76 if big else 58)
        c.drawString(ln, 540 - f.measureText(ln) / 2, y, f, paint('#b01818' if big else '#2a2a2a'))
        y += 92 if big else 74
    c.restore()
    glow(c, 540, 700, 600, '#eef6ff', 0.12)


def rear_window(c, t, hand=0.0, fog=0.0, write=0.0, word='RUN', tag=0.0, light=0.7, slap=0.0):
    """Outside the dark car, close on its rear side window under the canopy light: dark door panel, the back seat a
    black hollow behind the glass. hand 0..1 = a long grey hand slapping flat on the inside of the glass (slap 0..1 =
    the impact squash); fog 0..1 = breath fog; write 0..1 = a word drawn in the fog from inside; tag 0..1 = a red
    FERNHILL GAS name tag pressed to the glass from inside."""
    c.drawRect(FULL, paint(mix('#000000', '#1f2328', light)))
    # door panel + window frame
    c.drawRect(skia.Rect(-400, 1180, W + 400, H + 400), paint(mix('#000000', '#2b3036', light)))
    c.drawLine(-400, 1260, W + 400, 1240, paint(mix('#000000', '#8a8d90', light), 1, stroke=10))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(700, 1320, 900, 1370), 14, 14), paint(mix('#000000', '#6a6d70', light)))  # handle
    win = skia.Path(); win.moveTo(60, 1160); win.lineTo(1020, 1160); win.lineTo(1000, 360); win.lineTo(220, 330); win.close()
    c.drawPath(win, paint('#000000', 1, stroke=60))
    c.save(); c.clipPath(win, doAntiAlias=True)
    c.drawRect(FULL, paint('#030405'))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(120, 700, 980, 1220), 60, 60), paint('#0d0b0a'))   # seat back in the dark
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(380, 520, 640, 700), 30, 30), paint('#0a0908'))    # headrest
    if tag > 0:
        c.save(); c.translate(560, 820 + 30 * (1 - tag)); c.rotate(-6)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-250, -110, 250, 110), 16, 16), paint('#000000', 0.5 * tag, blur=10))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-240, -100, 240, 100), 16, 16), paint('#b01818', tag))
        c.drawRect(skia.Rect(-240, -100, 240, -40), paint('#f2f2ea', tag))
        f = skia.Font(FONT, 44); s_ = 'FERNHILL GAS'; c.drawString(s_, -f.measureText(s_) / 2, -56, f, paint('#b01818', tag))
        f = skia.Font(FONT, 96); s_ = 'DALE'; c.drawString(s_, -f.measureText(s_) / 2, 40, f, paint('#ffffff', tag))
        f = skia.Font(FONT, 40); s_ = 'NIGHT CLERK'; c.drawString(s_, -f.measureText(s_) / 2, 86, f, paint('#ffffff', 0.85 * tag))
        c.restore()
    if hand > 0:
        sq = 1 - 0.06 * slap
        c.save(); c.translate(560, lerp(1500, 790, ease_out(hand))); c.rotate(184); c.scale(1.0, sq)
        reach_hand(c, 0, 0, 1.35, kind='it', light=0.9, curl=0.0)
        c.restore()
    if fog > 0:
        fp = skia.Paint(AntiAlias=True); fp.setShader(rad_shader(560, 780, 520, [('#cfd8de', 0.55 * fog), ('#cfd8de', 0.25 * fog), ('#cfd8de', 0.0)], [0, 0.6, 1]))
        c.drawRect(FULL, fp)
    if write > 0:   # finger-drawn letters wiped clear through the fog
        f = skia.Font(FONT, 300)
        wdt = f.measureText(word)
        c.save(); c.clipRect(skia.Rect(560 - wdt / 2 - 20, 0, 560 - wdt / 2 + wdt * write + 10, H))
        c.drawString(word, 560 - wdt / 2, 900, f, paint('#000000', 0.9))
        for k in range(5):   # drips
            dx = 560 - wdt / 2 + 40 + k * wdt / 5
            c.drawLine(dx, 880, dx, 880 + 120 * ease(seg(write, 0.6, 1.0)) * (0.5 + 0.5 * ((k * 7) % 3) / 2), paint('#000000', 0.7, stroke=10))
        c.restore()
    c.restore()
    c.drawLine(120, 380, 420, 1140, paint('#ffffff', 0.10 * light, stroke=40))   # canopy light glare streaks
    c.drawLine(700, 360, 860, 1140, paint('#ffffff', 0.06 * light, stroke=18))
    glow(c, 540, 120, 700, '#f4fbff', 0.25 * light)


def back_seat_scare(c, t, lt, k=1.0, light=0.75):
    """Jump scare: the car's rear door flung open toward you; in the black back seat the Visitor's face lunges out,
    one long grey hand gripping the door frame."""
    c.drawRect(FULL, paint('#020203'))
    glow(c, 540, 300, 900, '#f4fbff', 0.18 * light)
    # door frame edges (the open door swings off to the right, toward camera)
    c.drawRect(skia.Rect(-400, -400, 70, H + 400), paint(mix('#000000', '#2b3036', light)))
    sw = lerp(0.0, 1.0, ease_out(k))
    door = skia.Path(); door.moveTo(lerp(1010, 880, sw), -400); door.lineTo(W + 400, -400); door.lineTo(W + 400, H + 400); door.lineTo(lerp(1010, 880, sw), H + 400); door.close()
    c.drawPath(door, paint(mix('#000000', '#22262b', light)))
    c.drawRect(skia.Rect(-400, 1500, W + 400, H + 400), paint(mix('#000000', '#14120f', light)))   # sill
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(140, 1050, 960, 1600), 60, 60), paint('#070605'))   # seat
    sc = lerp(0.55, 1.0, ease_out(k)) + 0.012 * lt
    for side in (-1, 1):   # long grey hands gripping the door sill, fingers up
        c.save(); c.translate(540 + side * lerp(300, 400, k), lerp(1500, 1260, ease_out(k))); c.rotate(180 + side * 14)
        reach_hand(c, 0, 0, 0.85 * sc, kind='it', light=light, curl=0.2)
        c.restore()
    scare_face(c, 520, 800, sc, t, open_=ease(seg(lt, 0.2, 0.9)), tilt=-7)


FERN_BACK = [("(ON THE BACK)", 46, '#555555'),
             ("", 10, '#000000'),
             ("IF THE LIGHTS EVER", 56, '#1b1b1b'), ("GO OUT, IT CAN", 56, '#1b1b1b'), ("COME INSIDE.", 56, '#1b1b1b'),
             ("", 16, '#000000'),
             ("THE BREAKER IS", 56, '#1b1b1b'), ("OUT BACK.", 56, '#1b1b1b'),
             ("", 20, '#000000'),
             ("- MAE", 52, '#1b1b1b')]


def breaker_panel(c, t, flip=0.0, light=0.65, hand=1.0):
    """The kiosk's grey breaker box, door open: rows of small black breakers and one big lever labelled CANOPY in red
    tape. flip 0..1 = thrown from ON (up) to OFF (down), your navy-sleeved hand on it."""
    c.drawRect(FULL, paint(mix('#000000', '#2a2622', light * 0.7)))
    box = skia.Rect(140, 260, 940, 1520)
    c.drawRRect(skia.RRect.MakeRectXY(box.makeOffset(16, 24), 20, 20), paint('#000000', 0.6, blur=18))
    c.drawRRect(skia.RRect.MakeRectXY(box, 20, 20), paint(mix('#000000', '#8a8c8e', light)))
    c.drawRRect(skia.RRect.MakeRectXY(box.makeInset(40, 40), 10, 10), paint(mix('#000000', '#5a5c5e', light)))
    for row in range(6):
        for side in (0, 1):
            bx = 260 + side * 330; by = 360 + row * 100
            c.drawRect(skia.Rect(bx, by, bx + 220, by + 70), paint('#151515'))
            c.drawRect(skia.Rect(bx + 80, by + 18, bx + 140, by + 52), paint('#2a2a2a'))
    # big CANOPY lever
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(300, 990, 780, 1390), 20, 20), paint('#141414'))
    c.drawRect(skia.Rect(300, 1400, 780, 1480), paint('#c41212'))
    f = skia.Font(FONT, 72); s_ = 'CANOPY'; c.drawString(s_, 540 - f.measureText(s_) / 2, 1466, f, paint('#ffffff'))
    f2 = skia.Font(FONT, 52)
    c.drawString('ON', 330, 1070, f2, paint('#3cff6a', 0.9 * (1 - flip) + 0.25))
    c.drawString('OFF', 650, 1070, f2, paint('#ff4a3a', 0.25 + 0.75 * flip))
    a = lerp(-55, 55, ease(flip))
    c.save(); c.translate(500, 1260); c.rotate(a)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-34, -190, 34, 0), 16, 16), paint(mix('#000000', '#c8c8c0', light)))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-56, -230, 56, -170), 20, 20), paint('#b01818'))
    c.restore()
    c.drawCircle(500, 1260, 40, paint('#2a2a2a'))
    if hand > 0:
        hx = 500 + 200 * math.sin(math.radians(a)); hy = 1260 - 200 * math.cos(math.radians(a))
        reach_hand(c, hx + 10, hy + 40, 0.9, ang=-10, kind='you', light=0.7, curl=0.8)


def lights_out(c, t, lt, out=1.0, who=1.0, near=0.0, light=0.55):
    """The forecourt seen from the kiosk with the canopy dead (out 0..1): only the kiosk's own light spilling onto the
    asphalt, the price sign glowing far off, and the Visitor standing out there, walking toward the glass (near 0..1)."""
    forecourt(c, t, flick=1.0, light=light, lamps_off=out)
    sp = skia.Paint(AntiAlias=True); sp.setShader(rad_shader(540, 1600, 900, [('#e8f5d0', 0.22 * out), ('#e8f5d0', 0.0)]))
    c.drawRect(FULL, sp)
    if out > 0.5:   # only the kiosk's own light reaches out there
        darkness(c, 540, 1350, 760, dark=0.7 * out, warm='#e8f5d0', tint=0.04)
    if who > 0:
        h = lerp(700, 1900, ease_in(near))
        y = lerp(1260, 2150, ease_in(near))
        from characters import visitor as _cv
        _cv(c, 540 + 30 * math.sin(t * 0.7), y, h, t * 1.4, view='front', light=0.6 + 0.3 * near, rim='#e8f5d0', rim_a=0.8, alpha=who)
    kiosk_frame(c, t, light=0.6, glare=1.2)


def kiosk_door(c, t, swing=0.0, ajar=0.0, light=0.6, sign=1.0):
    """Inside the kiosk looking at its glass front door: a brass bell on a curled bracket above it (swing = bell
    swinging, it just rang), a red OPEN sign on the glass, black night outside, the door ajar by ajar 0..1."""
    c.drawRect(FULL, paint(mix('#000000', '#3a3630', light)))
    # wall + floor
    c.drawRect(skia.Rect(-400, 1500, W + 400, H + 400), paint(mix('#000000', '#4a463e', light)))
    for k in range(8):
        c.drawLine(-200 + k * 200, 1500, -600 + k * 300, H + 200, paint('#000000', 0.25, stroke=4))
    frame = skia.Rect(250, 380, 830, 1500)
    c.drawRect(frame.makeOutset(30, 30), paint(mix('#000000', '#7a7c80', light)))
    c.drawRect(frame, paint('#020304'))
    c.drawRect(skia.Rect(250, 880, 250 + 580 * ajar, 1500), paint('#000000'))
    # door leaf (glass in a thin frame), swinging in on its left hinge
    w = 580 * (1 - 0.35 * ajar)
    c.drawRect(skia.Rect(250, 380, 250 + w, 1500), paint('#000000', 0.0))
    c.drawRect(skia.Rect(250, 380, 250 + w, 1500), paint(mix('#000000', '#9a9ca0', light), 1, stroke=22))
    c.drawRect(skia.Rect(250 + w - 110, 900, 250 + w - 70, 1100), paint(mix('#000000', '#c8c8c0', light)))   # push bar
    if sign > 0:
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(370, 560, 700, 700), 12, 12), paint('#1a0404'))
        neon_text(c, 'OPEN', 535, 650, 96, '#ff3030', on=0.9 * flicker(t, 4, dead=0.1))
    c.drawLine(300, 420, 520, 1450, paint('#ffffff', 0.05, stroke=50))
    # bell
    c.drawLine(540, 250, 540, 300, paint('#2a2a2a', 1, stroke=10))
    c.drawArc(skia.Rect(540, 230, 640, 330), 180, 180, False, paint('#2a2a2a', 1, stroke=8))
    a = 28 * swing * math.sin(t * 24)
    c.save(); c.translate(640, 300); c.rotate(a)
    b = skia.Path(); b.moveTo(-50, 110); b.quadTo(-50, 10, 0, 10); b.quadTo(50, 10, 50, 110); b.close()
    c.drawPath(b, paint(mix('#000000', '#d4a64a', light + 0.2)))
    c.drawCircle(0, 118, 14, paint('#6a4a1a'))
    glow(c, -10, 60, 60, '#ffe0a0', 0.3)
    c.restore()
    glow(c, 540, 200, 700, '#e8f5d0', 0.22 * light)


def inside_scare(c, t, lt, k=1.0):
    """Jump scare inside the dark kiosk: its face lunges in beside you out of the black, lit green from below by the
    register's display, a long grey hand on the counter edge."""
    c.drawRect(FULL, paint('#010201'))
    sc = lerp(0.55, 1.02, ease_out(k)) + 0.012 * lt
    scare_face(c, 540, 820, sc, t, open_=ease(seg(lt, 0.2, 0.9)), tilt=8)
    g = skia.Paint(AntiAlias=True); g.setShader(lin_shader(0, H, 0, 400, [('#3cff6a', 0.30), ('#3cff6a', 0.0)]))
    c.drawRect(FULL, paint('#000000', 0.0)); c.drawRect(FULL, g)
    c.drawRect(skia.Rect(-400, 1530, W + 400, H + 400), paint('#14110e'))   # counter
    c.drawRect(skia.Rect(640, 1560, 1040, 1700), paint('#2a2824'))
    c.drawRect(skia.Rect(670, 1580, 840, 1640), paint('#0b1410'))
    c.drawString('$0.00', 685, 1630, skia.Font(FONT, 46), paint('#3cff6a', 0.9))
    c.save(); c.translate(260, 1560); c.rotate(200)
    reach_hand(c, 0, 0, 0.8, kind='it', light=0.6, curl=0.5)
    c.restore()
