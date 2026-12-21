"""Flat textures for Answer Key Ep 2: ak01's library textures (folder, answer sheet, letter, bag tag) plus Zara's 100% exam
paper, the results slide on the lecture-hall screen (the clue: JULES also scored 50/50) and the LECTURE HALL 2 door sign."""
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

# the folder's front cover label (the folder itself is red in 3D): ANSWER KEY on top so it reads even half in a bag
im = Image.new('RGB', (600, 780), (246, 242, 230)); d = ImageDraw.Draw(im)
d.rectangle((0, 0, 599, 200), fill=(200, 25, 30)); center(d, 18, 'ANSWER KEY', 170, (255, 255, 255), 600)
center(d, 230, 'FINAL EXAM', 140, (25, 25, 30), 600)
center(d, 390, 'BIO 101  ·  PROF. MARSH', 72, (60, 60, 70), 600)
d.rectangle((60, 520, 540, 700), outline=(200, 25, 30), width=10)
center(d, 548, 'DO NOT OPEN', 120, (200, 25, 30), 600)
im.save(OUT / 'folder.png')

# the answer sheet inside: big readable answers
r2 = random.Random(7)
im = Image.new('RGB', (600, 780), (250, 250, 246)); d = ImageDraw.Draw(im)
d.rectangle((0, 0, 599, 120), fill=(200, 25, 30)); center(d, 10, 'ANSWER KEY', 110, (255, 255, 255), 600)
center(d, 130, 'BIO 101 FINAL  ·  50 QUESTIONS', 56, (40, 40, 50), 600)
for i in range(12):
    for col in range(2):
        n = i + 1 + col * 12
        d.text((60 + col * 280, 210 + i * 46), f'{n:>2}.  {r2.choice("ABCD")}', font=F(50), fill=(25, 25, 30))
im.save(OUT / 'key.png')

# Zara's scholarship warning letter on the table
im = Image.new('RGB', (600, 780), (246, 244, 236)); d = ImageDraw.Draw(im)
d.rectangle((0, 0, 599, 110), fill=(30, 40, 55)); center(d, 14, 'HALDEN COLLEGE', 90, (235, 220, 180), 600)
center(d, 130, 'SCHOLARSHIP OFFICE', 64, (60, 60, 70), 600)
center(d, 220, 'WARNING', 130, (190, 35, 35), 600)
center(d, 380, 'FAIL THE BIO 101 FINAL', 70, (30, 30, 30), 600)
center(d, 460, '= SCHOLARSHIP', 80, (30, 30, 30), 600)
center(d, 550, 'CANCELLED', 100, (190, 35, 35), 600)
for y in range(690, 760, 30): d.line((40, y, 560, y), fill=(190, 190, 190), width=6)
im.save(OUT / 'letter.png')

# name tag hanging on Jules's bag
im = Image.new('RGB', (400, 200), (245, 245, 240)); d = ImageDraw.Draw(im)
d.rectangle((4, 4, 395, 195), outline=(30, 30, 35), width=8); center(d, 20, 'JULES', 160, (30, 30, 35), 400)
im.save(OUT / 'jtag.png')

# Zara's marked exam: a huge red 100% (the frame-1 prop)
im = Image.new('RGB', (600, 780), (250, 249, 244)); d = ImageDraw.Draw(im)
d.rectangle((0, 0, 599, 96), fill=(30, 40, 55)); center(d, 8, 'BIO 101  FINAL EXAM', 84, (255, 255, 255), 600)
center(d, 110, 'NAME:  ZARA', 80, (30, 30, 40), 600)
d.ellipse((22, 210, 578, 600), outline=(215, 20, 25), width=16)
center(d, 258, '100%', 300, (215, 20, 25), 600)
center(d, 630, '50 / 50', 130, (215, 20, 25), 600)
im.save(OUT / 'paper100.png')

# the results slide on the big screen: two perfect scores
im = Image.new('RGB', (900, 900), (16, 40, 66)); d = ImageDraw.Draw(im)
d.rectangle((0, 0, 899, 150), fill=(235, 240, 245)); center(d, 14, 'BIO 101  FINAL RESULTS', 128, (16, 40, 66), 900)
for i, (n, s) in enumerate((('ZARA', 50), ('JULES', 50), ('MAYA', 39), ('THEO', 36), ('PRIYA', 34), ('BEN', 31))):
    y = 172 + i * 118; top = s == 50
    if top: d.rectangle((24, y, 876, y + 106), fill=(255, 205, 60))
    c = (16, 40, 66) if top else (215, 225, 235)
    d.text((56, y - 2), n, font=F(112), fill=c); tx = f'{s}/50'; d.text((844 - d.textlength(tx, font=F(112)), y - 2), tx, font=F(112), fill=c)
im.save(OUT / 'results.png')

im = Image.new('RGB', (600, 150), (30, 40, 55)); d = ImageDraw.Draw(im)
center(d, 10, 'LECTURE HALL 2', 125, (235, 220, 180), 600); im.save(OUT / 'hallsign.png')
print('ak02 textures ok')
