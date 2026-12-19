"""Flat textures for Finders Keepers Ep 6 (fk06, THE ENDING: + the incident report torn in two halves, the rota with CHLOE written in). Ep 5 (fk05: + Nia's staff key tag). Ep 4 (fk04: + the CLIP NOT SENT screen, Ms. Pell's incident report and staff card). Ep 3 (+ the staff office: CCTV monitor screens, rota board, STAFF ONLY sign,
Chloe's phone with her dad's text). Library textures as Ep 1 (Halden College library, daytime): book spines for the shelves, the bright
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



# ---------------------------------------------------------------- fk03: the staff office
def cctv_tile(w, h, label, seed, figures=False):
    rr = random.Random(seed)
    im = Image.new('RGB', (w, h), (58, 62, 60)); d = ImageDraw.Draw(im)
    # a grey aisle in perspective: two bookcase walls, floor, a bright end
    d.polygon([(0, 0), (int(w * 0.38), int(h * 0.3)), (int(w * 0.38), int(h * 0.72)), (0, h)], fill=(86, 84, 80))
    d.polygon([(w, 0), (int(w * 0.62), int(h * 0.3)), (int(w * 0.62), int(h * 0.72)), (w, h)], fill=(80, 78, 74))
    d.polygon([(0, h), (int(w * 0.38), int(h * 0.72)), (int(w * 0.62), int(h * 0.72)), (w, h)], fill=(110, 106, 98))
    d.rectangle((int(w * 0.38), int(h * 0.3), int(w * 0.62), int(h * 0.72)), fill=(190, 192, 188))
    for k in range(8):
        y = int(h * (0.08 + 0.1 * k))
        d.line((0, y, int(w * 0.38), int(h * 0.3 + (y - h * 0.3) * 0.38 / 1.0 * 0 + 0)), fill=(70, 68, 64), width=2)
    if figures:
        d.ellipse((int(w * 0.44), int(h * 0.48), int(w * 0.5), int(h * 0.54)), fill=(40, 30, 25))
        d.rectangle((int(w * 0.43), int(h * 0.54), int(w * 0.51), int(h * 0.7)), fill=(150, 130, 80))
        d.ellipse((int(w * 0.53), int(h * 0.55), int(w * 0.59), int(h * 0.61)), fill=(200, 180, 150))
        d.rectangle((int(w * 0.52), int(h * 0.61), int(w * 0.6), int(h * 0.78)), fill=(170, 130, 145))
    im = im.filter(ImageFilter.GaussianBlur(1.2)); d = ImageDraw.Draw(im)
    d.text((10, 6), label, font=F(max(18, h // 9)), fill=(235, 235, 235))
    return im


# the monitor: playback of CAM 3 big, the other cameras small down the side
W2, H2 = 960, 600
im = Image.new('RGB', (W2, H2), (14, 16, 20)); d = ImageDraw.Draw(im)
im.paste(cctv_tile(700, 520, 'CAM 3 · LIBRARY AISLE', 1, True), (12, 44))
for i, lab in enumerate(('CAM 1 · ENTRANCE', 'CAM 2 · DESK', 'CAM 4 · STAIRS')):
    im.paste(cctv_tile(228, 166, lab, 5 + i), (724, 44 + i * 177))
d.rectangle((0, 0, W2, 36), fill=(28, 34, 44)); d.text((12, 2), 'HALDEN SECURITY  ·  PLAYBACK', font=F(34), fill=(220, 225, 235))
d.text((560, 2), 'MON 14:14:07', font=F(34), fill=(255, 90, 80))
d.rectangle((12, 566, 712, 590), fill=(40, 44, 50)); d.rectangle((12, 566, 400, 590), fill=(220, 60, 50))
im.save(OUT / 'mon_play.png')
# the same screen with the SEND dialog on top
d.rectangle((150, 170, 590, 430), fill=(245, 245, 248), outline=(30, 40, 55), width=6)
d.rectangle((150, 170, 590, 230), fill=(30, 40, 55)); d.text((172, 176), 'SHARE CLIP', font=F(54), fill=(255, 255, 255))
d.text((176, 248), 'SEND TO: ALL HALDEN STUDENTS', font=F(40), fill=(30, 30, 35))
d.text((176, 296), 'CAM 3  ·  14:14  ·  0:12', font=F(36), fill=(110, 110, 120))
d.rectangle((176, 350, 360, 410), fill=(200, 200, 205)); d.text((220, 356), 'CANCEL', font=F(46), fill=(40, 40, 45))
d.rectangle((384, 350, 566, 410), fill=(210, 40, 40)); d.text((440, 356), 'SEND', font=F(46), fill=(255, 255, 255))
im.save(OUT / 'mon_send.png')

# STAFF ONLY door sign
im = Image.new('RGB', (500, 160), (190, 35, 35)); d = ImageDraw.Draw(im)
d.rectangle((5, 5, 494, 154), outline=(255, 255, 255), width=6); center(d, 18, 'STAFF ONLY', 120, (255, 255, 255), 500)
im.save(OUT / 'staffonly.png')

# the rota board in the office: Nia's evening shifts (her job is on the line)
im = Image.new('RGB', (700, 520), (178, 140, 96)); d = ImageDraw.Draw(im)
for k in range(1400):
    x, y = r.randint(0, 699), r.randint(0, 519); d.point((x, y), fill=(150, 112, 74))
d.rectangle((40, 30, 420, 480), fill=(246, 244, 236)); d.text((60, 40), 'LIBRARY ROTA', font=F(64), fill=(30, 40, 55))
for i, (dname, who) in enumerate((('MON', 'NIA  6-10PM'), ('TUE', 'SAM  6-10PM'), ('WED', 'NIA  6-10PM'), ('THU', 'NIA  6-10PM'), ('FRI', 'JO  6-10PM'))):
    d.text((60, 130 + i * 66), dname, font=F(50), fill=(110, 110, 120)); d.text((160, 130 + i * 66), who, font=F(50), fill=(30, 30, 35))
d.rectangle((460, 60, 660, 240), fill=(255, 230, 110)); d.text((478, 80), 'LOST', font=F(60), fill=(40, 40, 40)); d.text((478, 150), 'PROPERTY', font=F(46), fill=(40, 40, 40))
d.rectangle((470, 290, 660, 470), fill=(160, 210, 240)); d.text((486, 310), 'QUIET', font=F(56), fill=(30, 40, 55)); d.text((486, 380), 'HOURS 8-10', font=F(40), fill=(30, 40, 55))
im.save(OUT / 'rota.png')

# Chloe's phone on the desk: her dad's text (the clue: the $500 was her rent too)
im = Image.new('RGB', (360, 760), (18, 20, 26)); d = ImageDraw.Draw(im)
d.text((40, 40), '14:21', font=F(110), fill=(240, 240, 245))
d.rounded_rectangle((20, 220, 340, 560), 26, fill=(235, 236, 242))
d.text((40, 236), 'DAD', font=F(56), fill=(30, 40, 55))
for i, ln in enumerate(('SORRY SWEETHEART.', "THE CARD'S CANCELLED.", "I CAN'T SEND RENT", 'THIS MONTH.')):
    d.text((36, 306 + i * 58), ln, font=F(40), fill=(25, 25, 30))
d.rounded_rectangle((20, 590, 340, 700), 26, fill=(235, 236, 242))
d.text((40, 604), 'LANDLORD', font=F(44), fill=(190, 35, 35)); d.text((40, 650), 'FRIDAY OR YOU\'RE OUT.', font=F(40), fill=(25, 25, 30))
im.save(OUT / 'cphone.png')

# ---------------------------------------------------------------- fk04: clip not sent (saved), the incident report, Pell's staff card
W2, H2 = 960, 600
im = Image.new('RGB', (W2, H2), (14, 16, 20)); d = ImageDraw.Draw(im)
im.paste(cctv_tile(700, 520, 'CAM 3 · LIBRARY AISLE', 1, True), (12, 44))
for i, lab in enumerate(('CAM 1 · ENTRANCE', 'CAM 2 · DESK', 'CAM 4 · STAIRS')):
    im.paste(cctv_tile(228, 166, lab, 5 + i), (724, 44 + i * 177))
d.rectangle((0, 0, W2, 36), fill=(28, 34, 44)); d.text((12, 2), 'HALDEN SECURITY  ·  PLAYBACK', font=F(34), fill=(220, 225, 235))
d.rectangle((130, 160, 610, 440), fill=(245, 245, 248), outline=(30, 40, 55), width=6)
d.rectangle((130, 160, 610, 226), fill=(40, 120, 70)); d.text((152, 166), 'CLIP NOT SENT', font=F(58), fill=(255, 255, 255))
d.text((156, 246), 'SAVED TO THIS COMPUTER:', font=F(40), fill=(30, 30, 35))
d.text((156, 296), 'CAM3_14-14_PROOF.MP4', font=F(52), fill=(190, 35, 35))
d.rectangle((156, 366, 584, 420), fill=(200, 200, 205)); d.text((200, 370), 'OPEN CLIP  ·  0:12', font=F(46), fill=(40, 40, 45))
im.save(OUT / 'mon_saved.png')

# Ms. Pell's incident report (clipboard sheet)
im = Image.new('RGB', (500, 660), (246, 244, 236)); d = ImageDraw.Draw(im)
d.rectangle((0, 0, 499, 100), fill=(30, 40, 55)); center(d, 10, 'INCIDENT REPORT', 84, (255, 255, 255), 500)
d.text((30, 130), 'TYPE:', font=F(56), fill=(90, 90, 100)); d.text((180, 130), 'THEFT  $100', font=F(56), fill=(190, 35, 35))
d.text((30, 220), 'STAFF:', font=F(56), fill=(90, 90, 100)); d.text((180, 220), 'NIA', font=F(56), fill=(25, 25, 30))
d.text((30, 310), 'BY:', font=F(56), fill=(90, 90, 100)); d.text((180, 310), 'CHLOE VANCE', font=F(56), fill=(25, 25, 30))
for y in range(420, 640, 40): d.line((30, y, 470, y), fill=(190, 190, 190), width=5)
im.save(OUT / 'report.png')

# Pell's lanyard card
im = Image.new('RGB', (300, 420), (245, 245, 250)); d = ImageDraw.Draw(im)
d.rectangle((0, 0, 300, 90), fill=(30, 40, 55)); center(d, 10, 'HALDEN', 76, (235, 220, 180), 300)
center(d, 140, 'MS. PELL', 72, (25, 25, 30), 300); center(d, 240, 'HEAD LIBRARIAN', 46, (110, 110, 120), 300)
im.save(OUT / 'pellcard.png')

# ---------------------------------------------------------------- fk05: Nia's library keys, big yellow STAFF tag (hook prop)
im = Image.new('RGB', (300, 420), (255, 205, 40)); d = ImageDraw.Draw(im)
d.ellipse((120, 20, 180, 80), fill=(60, 50, 20)); d.ellipse((132, 32, 168, 68), fill=(255, 205, 40))
center(d, 110, 'HALDEN', 80, (30, 40, 55), 300); center(d, 210, 'STAFF', 110, (30, 40, 55), 300); center(d, 330, 'NIA', 70, (190, 35, 35), 300)
im.save(OUT / 'keytag.png')

# ---------------------------------------------------------------- fk06: the report torn in half, the new rota
rep = Image.open(OUT / 'report.png'); rw, rh = rep.size
rep.crop((0, 0, rw // 2, rh)).save(OUT / 'report_l.png'); rep.crop((rw // 2, 0, rw, rh)).save(OUT / 'report_r.png')
im = Image.new('RGB', (700, 520), (178, 140, 96)); d = ImageDraw.Draw(im)
r2 = random.Random(3)
for k in range(1400):
    x, y = r2.randint(0, 699), r2.randint(0, 519); d.point((x, y), fill=(150, 112, 74))
d.rectangle((40, 30, 420, 480), fill=(246, 244, 236)); d.text((60, 40), 'LIBRARY ROTA', font=F(64), fill=(30, 40, 55))
for i, (dname, who, hand) in enumerate((('MON', 'NIA  6-10PM', False), ('TUE', 'CHLOE  6-10PM', True), ('WED', 'NIA + CHLOE', True),
                                         ('THU', 'NIA  6-10PM', False), ('FRI', 'CHLOE  6-10PM', True))):
    d.text((60, 130 + i * 66), dname, font=F(50), fill=(110, 110, 120))
    if hand:   # written in by hand in blue marker, crossing out the old name
        t = Image.new('RGBA', (300, 70), (0, 0, 0, 0)); ImageDraw.Draw(t).text((0, 0), who, font=F(54), fill=(25, 70, 200))
        t = t.rotate(3, resample=Image.BICUBIC, expand=True); im.paste(t, (165, 122 + i * 66), t)
    else:
        d.text((160, 130 + i * 66), who, font=F(50), fill=(30, 30, 35))
d.rectangle((460, 60, 660, 240), fill=(255, 230, 110)); d.text((478, 80), 'LOST', font=F(60), fill=(40, 40, 40)); d.text((478, 150), 'PROPERTY', font=F(46), fill=(40, 40, 40))
d.rectangle((462, 286, 662, 476), fill=(255, 170, 205)); d.text((482, 300), 'THANK', font=F(66), fill=(150, 20, 70)); d.text((482, 368), 'YOU.  - C', font=F(60), fill=(150, 20, 70))
im.save(OUT / 'rota2.png')
print('fk06 textures ok')
