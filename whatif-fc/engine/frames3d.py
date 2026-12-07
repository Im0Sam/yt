"""Show Blender-rendered frames (episodes/<slug>/build/frames/f_####.png, 30 fps numbering f = round(t*30)+1) inside
the normal 2D pipeline, plus the multi-option vote card used by the 3D series.
Shots rendered 'on twos' only have every other frame: draw() falls back to the nearest earlier frame that exists."""
import pathlib, math
import skia
from lib import W, H, FONT, paint, ease, ease_out, seg
import horror

_CACHE = {}


def here(file):
    return pathlib.Path(file).resolve().parent


def _img(path):
    im = _CACHE.get(path)
    if im is None:
        im = skia.Image.open(str(path))
        if len(_CACHE) > 24:
            _CACHE.clear()
        _CACHE[path] = im
    return im


def frame_path(ep, t):
    d = ep / 'build' / 'frames'
    f = round(t * 30) + 1
    for k in range(f, max(0, f - 6), -1):
        p = d / f'f_{k:04d}.png'
        if p.exists():
            return p
    for k in range(f + 1, f + 4):
        p = d / f'f_{k:04d}.png'
        if p.exists():
            return p
    return None


def draw(c, ep, t, blur=0.0):
    p = frame_path(ep, t)
    if p is None:
        c.drawRect(skia.Rect(0, 0, W, H), paint('#000000'))
        return
    pt = skia.Paint(AntiAlias=True)
    if blur:
        pt.setImageFilter(skia.ImageFilters.Blur(blur, blur))
    c.drawImageRect(_img(p), skia.Rect(0, 0, W, H), skia.SamplingOptions(skia.FilterMode.kLinear), pt)
    # soft bloom: the bright parts glow a little (screen blend of a blurred copy)
    bl = skia.Paint(); bl.setImageFilter(skia.ImageFilters.Blur(22, 22)); bl.setBlendMode(skia.BlendMode.kScreen); bl.setAlphaf(0.18)
    c.drawImageRect(_img(p), skia.Rect(0, 0, W, H), skia.SamplingOptions(skia.FilterMode.kLinear), bl)


def vote_card(c, t, lt, question, options, footer=None, y=400):
    """options = [(letter, label, fill), ...] (2-4 of them). Question in white, option cards popping in one by one."""
    al = ease(seg(lt, 0.0, 0.3))
    f = skia.Font(FONT, 92)
    for ln in question.split('\n'):
        c.drawString(ln, 540 - f.measureText(ln) / 2 + 4, y + 6, f, paint('#000000', 0.6 * al, blur=6))
        c.drawString(ln, 540 - f.measureText(ln) / 2, y, f, paint('#ffffff', al))
        y += 96
    y0 = y - 6
    for i, (letter, label, fill) in enumerate(options):
        pulse = 1 + 0.035 * math.sin(t * 6 + i * 2.1) * (lt > 1.2)
        horror.vote_option(c, y0 + i * 180, letter, label, fill, ease_out(seg(lt, 0.15 + 0.25 * i, 0.45 + 0.25 * i)), pulse)
    if footer:
        f3 = skia.Font(FONT, 60)
        c.drawString(footer, 540 - f3.measureText(footer) / 2, y0 + len(options) * 180 + 60, f3,
                     paint('#ffcc33', ease(seg(lt, 0.9, 1.3))))
