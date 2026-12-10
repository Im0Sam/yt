"""Flat textures for Last $100 Ep 4 (A: he told Mom): the phone on speaker (call with Mom in progress), Trent's REC
screen, Rosa's Diner window sign and menu board, the staff board with name tags (the clue: JAY's tag hangs there too),
rain on night glass and a bright morning street seen through the diner windows."""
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


def oncall(d, W, H, im):
    for y in range(H):
        k = y / H; d.line((0, y, W, y), fill=(int(20 + 18 * k), int(40 + 30 * k), int(36 + 20 * k)))
    d.ellipse((W // 2 - 110, 200, W // 2 + 110, 420), fill=(80, 96, 90)); center(d, 238, 'M', 150, (240, 240, 240), W)
    center(d, 460, 'MOM', 140, (255, 255, 255), W)
    center(d, 610, '00:14', 60, (190, 230, 200), W)
    d.rounded_rectangle((W // 2 - 90, 760, W // 2 + 90, 860), 30, fill=(240, 240, 240)); center(d, 778, 'SPEAKER', 46, (20, 40, 30), W)
    d.ellipse((W // 2 - 70, 930, W // 2 + 70, 1070), fill=(230, 60, 60))
phone('oncall', (10, 10, 12), '11:05 PM', '10%', oncall)


def rec(d, W, H, im):
    d.rectangle((0, 0, W, H), fill=(150, 120, 90))
    for k in range(9): d.rectangle((0, 120 + k * 120, W, 180 + k * 120), fill=(160, 130, 100))
    d.ellipse((40, 90, 80, 130), fill=(255, 40, 40)); d.text((95, 86), 'REC 00:07', font=F(52), fill=(255, 255, 255))
    d.ellipse((W // 2 - 60, H - 170, W // 2 + 60, H - 50), outline=(255, 255, 255), width=8); d.ellipse((W // 2 - 40, H - 150, W // 2 + 40, H - 70), fill=(255, 40, 40))
phone('app_rec', (0, 0, 0), '8:12 AM', '64%', rec)

# window sign (taped to the glass, reads from inside reversed is fine: it faces the street; we draw it readable from inside)
im = Image.new('RGB', (600, 360), (245, 238, 220)); d = ImageDraw.Draw(im)
d.rectangle((10, 10, 590, 350), outline=(200, 40, 40), width=10)
center(d, 40, 'NOW HIRING', 140, (200, 40, 40), 600); center(d, 200, 'ASK FOR ROSA', 96, (40, 40, 40), 600)
im.save(OUT / 'hiring.png')

# menu board behind the counter
im = Image.new('RGB', (900, 420), (28, 30, 28)); d = ImageDraw.Draw(im)
center(d, 18, "ROSA'S", 110, (255, 204, 120), 900)
items = [('PANCAKES', '4.50'), ('EGGS + TOAST', '3.90'), ('COFFEE', '1.25'), ('PIE OF THE DAY', '2.75')]
for i, (a, b) in enumerate(items):
    y = 150 + i * 64
    d.text((70, y), a, font=F(58), fill=(235, 235, 225)); w = d.textlength(b, font=F(58)); d.text((830 - w, y), b, font=F(58), fill=(235, 235, 225))
im.save(OUT / 'menu.png')

# staff board: cork board with name tags on hooks; the clue is JAY's tag (he works here too)
im = Image.new('RGB', (800, 600), (150, 110, 70)); d = ImageDraw.Draw(im); r = random.Random(4)
for i in range(1400):
    x, y = r.uniform(0, 800), r.uniform(0, 600); c = r.randint(120, 175); d.point((x, y), fill=(c, int(c * 0.72), int(c * 0.45)))
d.rectangle((0, 0, 799, 599), outline=(90, 60, 35), width=18)
center(d, 30, 'STAFF', 96, (255, 255, 255), 800)
tags = [('ROSA', 'OWNER', (60, 60, 64)), ('JAY', 'LINE COOK', (60, 60, 64)), ('NEW GUY', '', (60, 60, 64))]
for i, (n, role, col) in enumerate(tags):
    x = 70 + i * 240; y = 210
    d.ellipse((x + 75, y - 40, x + 95, y - 20), fill=(200, 200, 200))
    d.rounded_rectangle((x, y, x + 180, y + 250), 16, fill=(250, 248, 240), outline=(30, 30, 30), width=4)
    d.rectangle((x, y, x + 180, y + 60), fill=(190, 40, 40))
    center_x = x + 90
    f = F(76 if len(n) < 6 else 54); w = d.textlength(n, font=f); d.text((center_x - w / 2, y + 90), n, font=f, fill=(25, 25, 25))
    if role:
        f = F(36); w = d.textlength(role, font=f); d.text((center_x - w / 2, y + 180), role, font=f, fill=(90, 90, 90))
    else:
        f = F(40); w = d.textlength('?', font=f); d.text((center_x - w / 2, y + 180), '?', font=f, fill=(190, 40, 40))
im.save(OUT / 'staff.png')

# bright morning street through the diner windows
im = Image.new('RGB', (800, 500), (210, 225, 235)); d = ImageDraw.Draw(im)
for y in range(500):
    k = y / 500; d.line((0, y, 800, y), fill=(int(225 - 40 * k), int(232 - 30 * k), int(240 - 20 * k)))
for i in range(6):
    x = i * 140 + 10; h = 180 + (i * 53) % 120
    d.rectangle((x, 330 - h, x + 120, 330), fill=(190 - i * 6, 175 - i * 5, 160 - i * 4))
d.rectangle((0, 330, 800, 500), fill=(150, 150, 148))
im = im.filter(ImageFilter.GaussianBlur(6)); im.save(OUT / 'street.png')

# rain streaks on night glass (tileable vertically), same as lh01/lh03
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
