"""Flat textures for the anime 60 s cut (copied from lh01-hundred-left) (phone screens, the $100 note, Mom's note, rain on glass) -> build/tex/*.png"""
import pathlib, random, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = pathlib.Path(__file__).parent
OUT = HERE / 'build' / 'tex'; OUT.mkdir(parents=True, exist_ok=True)
FONT = str(HERE.parent.parent / 'engine' / 'fonts' / 'BebasNeue-Regular.ttf')
F = lambda s: ImageFont.truetype(FONT, s)

def center(d, y, txt, size, fill, W):
    f = F(size); w = d.textlength(txt, font=f); d.text(((W - w) / 2, y), txt, font=f, fill=fill)

def phone(name, bg, draw):
    W, H = 540, 1170
    im = Image.new('RGB', (W, H), bg); d = ImageDraw.Draw(im)
    d.text((40, 26), '11:47 PM', font=F(34), fill=(235, 235, 235)); d.text((W - 120, 26), '12%', font=F(34), fill=(255, 90, 80))
    draw(d, W, H); im.save(OUT / f'{name}.png')

# 1. job listing
def job(d, W, H):
    d.rounded_rectangle((30, 120, W - 30, 220), 20, fill=(255, 255, 255)); d.text((60, 140), 'JOBS NEAR CAMPUS', font=F(60), fill=(30, 30, 30))
    d.rounded_rectangle((30, 260, W - 30, 900), 26, fill=(255, 255, 255))
    d.rectangle((30, 260, W - 30, 330), fill=(40, 150, 90)); d.text((60, 268), 'HELP WANTED', font=F(58), fill=(255, 255, 255))
    for i, (t, s, c) in enumerate((("ROSA'S DINER", 72, (20, 20, 20)), ('DISHWASHER · NIGHT SHIFT', 50, (60, 60, 60)), ('$12 / HOUR', 96, (40, 150, 90)),
                                    ('START TOMORROW 6 PM', 50, (60, 60, 60)), ('NO EXPERIENCE NEEDED', 44, (110, 110, 110)))):
        d.text((60, 360 + [0, 90, 160, 290, 360][i]), t, font=F(s), fill=c)
    d.rounded_rectangle((60, 960, W - 60, 1070), 30, fill=(40, 150, 90)); center(d, 975, 'APPLY', 80, (255, 255, 255), W)
phone('app_job', (232, 236, 240), job)

# 2. lucky spin (fictional, unbranded)
def spin(d, W, H):
    center(d, 120, 'LUCKY SPIN', 110, (255, 214, 60), W)
    cx, cy, r = W // 2, 560, 210
    cols = [(200, 30, 40), (20, 20, 25)]
    for k in range(16):
        d.pieslice((cx - r, cy - r, cx + r, cy + r), k * 22.5, (k + 1) * 22.5, fill=cols[k % 2] if k else (30, 140, 60))
    d.ellipse((cx - 40, cy - 40, cx + 40, cy + 40), fill=(255, 214, 60))
    d.polygon([(cx - 22, cy - r - 40), (cx + 22, cy - r - 40), (cx, cy - r + 10)], fill=(255, 255, 255))
    center(d, 820, 'DOUBLE YOUR $100', 76, (255, 255, 255), W)
    center(d, 900, 'TONIGHT ONLY', 54, (255, 214, 60), W)
    d.rounded_rectangle((60, 980, W - 60, 1090), 30, fill=(255, 214, 60)); center(d, 995, 'SPIN NOW', 80, (40, 10, 10), W)
phone('app_spin', (40, 6, 30), spin)

# 3. trading
def trade(d, W, H):
    d.text((40, 120), 'MARKETS', font=F(70), fill=(255, 255, 255))
    d.text((40, 210), 'NOVA COIN', font=F(56), fill=(200, 200, 210))
    d.text((40, 270), '+38% THIS WEEK', font=F(80), fill=(60, 230, 120))
    r = random.Random(4); pts = []; y = 820
    for i in range(30):
        y += r.uniform(-50, 30) - 6; y = max(380, min(880, y)); pts.append((40 + i * 16, y))
    pts.append((W - 30, 400))
    d.line(pts, fill=(60, 230, 120), width=8)
    d.rounded_rectangle((40, 960, W // 2 - 15, 1080), 26, fill=(60, 200, 110)); d.text((90, 975), 'BUY', font=F(80), fill=(255, 255, 255))
    d.rounded_rectangle((W // 2 + 15, 960, W - 40, 1080), 26, fill=(220, 60, 60)); d.text((W // 2 + 60, 975), 'SELL', font=F(80), fill=(255, 255, 255))
phone('app_trade', (10, 14, 24), trade)

# 4. the bully's camera, recording
def rec(d, W, H):
    d.rectangle((0, 0, W, H), fill=(60, 64, 72))
    for k in range(9): d.rectangle((0, 120 + k * 120, W, 180 + k * 120), fill=(70, 74, 82))
    d.ellipse((40, 90, 80, 130), fill=(255, 40, 40)); d.text((95, 86), 'REC 00:07', font=F(52), fill=(255, 255, 255))
    for i, (t, x, y) in enumerate((('LMAO', 300, 560), ('LOOK AT HIS SHOES', 60, 660), ('SO BROKE', 280, 760), ('HAHAHA', 80, 860))):
        f = F(54); w = d.textlength(t, font=f)
        d.rounded_rectangle((x - 16, y - 6, x + w + 16, y + 64), 20, fill=(255, 255, 255)); d.text((x, y), t, font=f, fill=(30, 30, 30))
    d.ellipse((W // 2 - 60, H - 170, W // 2 + 60, H - 50), outline=(255, 255, 255), width=8); d.ellipse((W // 2 - 40, H - 150, W // 2 + 40, H - 70), fill=(255, 40, 40))
phone('app_rec', (0, 0, 0), rec)

# the $100 note: a fictional design, not a real bill
W, H = 640, 280
im = Image.new('RGB', (W, H), (176, 196, 170)); d = ImageDraw.Draw(im)
d.rectangle((10, 10, W - 10, H - 10), outline=(70, 100, 70), width=6)
for k in range(0, W, 14): d.line((k, 30, k + 60, H - 30), fill=(160, 184, 155), width=2)
d.ellipse((W // 2 - 90, 50, W // 2 + 90, 230), fill=(150, 175, 145), outline=(70, 100, 70), width=4)
center(d, 92, '100', 110, (50, 80, 50), W)
d.text((26, 18), '100', font=F(70), fill=(50, 80, 50)); d.text((W - 110, H - 92), '100', font=F(70), fill=(50, 80, 50))
d.text((26, H - 70), 'ONE HUNDRED', font=F(48), fill=(50, 80, 50))
im = im.rotate(0); im.save(OUT / 'bill.png')

# Mom's note (the clue)
W, H = 600, 520
im = Image.new('RGB', (W, H), (236, 228, 205)); d = ImageDraw.Draw(im)
for y in range(70, H, 52): d.line((20, y, W - 20, y), fill=(160, 190, 215), width=2)
for i, (t, c) in enumerate((('FOR EMERGENCIES ONLY.', (30, 30, 40)), ('PROMISE ME YOU WON\'T', (170, 30, 30)), ('DO WHAT YOUR DAD DID.', (170, 30, 30)), ('', None), ('LOVE YOU. - MOM', (30, 30, 40)))):
    if t: d.text((40, 30 + i * 104), t, font=F(70), fill=c)
im.save(OUT / 'note.png')

# rain streaks on night glass (tileable vertically)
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
