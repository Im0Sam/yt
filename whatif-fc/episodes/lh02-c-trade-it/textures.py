"""Flat textures for Last $100 Ep 2 (C: he traded it): NOVA COIN screens (fictional app), Mom's text, dawn window."""
import pathlib, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = pathlib.Path(__file__).parent
OUT = HERE / 'build' / 'tex'; OUT.mkdir(parents=True, exist_ok=True)
FONT = str(HERE.parent.parent / 'engine' / 'fonts' / 'BebasNeue-Regular.ttf')
F = lambda s: ImageFont.truetype(FONT, s)


def center(d, y, txt, size, fill, W):
    f = F(size); w = d.textlength(txt, font=f); d.text(((W - w) / 2, y), txt, font=f, fill=fill)


def phone(name, bg, clock, batt, draw):
    W, H = 540, 1170
    im = Image.new('RGB', (W, H), bg); d = ImageDraw.Draw(im)
    d.text((40, 26), clock, font=F(34), fill=(235, 235, 235)); d.text((W - 110, 26), batt, font=F(34), fill=(235, 235, 235))
    draw(d, W, H); im.save(OUT / f'{name}.png')


def chart(d, W, seed, up, col):
    r = random.Random(seed); pts = []
    y = 860 if up else 470
    for i in range(30):
        y += (r.uniform(-34, 18) - 9) if up else (r.uniform(-14, 30) + 11)
        y = max(500, min(880, y)); pts.append((40 + i * 15.5, y))
    pts.append((W - 30, 505 if up else 880))
    d.line(pts, fill=col, width=9)


def nova(name, clock, price, pct, sub, up, seed):
    col = (60, 230, 120) if up else (240, 60, 60)
    def draw(d, W, H):
        d.text((40, 110), 'NOVA COIN', font=F(64), fill=(210, 210, 220))
        d.text((40, 180), price, font=F(150), fill=(255, 255, 255))
        d.text((40, 330), pct, font=F(84), fill=col)
        chart(d, W, seed, up, col)
        d.rounded_rectangle((40, 960, W - 40, 1080), 26, fill=col); center(d, 980, sub, 72, (255, 255, 255), W)
    phone(name, (10, 14, 24) if up else (26, 8, 10), clock, '64%' if up else '9%', draw)


nova('app_up', '6:12 AM', '$160.40', '+60.4% OVERNIGHT', 'YOUR $100 -> $160', True, 7)
nova('app_down1', '12:31 PM', '$97.20', '-39% TODAY', 'PRICE FALLING', False, 3)
nova('app_down2', '12:33 PM', '$52.10', '-67% TODAY', 'YOU HAVE $52.10', False, 5)


def mom(d, W, H):
    d.rectangle((0, 70, W, 190), fill=(28, 28, 32)); center(d, 92, 'MOM', 76, (255, 255, 255), W)
    y = 260
    for t in ('STILL HAVE THE', '$100 SAFE?'):
        pass
    d.rounded_rectangle((30, y, W - 30, y + 460), 40, fill=(60, 60, 68))
    for i, (t, c) in enumerate((('STILL HAVE THE', (255, 255, 255)), ('$100 SAFE?', (255, 204, 51)), ('WORKING A DOUBLE', (255, 255, 255)),
                                ('TONIGHT. LOVE YOU', (255, 255, 255)))):
        d.text((62, y + 24 + i * 86), t, font=F(74), fill=c)
    # a small drawn heart (no emoji font)
    hx, hy = 64, y + 375
    d.ellipse((hx, hy, hx + 34, hy + 34), fill=(235, 60, 80)); d.ellipse((hx + 28, hy, hx + 62, hy + 34), fill=(235, 60, 80))
    d.polygon([(hx + 2, hy + 24), (hx + 60, hy + 24), (hx + 31, hy + 62)], fill=(235, 60, 80))
    d.text((50, y + 480), 'DELIVERED 12:34 PM', font=F(38), fill=(150, 150, 160))
    d.rounded_rectangle((30, H - 140, W - 30, H - 50), 40, outline=(90, 90, 100), width=4)
    d.text((70, H - 124), 'REPLY...', font=F(52), fill=(120, 120, 130))
phone('app_mom', (12, 12, 14), '12:34 PM', '9%', mom)

# dawn through the dorm window (rain stopped, pale blue-pink sky with a few drops)
W, H = 512, 1024
im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im); r = random.Random(4)
for y in range(H):
    k = y / H
    d.line((0, y, W, y), fill=(int(70 + 150 * k), int(110 + 90 * k), int(190 - 10 * k)))
for i in range(40):
    x = r.uniform(0, W); y = r.uniform(0, H); s = r.uniform(3, 8); d.ellipse((x, y, x + s, y + s * 1.3), fill=(220, 225, 240))
im = im.filter(ImageFilter.GaussianBlur(1.0)); im.save(OUT / 'dawn.png')
print('textures ok')
