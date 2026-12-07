"""Motion-comic shots from illustrated keyframe panels (episodes/<slug>/build/up/<name>.png, already upscaled).
A shot is a list of panels shown in order (limited animation, like anime holds), each filling the 9:16 frame around a
focal point, with a slow push, a small punch-in on every cut and optional handheld drift."""
import math
import skia
from lib import W, H, paint, ease, ease_out, seg

_CACHE = {}


def img(ep, name):
    k = (str(ep), name)
    if k not in _CACHE:
        _CACHE[k] = skia.Image.open(str(ep / 'build' / 'up' / f'{name}.png'))
    return _CACHE[k]


def draw(c, ep, name, zoom=1.0, fx=0.5, fy=0.45, blur=0.0, alpha=1.0, dx=0.0, dy=0.0):
    """Fill the frame with panel `name`, zoomed around its point (fx, fy) (0..1 of the panel)."""
    im = img(ep, name)
    w, h = im.width(), im.height()
    s = max(W / w, H / h) * zoom
    x = W / 2 - fx * w * s + dx
    y = H / 2 - fy * h * s + dy
    x = min(0.0, max(W - w * s, x))       # never show past the panel's edge
    y = min(0.0, max(H - h * s, y))
    p = skia.Paint(AntiAlias=True); p.setAlphaf(alpha)
    if blur:
        p.setImageFilter(skia.ImageFilters.Blur(blur, blur))
    c.drawImageRect(im, skia.Rect(x, y, x + w * s, y + h * s), skia.SamplingOptions(skia.CubicResampler.Mitchell()), p)


def sequence(c, ep, t, t0, t1, frames, zoom=(1.0, 1.08), fx=0.5, fy=0.45, punch=0.05, drift=4.0):
    """frames = [(name, start_time), ...] within [t0, t1): show the latest one whose start <= t. The whole shot pushes
    from zoom[0] to zoom[1]; each cut adds a small punch-in that settles in 0.25 s."""
    cur, st = frames[0]
    for n, s in frames:
        if t >= s:
            cur, st = n, s
    k = ease(seg(t, t0, t1))
    z = zoom[0] + (zoom[1] - zoom[0]) * k + punch * math.exp(-max(0.0, t - st) * 12)
    ddx = drift * math.sin(t * 1.3) + 0.6 * drift * math.sin(t * 3.7)
    ddy = drift * math.sin(t * 1.1 + 1) + 0.6 * drift * math.sin(t * 2.9)
    fxx = fx(cur) if callable(fx) else fx
    fyy = fy(cur) if callable(fy) else fy
    draw(c, ep, cur, z, fxx, fyy, dx=ddx, dy=ddy)
    return cur, t - st
