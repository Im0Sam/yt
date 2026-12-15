"""Flat textures for Finders Keepers Ep 1 (Halden College library, daytime): book spines for the shelves, the bright
campus through the tall windows, the HALDEN LIBRARY / QUIET PLEASE signs, Nia's rent notice, Chloe's student ID card,
the fictional $100 notes (same fictional design as Last $100, never a real banknote), and the ceiling camera's red LED."""
import pathlib, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = pathlib.Path(__file__).parent
OUT = HERE / 'build' / 'tex'; OUT.mkdir(parents=True, exist_ok=True)
FONT = str(HERE.parent.parent / 'engine' / 'fonts' / 'BebasNeue-Regular.ttf')
F = lambda s: ImageFont.truetype(FONT, s)


def center(d, y, txt, size, fill, W):
    f = F(size); w = d.textlength(txt, font=f); d.text(((W - w) / 2, y), txt, font=f, fill=fill)


# book spines: 5 shelf rows of coloured spines with gold bands (one texture per bookcase face)
r = random.Random(11)
W, H = 800, 1000
im = Image.new('RGB', (W, H), (70, 45, 28)); d = ImageDraw.Draw(im)
cols = [(140, 30, 35), (30, 60, 110), (40, 90, 60), (170, 120, 40), (90, 40, 90), (200, 190, 170), (25, 25, 30), (120, 70, 40),
        (60, 110, 130), (180, 80, 50)]
for row in range(5):
    y1 = row * 200 + 190; x = 8
    while x < W - 20:
        w = r.randint(22, 46); h = r.randint(130, 178); c = r.choice(cols)
        d.rectangle((x, y1 - h, x + w, y1), fill=c)
        d.rectangle((x, y1 - h + 18, x + w, y1 - h + 26), fill=(min(255, c[0] + 70), min(255, c[1] + 60), min(255, c[2] + 30)))
        d.rectangle((x, y1 - 30, x + w, y1 - 24), fill=(205, 170, 80))
        d.line((x + w, y1 - h, x + w, y1), fill=(20, 12, 8), width=2)
        x += w + r.randint(0, 3)
        if r.random() < 0.06: x += r.randint(20, 40)
    d.rectangle((0, y1, W, y1 + 10), fill=(110, 72, 42))
im.save(OUT / 'books.png')

# bright campus through the tall windows: sky, green trees, a brick building
im = Image.new('RGB', (600, 1000), (200, 225, 245)); d = ImageDraw.Draw(im)
for y in range(1000):
    k = y / 1000; d.line((0, y, 600, y), fill=(int(185 + 50 * k), int(215 + 25 * k), int(250 - 10 * k)))
d.rectangle((0, 620, 600, 1000), fill=(150, 80, 60))
for wy in range(660, 960, 90):
    for wx in range(30, 580, 110): d.rectangle((wx, wy, wx + 60, wy + 55), fill=(230, 235, 240))
for i in range(7):
    x = r.randint(-40, 600); y = r.randint(480, 700); s = r.randint(90, 170)
    d.ellipse((x - s, y - s, x + s, y + s), fill=(70 + r.randint(0, 40), 130 + r.randint(0, 40), 60))
im = im.filter(ImageFilter.GaussianBlur(7)); im.save(OUT / 'window.png')

# HALDEN LIBRARY sign over the entrance + QUIET PLEASE plaque
im = Image.new('RGB', (900, 200), (30, 40, 55)); d = ImageDraw.Draw(im)
d.rectangle((6, 6, 893, 193), outline=(205, 170, 80), width=8); center(d, 22, 'HALDEN LIBRARY', 150, (235, 220, 180), 900)
im.save(OUT / 'libsign.png')
im = Image.new('RGB', (500, 160), (240, 236, 225)); d = ImageDraw.Draw(im)
d.rectangle((4, 4, 495, 155), outline=(30, 40, 55), width=6); center(d, 18, 'QUIET PLEASE', 120, (30, 40, 55), 500)
im.save(OUT / 'quiet.png')

# Nia's rent notice on the table
im = Image.new('RGB', (600, 780), (246, 244, 236)); d = ImageDraw.Draw(im)
d.rectangle((0, 0, 599, 110), fill=(190, 35, 35)); center(d, 8, 'FINAL NOTICE', 100, (255, 255, 255), 600)
d.text((40, 150), 'RENT DUE: FRIDAY', font=F(80), fill=(30, 30, 30))
d.text((40, 260), 'AMOUNT:', font=F(70), fill=(30, 30, 30)); d.text((330, 260), '$650', font=F(70), fill=(30, 30, 30))
d.text((40, 350), 'PAID:', font=F(70), fill=(30, 30, 30)); d.text((330, 350), '$250', font=F(70), fill=(30, 30, 30))
d.line((40, 445, 560, 445), fill=(30, 30, 30), width=4)
d.text((40, 465), 'OWED:', font=F(90), fill=(190, 35, 35)); d.text((300, 465), '$400', font=F(90), fill=(190, 35, 35))
for y in range(620, 760, 34): d.line((40, y, 560, y), fill=(190, 190, 190), width=6)
im.save(OUT / 'rent.png')

# Chloe's student ID card (fictional college)
im = Image.new('RGB', (540, 340), (245, 245, 250)); d = ImageDraw.Draw(im)
d.rectangle((0, 0, 540, 80), fill=(30, 40, 55)); d.text((24, 10), 'HALDEN COLLEGE', font=F(64), fill=(235, 220, 180))
d.rectangle((24, 100, 184, 300), fill=(215, 200, 190)); d.ellipse((64, 130, 144, 210), fill=(235, 200, 170))
d.ellipse((54, 112, 154, 180), fill=(240, 215, 140)); d.rectangle((50, 215, 158, 300), fill=(225, 120, 160))
d.text((210, 110), 'CHLOE', font=F(96), fill=(25, 25, 30)); d.text((210, 210), 'VANCE', font=F(70), fill=(25, 25, 30))
d.text((210, 280), 'STUDENT  ·  YEAR 1', font=F(40), fill=(110, 110, 120))
im.save(OUT / 'idcard.png')

# the $100 note: a fictional design, not a real bill (same as Last $100)
W, H = 640, 280
im = Image.new('RGB', (W, H), (176, 196, 170)); d = ImageDraw.Draw(im)
d.rectangle((10, 10, W - 10, H - 10), outline=(70, 100, 70), width=6)
for k in range(0, W, 14): d.line((k, 30, k + 60, H - 30), fill=(160, 184, 155), width=2)
d.ellipse((W // 2 - 90, 50, W // 2 + 90, 230), fill=(150, 175, 145), outline=(70, 100, 70), width=4)
center(d, 92, '100', 110, (50, 80, 50), W)
d.text((26, 18), '100', font=F(70), fill=(50, 80, 50)); d.text((W - 110, H - 92), '100', font=F(70), fill=(50, 80, 50))
d.text((26, H - 70), 'ONE HUNDRED', font=F(48), fill=(50, 80, 50))
im.save(OUT / 'bill.png')
print('fk01 textures ok')
