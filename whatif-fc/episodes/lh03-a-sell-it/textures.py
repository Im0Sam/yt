"""Flat textures for Last $100 Ep 3 (A: he sold it): Trent's post on a fictional video app (views climbing, the clue
comment), Mom calling, the bully's REC screen, rain on night glass."""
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
    draw(d, W, H, im); im.save(OUT / f'{name}.png')


def clip_thumb(im, box):
    """A blurry hallway 'video' of Eli: blue-grey lockers, a grey hoodie figure with a sad face, red REC dot."""
    x0, y0, x1, y1 = box
    t = Image.new('RGB', (x1 - x0, y1 - y0), (62, 70, 82)); d = ImageDraw.Draw(t); w, h = t.size
    for k in range(0, w, 46): d.rectangle((k, 0, k + 40, h * 0.62), fill=(48, 70, 98))
    d.rectangle((0, h * 0.62, w, h), fill=(120, 118, 110))
    cx = w // 2
    d.rounded_rectangle((cx - 120, h * 0.42, cx + 120, h + 30), 70, fill=(84, 86, 92))          # hoodie
    d.ellipse((cx - 72, h * 0.2, cx + 72, h * 0.2 + 150), fill=(120, 78, 52))                     # face
    d.ellipse((cx - 80, h * 0.16, cx + 80, h * 0.16 + 80), fill=(25, 18, 14))                     # curly hair
    for dx in (-28, 28): d.ellipse((cx + dx - 9, h * 0.2 + 62, cx + dx + 9, h * 0.2 + 80), fill=(20, 16, 14))
    d.arc((cx - 26, h * 0.2 + 104, cx + 26, h * 0.2 + 136), 200, 340, fill=(40, 20, 16), width=5)  # frown
    t = t.filter(ImageFilter.GaussianBlur(1.6)); d = ImageDraw.Draw(t)
    d.ellipse((24, 24, 50, 50), fill=(255, 40, 40))
    # play triangle
    d.polygon([(cx - 34, h * 0.55), (cx - 34, h * 0.55 + 80), (cx + 40, h * 0.55 + 40)], fill=(255, 255, 255))
    im.paste(t, (x0, y0))


def post(name, clock, views, comments, clue=False):
    def draw(d, W, H, im):
        d.text((40, 96), 'CLIPZ', font=F(56), fill=(255, 255, 255))
        d.ellipse((40, 176, 110, 246), fill=(40, 90, 50)); d.text((126, 182), '@TRENT.V', font=F(52), fill=(255, 255, 255))
        clip_thumb(im, (40, 270, W - 40, 700))
        d.text((40, 716), 'BROKE BOY LOST HIS', font=F(60), fill=(255, 255, 255))
        d.text((40, 776), "MOM'S $100 LOL", font=F(60), fill=(255, 255, 255))
        d.text((40, 850), views, font=F(92), fill=(255, 204, 51))
        d.text((40 + d.textlength(views, font=F(92)) + 16, 884), 'VIEWS', font=F(52), fill=(200, 200, 205))
        y = 960
        for i, (u, c) in enumerate(comments):
            hl = clue and i == 0
            if hl: d.rounded_rectangle((28, y - 8, W - 28, y + 88), 18, fill=(60, 52, 24), outline=(255, 204, 51), width=4)
            d.text((44, y), u, font=F(38), fill=(255, 204, 51) if hl else (150, 150, 160))
            d.text((44, y + 38), c, font=F(46), fill=(255, 255, 255))
            y += 104
    phone(name, (14, 14, 18), clock, '12%', draw)


post('post1', '9:41 PM', '2.1K', [('MIKE_R', 'LMAOOO'), ('KAYLA.J', 'NOT THE SHOES')])
post('post2', '10:15 PM', '9.8K', [('DANNY.P', 'HE REALLY TRADED RENT'), ('MIKE_R', 'LMAOOO')])
post('post3', '11:02 PM', '31K', [('ROSAS_DINER', "WE'RE HIRING. ASK FOR ROSA."), ('DANNY.P', 'HE REALLY TRADED RENT')], clue=True)


def call(d, W, H, im):
    for y in range(H):
        k = y / H; d.line((0, y, W, y), fill=(int(20 + 18 * k), int(40 + 30 * k), int(36 + 20 * k)))
    center(d, 170, 'INCOMING CALL', 52, (200, 220, 210), W)
    d.ellipse((W // 2 - 110, 280, W // 2 + 110, 500), fill=(80, 96, 90)); center(d, 318, 'M', 150, (240, 240, 240), W)
    center(d, 540, 'MOM', 140, (255, 255, 255), W)
    center(d, 700, '3 MISSED CALLS', 50, (255, 120, 110), W)
    for cx, col, lab in ((140, (230, 60, 60), 'DECLINE'), (W - 140, (60, 200, 100), 'ANSWER')):
        d.ellipse((cx - 70, 900, cx + 70, 1040), fill=col); center(d, 1048, '', 10, col, W)
        f = F(40); w = d.textlength(lab, font=f); d.text((cx - w / 2, 1050), lab, font=f, fill=(230, 230, 230))
phone('call', (10, 10, 12), '11:04 PM', '11%', call)


def rec(d, W, H, im):
    d.rectangle((0, 0, W, H), fill=(60, 64, 72))
    for k in range(9): d.rectangle((0, 120 + k * 120, W, 180 + k * 120), fill=(70, 74, 82))
    d.ellipse((40, 90, 80, 130), fill=(255, 40, 40)); d.text((95, 86), 'REC 00:04', font=F(52), fill=(255, 255, 255))
    d.ellipse((W // 2 - 60, H - 170, W // 2 + 60, H - 50), outline=(255, 255, 255), width=8); d.ellipse((W // 2 - 40, H - 150, W // 2 + 40, H - 70), fill=(255, 40, 40))
phone('app_rec', (0, 0, 0), '12:40 PM', '40%', rec)

# rain streaks on night glass (tileable vertically), same as lh01
W, H = 512, 1024
im = Image.new('RGB', (W, H), (8, 14, 30)); d = ImageDraw.Draw(im); r = random.Random(9)
for i in range(260):
    x = r.uniform(0, W); y = r.uniform(0, H); L = r.uniform(30, 140); c = r.randint(60, 120)
    for yy in (y, y - H):
        d.line((x, yy, x + r.uniform(-3, 3), yy + L), fill=(c, c + 20, c + 50), width=r.choice((1, 2, 2, 3)))
for i in range(60):
    x = r.uniform(0, W); y = r.uniform(0, H); s = r.uniform(3, 9); d.ellipse((x, y, x + s, y + s * 1.3), fill=(140, 160, 190))
im = im.filter(ImageFilter.GaussianBlur(1.2)); im.save(OUT / 'rain.png')
print('textures ok')
