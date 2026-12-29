"""Flat textures for Group Project Ep 5 = THE ENDING (A: SAVE KYLE), copied from gp04 plus the new clue (phone_reply.png): Kyle's
phone now shows his reply to his mum under her text, admitting Dev built it. gp04: Kyle's phone on his table now shows a text
from his mum (why he needs the internship so badly). gp03: the FINAL WARNING from the Dean's office. gp02: Kyle's sticky note on Maya's table; the lecture-hall window and sign (from ak05), the showcase slide on the
big screen (ENGINEERING 101 · FINAL PROJECTS · BEST PROJECT WINS THE SUMMER INTERNSHIP), Dev's project board (SOLAR WATER
FILTER · GROUP 4, a drawing of the filter, 'BUILT IN 3 NIGHTS') and the clue: Kyle's cue card in his own handwriting
('HOW DOES IT WORK??' / 'ASK DEV')."""
import pathlib, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = pathlib.Path(__file__).parent
OUT = HERE / 'build' / 'tex'; OUT.mkdir(parents=True, exist_ok=True)
FONT = str(HERE.parent.parent / 'engine' / 'fonts' / 'BebasNeue-Regular.ttf')
F = lambda s: ImageFont.truetype(FONT, s)


def center(d, y, txt, size, fill, W):
    f = F(size); w = d.textlength(txt, font=f); d.text(((W - w) / 2, y), txt, font=f, fill=fill)


r = random.Random(11)
# bright campus through the tall windows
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

im = Image.new('RGB', (600, 150), (30, 40, 55)); d = ImageDraw.Draw(im)
center(d, 10, 'LECTURE HALL 2', 125, (235, 220, 180), 600); im.save(OUT / 'hallsign.png')

# the showcase slide on the big screen
im = Image.new('RGB', (900, 900), (16, 40, 66)); d = ImageDraw.Draw(im)
d.rectangle((0, 0, 899, 150), fill=(235, 240, 245)); center(d, 14, 'FINAL PROJECTS', 128, (16, 40, 66), 900)
center(d, 210, 'BEST PROJECT WINS', 120, (235, 240, 245), 900)
center(d, 350, 'THE SUMMER', 190, (255, 205, 60), 900)
center(d, 540, 'INTERNSHIP', 190, (255, 205, 60), 900)
center(d, 760, 'ENGINEERING 101  ·  PROF. MARSH', 70, (170, 190, 210), 900)
im.save(OUT / 'showscr.png')

# Dev's project board (the frame-1 prop): big title, a drawing of the filter, GROUP 4
im = Image.new('RGB', (1000, 750), (246, 244, 236)); d = ImageDraw.Draw(im)
d.rectangle((0, 0, 999, 170), fill=(20, 110, 150)); center(d, 8, 'SOLAR WATER', 160, (255, 255, 255), 1000)
center(d, 176, 'FILTER', 150, (20, 110, 150), 1000)
d.polygon([(130, 360), (330, 330), (330, 420), (130, 450)], fill=(40, 50, 70))           # solar panel
for k in range(1, 4): d.line((130 + 50 * k, 360 - 7.5 * k, 130 + 50 * k, 450 - 7.5 * k), fill=(140, 170, 210), width=4)
d.rectangle((420, 330, 560, 620), outline=(30, 30, 40), width=10)                     # filter column
for k, c in enumerate(((240, 220, 160), (150, 120, 90), (60, 60, 60), (200, 200, 205))):
    d.rectangle((430, 340 + 68 * k, 550, 404 + 68 * k), fill=c)
d.line((330, 380, 420, 380), fill=(30, 30, 40), width=8); d.line((560, 590, 680, 590), fill=(20, 110, 150), width=12)
d.ellipse((680, 540, 840, 640), outline=(20, 110, 150), width=10)                        # clean water
d.text((660, 650), 'CLEAN', font=F(70), fill=(20, 110, 150))
d.text((620, 330), '3 LAYERS', font=F(64), fill=(30, 30, 40)); d.text((620, 400), '1 SUN', font=F(64), fill=(30, 30, 40))
d.rectangle((60, 660, 360, 730), fill=(255, 205, 60)); d.text((80, 662), 'GROUP 4', font=F(70), fill=(30, 30, 40))
im.save(OUT / 'poster.png')

# THE CLUE: Kyle's cue card, in his handwriting
im = Image.new('RGB', (700, 460), (250, 250, 246)); d = ImageDraw.Draw(im)
d.rectangle((0, 0, 699, 40), fill=(235, 110, 110))
for y in range(120, 460, 70): d.line((0, y, 700, y), fill=(160, 190, 230), width=4)
hand = F(110)
d.text((50, 60), 'HOW DOES IT', font=hand, fill=(25, 50, 140))
d.text((50, 170), 'WORK??', font=hand, fill=(25, 50, 140))
d.text((250, 290), '-> ASK DEV', font=F(118), fill=(200, 25, 30))
d.line((250, 418, 650, 418), fill=(200, 25, 30), width=8)
im.save(OUT / 'card.png')
# THE NEW CLUE (gp02): Kyle's yellow sticky note on Maya's table, in his handwriting (same blue pen as the cue card)
im = Image.new('RGB', (600, 600), (255, 226, 80)); d = ImageDraw.Draw(im)
d.rectangle((0, 0, 599, 70), fill=(245, 210, 60))
d.text((40, 95), 'BACK ME', font=F(150), fill=(25, 50, 140))
d.text((40, 245), 'OR WE ALL', font=F(130), fill=(25, 50, 140))
d.text((40, 380), 'FAIL.', font=F(150), fill=(200, 25, 30))
d.text((400, 470), '- K', font=F(110), fill=(25, 50, 140))
im.save(OUT / 'sticky.png')
# THE NEW CLUE (gp03): Kyle's phone lock screen on his table: a final warning from the (fictional) Halden College Dean's office
im = Image.new('RGB', (450, 930), (14, 18, 30)); d = ImageDraw.Draw(im)
for y in range(930):
    k = y / 930; d.line((0, y, 450, y), fill=(int(20 + 30 * k), int(24 + 10 * k), int(48 + 40 * k)))
center(d, 40, '9:41', 150, (235, 238, 245), 450)
d.rounded_rectangle((22, 250, 428, 700), 34, fill=(238, 238, 242))
d.rounded_rectangle((44, 272, 104, 332), 14, fill=(200, 30, 35))
d.text((118, 276), "DEAN'S OFFICE", font=F(58), fill=(30, 30, 40))
d.text((44, 356), 'FINAL WARNING:', font=F(74), fill=(200, 25, 30))
d.text((44, 444), 'ONE MORE FAIL', font=F(74), fill=(30, 30, 40))
d.text((44, 532), "AND YOU'RE OUT.", font=F(74), fill=(30, 30, 40))
d.text((44, 622), 'HALDEN COLLEGE', font=F(52), fill=(110, 110, 125))
im.save(OUT / 'phone.png')
# THE NEW CLUE (gp04): the same phone, now a text from Kyle's mum (his sympathetic secret)
im = Image.new('RGB', (450, 930), (14, 18, 30)); d = ImageDraw.Draw(im)
for y in range(930):
    k = y / 930; d.line((0, y, 450, y), fill=(int(20 + 30 * k), int(24 + 10 * k), int(48 + 40 * k)))
center(d, 30, '9:58', 150, (235, 238, 245), 450)
d.rounded_rectangle((22, 215, 428, 800), 34, fill=(238, 238, 242))
d.rounded_rectangle((44, 237, 104, 297), 14, fill=(40, 170, 80))
d.text((118, 238), 'MUM', font=F(66), fill=(30, 30, 40))
d.text((44, 318), 'DID YOU GET THE', font=F(68), fill=(30, 30, 40))
d.text((44, 396), 'INTERNSHIP?', font=F(80), fill=(30, 30, 40))
d.text((44, 492), "IT'S OUR LAST", font=F(68), fill=(200, 25, 30))
d.text((44, 570), 'CHANCE TO PAY', font=F(68), fill=(200, 25, 30))
d.text((44, 648), 'YOUR FEES. x', font=F(68), fill=(200, 25, 30))
d.text((44, 730), '2 MISSED CALLS', font=F(52), fill=(110, 110, 125))
im.save(OUT / 'phone_mum.png')
# THE NEW CLUE (gp05, the ending): the same phone, now with Kyle's reply to his mum under her text (he finally tells her the truth)
im = Image.new('RGB', (450, 930), (14, 18, 30)); d = ImageDraw.Draw(im)
for y in range(930):
    k = y / 930; d.line((0, y, 450, y), fill=(int(20 + 30 * k), int(24 + 10 * k), int(48 + 40 * k)))
center(d, 24, '10:04', 120, (235, 238, 245), 450)
d.rounded_rectangle((22, 170, 360, 430), 30, fill=(232, 232, 238))          # mum's text (left, grey)
d.text((44, 182), 'MUM', font=F(48), fill=(40, 170, 80))
d.text((44, 236), 'DID YOU GET THE', font=F(52), fill=(30, 30, 40))
d.text((44, 294), 'INTERNSHIP? x', font=F(52), fill=(30, 30, 40))
d.text((44, 360), '2 MISSED CALLS', font=F(44), fill=(110, 110, 125))
d.rounded_rectangle((60, 460, 428, 860), 30, fill=(40, 120, 230))         # Kyle's reply (right, blue)
d.text((84, 470), 'ME', font=F(48), fill=(205, 225, 255))
d.text((84, 524), 'HALF OF IT.', font=F(74), fill=(255, 255, 255))
d.text((84, 606), 'DEV BUILT IT.', font=F(74), fill=(255, 215, 70))
d.text((84, 688), 'NOT ME.', font=F(74), fill=(255, 255, 255))
d.text((84, 770), 'HE SAVED ME.', font=F(74), fill=(255, 255, 255))
d.text((300, 872), 'SENT', font=F(44), fill=(150, 160, 180))
im.save(OUT / 'phone_reply.png')
print('gp05 textures ok')
