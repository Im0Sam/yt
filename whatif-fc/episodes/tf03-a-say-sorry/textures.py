"""Flat textures for Table Four, Ep 3 (A: SAY SORRY): Rosa's Diner by day (menu board, staff board with PRIYA's tag, KITCHEN
plate, the bright street through the windows), Priya's phone on speaker (JESS), and the clue: the gift tag on the small
bag on table four, 'FOR J' with a heart (Jess? or Jade?)."""
import pathlib, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = pathlib.Path(__file__).parent
OUT = HERE / 'build' / 'tex'; OUT.mkdir(parents=True, exist_ok=True)
FONT = str(HERE.parent.parent / 'engine' / 'fonts' / 'BebasNeue-Regular.ttf')
F = lambda s: ImageFont.truetype(FONT, s)


def center(d, y, txt, size, fill, W):
    f = F(size); w = d.textlength(txt, font=f); d.text(((W - w) / 2, y), txt, font=f, fill=fill)


def heart(d, cx, cy, s, fill):
    d.ellipse((cx - s, cy - s * 0.8, cx, cy + s * 0.2), fill=fill); d.ellipse((cx, cy - s * 0.8, cx + s, cy + s * 0.2), fill=fill)
    d.polygon([(cx - s * 0.98, cy - 0.1 * s), (cx + s * 0.98, cy - 0.1 * s), (cx, cy + s * 1.1)], fill=fill)


# menu board behind the counter
im = Image.new('RGB', (900, 420), (28, 30, 28)); d = ImageDraw.Draw(im)
center(d, 18, "ROSA'S", 110, (255, 204, 120), 900)
items = [('PANCAKES', '4.50'), ('MILKSHAKES', '3.90'), ('COFFEE', '1.25'), ('PIE OF THE DAY', '2.75')]
for i, (a, b) in enumerate(items):
    y = 150 + i * 64
    d.text((70, y), a, font=F(58), fill=(235, 235, 225)); w = d.textlength(b, font=F(58)); d.text((830 - w, y), b, font=F(58), fill=(235, 235, 225))
im.save(OUT / 'menu.png')

# staff board: ROSA, JAY, ELI and now PRIYA
im = Image.new('RGB', (800, 640), (150, 110, 70)); d = ImageDraw.Draw(im); r = random.Random(4)
for i in range(1400):
    x, y = r.uniform(0, 800), r.uniform(0, 640); c = r.randint(120, 175); d.point((x, y), fill=(c, int(c * 0.72), int(c * 0.45)))
d.rectangle((0, 0, 799, 639), outline=(90, 60, 35), width=18)
center(d, 30, 'STAFF', 96, (255, 255, 255), 800)
for i, (n, role) in enumerate((('ROSA', 'OWNER'), ('JAY', 'COOK'), ('ELI', 'WAITER'), ('PRIYA', 'WAITER'))):
    x = 45 + i * 185; y = 210
    d.ellipse((x + 62, y - 40, x + 82, y - 20), fill=(200, 200, 200))
    d.rounded_rectangle((x, y, x + 150, y + 230), 16, fill=(250, 248, 240), outline=(30, 30, 30), width=4)
    d.rectangle((x, y, x + 150, y + 55), fill=(190, 40, 40))
    f = F(64 if len(n) < 5 else 52); w = d.textlength(n, font=f); d.text((x + 75 - w / 2, y + 85), n, font=f, fill=(25, 25, 25))
    f = F(34); w = d.textlength(role, font=f); d.text((x + 75 - w / 2, y + 168), role, font=f, fill=(90, 90, 90))
im.save(OUT / 'staff.png')

# bright afternoon street through the diner windows
im = Image.new('RGB', (800, 500), (210, 225, 235)); d = ImageDraw.Draw(im)
for y in range(500):
    k = y / 500; d.line((0, y, 800, y), fill=(int(225 - 40 * k), int(232 - 30 * k), int(240 - 20 * k)))
for i in range(6):
    x = i * 140 + 10; h = 180 + (i * 53) % 120
    d.rectangle((x, 330 - h, x + 120, 330), fill=(190 - i * 6, 175 - i * 5, 160 - i * 4))
d.rectangle((0, 330, 800, 500), fill=(150, 150, 148))
im = im.filter(ImageFilter.GaussianBlur(6)); im.save(OUT / 'street.png')

# KITCHEN plate over the swing doors
im = Image.new('RGB', (500, 120), (30, 30, 32)); d = ImageDraw.Draw(im)
d.rectangle((4, 4, 495, 115), outline=(200, 200, 200), width=6); center(d, 12, 'KITCHEN', 100, (240, 240, 235), 500)
im.save(OUT / 'kitchen.png')

# Priya's phone: Jess on speaker
W, H = 540, 1170
im = Image.new('RGB', (W, H), (20, 60, 40)); d = ImageDraw.Draw(im)
d.text((40, 26), '5:12 PM', font=F(34), fill=(235, 235, 235)); d.text((W - 110, 26), '58%', font=F(34), fill=(235, 235, 235))
center(d, 260, 'JESS', 150, (255, 255, 255), W); heart(d, W // 2, 470, 34, (255, 90, 120))
center(d, 540, 'ON SPEAKER  00:14', 52, (200, 240, 210), W)
d.ellipse((W // 2 - 70, H - 230, W // 2 + 70, H - 90), fill=(220, 40, 40))
im.save(OUT / 'call_jess.png')

# THE CLUE: the gift tag on the little bag on table four: FOR J + heart (Jess? Jade?)
im = Image.new('RGB', (400, 260), (250, 246, 236)); d = ImageDraw.Draw(im)
d.rectangle((6, 6, 393, 253), outline=(200, 160, 60), width=8)
d.ellipse((30, 110, 60, 140), outline=(120, 100, 60), width=5)
d.text((80, 40), 'FOR J', font=F(170), fill=(40, 40, 60)); heart(d, 362, 118, 24, (220, 30, 60))
im.save(OUT / 'tag.png')

# the little white gift bag's side (a gold stripe)
im = Image.new('RGB', (300, 360), (244, 242, 238)); d = ImageDraw.Draw(im)
d.rectangle((0, 250, 300, 290), fill=(205, 170, 80))
im.save(OUT / 'bag.png')
# THE CLUE (Ep 2): Jade's phone face up on table four. A text from "M" + heart, sent at 5:14 PM, two minutes after
# Priya called Jess: "JUST SAY YOU'RE MY COUSIN." (Is Jade really his cousin?)
W, H = 540, 1170
im = Image.new('RGB', (W, H), (30, 24, 48)); d = ImageDraw.Draw(im)
for y in range(H):
    k = y / H; d.line((0, y, W, y), fill=(int(60 - 30 * k), int(40 - 16 * k), int(90 - 40 * k)))
d.text((40, 26), '5:15 PM', font=F(34), fill=(235, 235, 235)); d.text((W - 110, 26), '41%', font=F(34), fill=(235, 235, 235))
center(d, 110, '5:15', 230, (255, 255, 255), W)
d.rounded_rectangle((26, 430, W - 26, 940), 34, fill=(246, 244, 248))
d.rounded_rectangle((52, 458, 132, 538), 18, fill=(60, 180, 90))
d.text((150, 452), 'M', font=F(96), fill=(30, 30, 40)); heart(d, 232, 500, 26, (230, 30, 70))
d.text((W - 170, 470), '5:14 PM', font=F(44), fill=(120, 120, 130))
d.text((56, 565), "JUST SAY", font=F(120), fill=(20, 20, 30))
d.text((56, 685), "YOU'RE MY", font=F(120), fill=(20, 20, 30))
d.text((56, 805), "COUSIN.", font=F(120), fill=(200, 20, 50))
im.save(OUT / 'jade_phone.png')
# Ep 3: Jade's phone lights up again on table four while Marco holds the ring box in both hands: a new text from "M" + heart
# at 5:31 PM: "SHE SAID SORRY? LOL. FRIDAY. JUST US." (Marco's hands were full, so who is M?)
im = Image.new('RGB', (W, H), (30, 24, 48)); d = ImageDraw.Draw(im)
for y in range(H):
    k = y / H; d.line((0, y, W, y), fill=(int(60 - 30 * k), int(40 - 16 * k), int(90 - 40 * k)))
d.text((40, 26), '5:31 PM', font=F(34), fill=(235, 235, 235)); d.text((W - 110, 26), '38%', font=F(34), fill=(235, 235, 235))
center(d, 110, '5:31', 230, (255, 255, 255), W)
d.rounded_rectangle((26, 400, W - 26, 1000), 34, fill=(246, 244, 248))
d.rounded_rectangle((52, 428, 132, 508), 18, fill=(60, 180, 90))
d.text((150, 422), 'M', font=F(96), fill=(30, 30, 40)); heart(d, 232, 470, 26, (230, 30, 70))
d.text((W - 170, 440), '5:31 PM', font=F(44), fill=(120, 120, 130))
d.text((56, 530), "SHE SAID", font=F(112), fill=(20, 20, 30))
d.text((56, 640), "SORRY? LOL.", font=F(112), fill=(20, 20, 30))
d.text((56, 750), "FRIDAY.", font=F(112), fill=(200, 20, 50))
d.text((56, 860), "JUST US.", font=F(112), fill=(200, 20, 50))
im.save(OUT / 'jade_phone2.png')
# the phone's screen when it is dark
Image.new('RGB', (W, H), (6, 6, 9)).save(OUT / 'phone_off.png')
print('textures ok')
