"""Flat textures for Last $100 Ep 7, THE ENDING (A: forgive him): phone on speaker (MOM), Rosa's Diner signs,
menu, the staff board (ELI now has a printed tag: WAITER, + sticky notes SORRY - J and THANKS - E: the clue), the $100 note
(fictional design), Mom's note, the PAY envelope, the KITCHEN plate,
the bright street through the windows, and for the new night set outside: the diner's glowing windows, the neon ROSA'S
sign, a CLOSED sign and the night street across the road."""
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




def rec(d, W, H, im):
    d.rectangle((0, 0, W, H), fill=(150, 120, 90))
    for k in range(9): d.rectangle((0, 120 + k * 120, W, 180 + k * 120), fill=(160, 130, 100))
    d.ellipse((40, 90, 80, 130), fill=(255, 40, 40)); d.text((95, 86), 'REC 01:42', font=F(52), fill=(255, 255, 255))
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
im = Image.new('RGB', (800, 640), (150, 110, 70)); d = ImageDraw.Draw(im); r = random.Random(4)
for i in range(1400):
    x, y = r.uniform(0, 800), r.uniform(0, 640); c = r.randint(120, 175); d.point((x, y), fill=(c, int(c * 0.72), int(c * 0.45)))
d.rectangle((0, 0, 799, 639), outline=(90, 60, 35), width=18)
center(d, 30, 'STAFF', 96, (255, 255, 255), 800)
tags = [('ROSA', 'OWNER', (60, 60, 64)), ('JAY', 'LINE COOK', (60, 60, 64)), ('ELI', 'WAITER', (60, 60, 64))]
for i, (n, role, col) in enumerate(tags):
    x = 70 + i * 240; y = 210
    d.ellipse((x + 75, y - 40, x + 95, y - 20), fill=(200, 200, 200))
    d.rounded_rectangle((x, y, x + 180, y + 250), 16, fill=(250, 248, 240), outline=(30, 30, 30), width=4)
    d.rectangle((x, y, x + 180, y + 60), fill=(190, 40, 40))
    center_x = x + 90
    f = F(76 if len(n) < 6 else 54); w = d.textlength(n, font=f); d.text((center_x - w / 2, y + 90), n, font=f, fill=(25, 25, 25))
    f = F(36); w = d.textlength(role, font=f); d.text((center_x - w / 2, y + 180), role, font=f, fill=(90, 90, 90))
x = 70 + 2 * 240; y = 210
for (txt, sig, col, pos, rot) in (('SORRY', '- J', (255, 222, 70, 255), (x - 90, y + 222), -8), ('THANKS', '- E', (130, 220, 255, 255), (x + 70, y + 228), 7)):
    note = Image.new('RGBA', (190, 170), col); nd = ImageDraw.Draw(note)
    nd.text((18, 18), txt, font=F(58), fill=(30, 60, 160)); nd.text((60, 92), sig, font=F(58), fill=(30, 60, 160))
    note = note.rotate(rot, expand=True, fillcolor=(0, 0, 0, 0))
    im.paste(note, pos, note)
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

# KITCHEN plate over the swing doors
im = Image.new('RGB', (500, 120), (30, 30, 32)); d = ImageDraw.Draw(im)
d.rectangle((4, 4, 495, 115), outline=(200, 200, 200), width=6); center(d, 12, 'KITCHEN', 100, (240, 240, 235), 500)
im.save(OUT / 'kitchen.png')

print('textures ok')

# ---------------------------------------------------------------- night set outside the diner (new)
# the diner's big windows seen from the street at night: warm interior, pendants, counter, stools, booth (soft, blurred)
im = Image.new('RGB', (1200, 600), (120, 70, 35)); d = ImageDraw.Draw(im)
for y in range(600):
    k = y / 600; d.line((0, y, 1200, y), fill=(int(250 - 70 * k), int(200 - 80 * k), int(130 - 70 * k)))
d.rectangle((0, 380, 1200, 600), fill=(120, 30, 30))                       # red counter
d.rectangle((0, 370, 1200, 392), fill=(235, 230, 220))
for k in range(9):
    x = 60 + k * 135; d.ellipse((x - 40, 430, x + 40, 460), fill=(170, 25, 30)); d.rectangle((x - 6, 455, x + 6, 600), fill=(200, 200, 205))
for k in range(5):
    x = 120 + k * 240; d.line((x, 0, x, 70), fill=(60, 40, 20), width=4); d.ellipse((x - 45, 60, x + 45, 110), fill=(255, 240, 190))
d.rectangle((420, 150, 780, 300), fill=(40, 35, 30)); d.rectangle((440, 165, 760, 285), fill=(70, 60, 45))
im = im.filter(ImageFilter.GaussianBlur(5)); im.save(OUT / 'dinerwin.png')

# neon sign: ROSA'S in pink-red neon tubes on black (emissive plane; black reads as the dark sign box)
im = Image.new('RGB', (900, 300), (0, 0, 0)); d = ImageDraw.Draw(im)
f = F(230); w = d.textlength("ROSA'S", font=f); d.text(((900 - w) / 2, 20), "ROSA'S", font=f, fill=(255, 70, 110))
glow = im.filter(ImageFilter.GaussianBlur(14)); im = Image.blend(glow, im, 0.6)
d = ImageDraw.Draw(im); f = F(64); w = d.textlength('DINER  ·  OPEN LATE', font=f); d.text(((900 - w) / 2, 235), 'DINER  ·  OPEN LATE', font=f, fill=(255, 200, 120))
im.save(OUT / 'neon.png')

# CLOSED sign hanging in the door glass
im = Image.new('RGB', (400, 170), (245, 240, 230)); d = ImageDraw.Draw(im)
d.rectangle((6, 6, 394, 164), outline=(200, 40, 40), width=8); center(d, 20, 'CLOSED', 130, (200, 40, 40), 400)
im.save(OUT / 'closed.png')

# the street across the road at night: dark buildings with a few lit windows, a far streetlight
im = Image.new('RGB', (1600, 700), (12, 16, 30)); d = ImageDraw.Draw(im); r = random.Random(9)
for y in range(700):
    k = y / 700; d.line((0, y, 1600, y), fill=(int(14 + 16 * k), int(18 + 18 * k), int(40 + 10 * k)))
for i in range(8):
    x = i * 200 + r.randint(-20, 20); h = r.randint(300, 520)
    d.rectangle((x, 700 - h, x + 180, 700), fill=(22 + i % 3 * 4, 22, 30))
    for wy in range(700 - h + 30, 660, 60):
        for wx in range(x + 20, x + 160, 45):
            if r.random() < 0.3:
                d.rectangle((wx, wy, wx + 24, wy + 32), fill=(255, 200 + r.randint(-30, 30), 120))
im = im.filter(ImageFilter.GaussianBlur(4)); im.save(OUT / 'nightstreet.png')


# ---------------------------------------------------------------- lh07 props
def call(d, W, H, im):
    d.rectangle((0, 0, W, H), fill=(20, 60, 40))
    center(d, 260, 'MOM', 150, (255, 255, 255), W); center(d, 430, 'ON SPEAKER  00:42', 52, (200, 240, 210), W)
    d.ellipse((W // 2 - 70, H - 230, W // 2 + 70, H - 90), fill=(220, 40, 40))
phone('call_mom', (0, 0, 0), '9:41 PM', '31%', call)

# the $100 note: a fictional design, not a real bill (same as lh01)
W, H = 640, 280
im = Image.new('RGB', (W, H), (176, 196, 170)); d = ImageDraw.Draw(im)
d.rectangle((10, 10, W - 10, H - 10), outline=(70, 100, 70), width=6)
for k in range(0, W, 14): d.line((k, 30, k + 60, H - 30), fill=(160, 184, 155), width=2)
d.ellipse((W // 2 - 90, 50, W // 2 + 90, 230), fill=(150, 175, 145), outline=(70, 100, 70), width=4)
center(d, 92, '100', 110, (50, 80, 50), W)
d.text((26, 18), '100', font=F(70), fill=(50, 80, 50)); d.text((W - 110, H - 92), '100', font=F(70), fill=(50, 80, 50))
d.text((26, H - 70), 'ONE HUNDRED', font=F(48), fill=(50, 80, 50))
im.save(OUT / 'bill.png')

# Mom's note (same as lh01)
W, H = 600, 520
im = Image.new('RGB', (W, H), (236, 228, 205)); d = ImageDraw.Draw(im)
for y in range(70, H, 52): d.line((20, y, W - 20, y), fill=(160, 190, 215), width=2)
for i, (t, c) in enumerate((('FOR EMERGENCIES ONLY.', (30, 30, 40)), ('PROMISE ME YOU WON\'T', (170, 30, 30)), ('DO WHAT YOUR DAD DID.', (170, 30, 30)), ('', None), ('LOVE YOU. - MOM', (30, 30, 40)))):
    if t: d.text((40, 30 + i * 104), t, font=F(70), fill=c)
im.save(OUT / 'note.png')

# Rosa's pay envelope
im = Image.new('RGB', (500, 280), (240, 232, 210)); d = ImageDraw.Draw(im)
d.rectangle((0, 0, 499, 279), outline=(180, 160, 120), width=6)
d.text((40, 40), 'ELI', font=F(130), fill=(30, 60, 160)); d.text((40, 180), "PAY  -  ROSA'S", font=F(64), fill=(170, 30, 30))
im.save(OUT / 'envelope.png')
print('lh07 textures ok')
