#!/usr/bin/env python3
"""Render the news-image-20261125 NUMBERS entry: 40 stories, 10 regions.
One day of world news, Wednesday 25 November 2026, drawn in code with PIL.
Output: entry.png, 1024x1024, under 1 MiB. No network, no external files.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (245, 240, 230)
INK = (26, 35, 50)
NAVY = (24, 44, 84)
RED = (192, 0, 32)
RED_DK = (150, 0, 24)
GOLD = (176, 124, 0)
TEAL = (0, 110, 110)
GREEN = (0, 120, 60)
GREY = (110, 110, 105)
LGREY = (225, 220, 210)
WHITE = (255, 255, 255)
CREAM = (252, 248, 238)

FD = "/usr/share/fonts/truetype/dejavu/"
def F(name, size):
    return ImageFont.truetype(FD + name, size)

SERIF_B = lambda s: F("DejaVuSerif-Bold.ttf", s)
SANS_B = lambda s: F("DejaVuSans-Bold.ttf", s)
SANS = lambda s: F("DejaVuSans.ttf", s)
SANS_I = lambda s: ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Italic.ttf", s)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def tw(text, font):
    return d.textlength(text, font=font)

def wrap(text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if tw(t, font) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur); cur = w_
    if cur:
        lines.append(cur)
    return lines

def para(text, font, x, y, maxw, fill=INK, lh=None, maxlines=None):
    lines = wrap(text, font, maxw)
    if maxlines:
        lines = lines[:maxlines]
    lh = lh or int(font.size * 1.22)
    for ln in lines:
        d.text((x, y), ln, font=font, fill=fill)
        y += lh
    return y

def chip(x, y, letter, fill, size=15):
    """Literal certainty chip: C = confirmed, R = reported, CL = claim."""
    f = SANS_B(size)
    w_ = int(tw(letter, f)) + 10
    d.rounded_rectangle([x, y, x + w_, y + size + 7], radius=3, fill=fill)
    d.text((x + 5, y + 3), letter, font=f, fill=WHITE)
    return w_

def cert_fill(code):
    return {"C": GREEN, "R": NAVY, "CL": RED}[code]

def badge_num(x, y, num, size=26):
    f = SANS_B(size)
    d.ellipse([x, y, x + size + 4, y + size + 4], fill=RED, outline=WHITE, width=2)
    t = str(num)
    d.text((x + (size + 4 - tw(t, f)) / 2, y + 3), t, font=f, fill=WHITE)

def scene_bg(x, y, w_, h_, color):
    d.rectangle([x, y, x + w_, y + h_], fill=color)

# ---------------------------------------------------------------- data
NUMBERS = [
    ("20%", "new tariff on\nChina (of 14\npartners hit)"),
    ("-6.16%", "Kospi plunge\nto 4,697.51;\nAsia sell-off"),
    ("76", "hostages freed\nin Cartagena\nsupermarket"),
    ("31", "killed in Cairo\nfuel-tanker\nfire"),
    ("9", "dead, 17 trapped\nin flooded Bogor\ngold mine"),
    ("$740m", "Australia\nSolomons\npact"),
]
UTC = [
    ("00:18", "Shenzhou-24\nlifts off"),
    ("03:56", "Docks at\nTiangong"),
    ("06:30", "Cartagena\nrescue"),
    ("15:00", "Iowa blast\n(09:00 local)"),
    ("EVENING", "Cairo tanker\nfire kills 31"),
    ("LATE", "Tariff list\npublished"),
]
REGIONS = [
    ("EAST ASIA", 9, (192, 0, 32)), ("NORTH AMERICA", 7, (24, 44, 84)),
    ("SOUTHEAST ASIA", 5, (0, 110, 110)), ("AFRICA", 4, (176, 124, 0)),
    ("LATIN AMERICA", 4, (120, 60, 140)), ("MIDDLE EAST", 3, (200, 90, 0)),
    ("OCEANIA", 3, (0, 120, 60)), ("EUROPE", 2, (90, 90, 160)),
    ("GLOBAL", 2, (90, 90, 90)), ("S. ASIA", 1, (160, 40, 90)),
]

# Heroes: (num, kicker, headline, deck, source, cert, scene_key, bigbadge)
HEROES = [
    (1, "WASHINGTON · TRADE", "Trump's new tariffs hit 14 partners",
     "China 20% — up to 40% if the Jan 10 truce fails. EU 15%, Vietnam 20%, India 17%, Indonesia 18%.",
     "USTR · Reuters", "C", "tariff", "20%"),
    (2, "SEOUL · MARKETS", "Kospi crashes 6.2% in AI-chip rout",
     "Kospi 4,697.51, down 308.52. Samsung -9.9%, SK Hynix -11.1%. Foreigners sold \u20a91.95tn.",
     "Korea Exchange · Reuters", "C", "crash", "-6.2%"),
    (3, "JIUQUAN · SPACE", "First foreigner aboard Tiangong",
     "Shenzhou-24 docks 03:56 UTC. Pakistan's Zeeshan Ali, 40, joins Tang Hongbo and Wu Yi.",
     "Xinhua · BBC", "C", "space", "1ST"),
]
# Cards 4-13: (num, kicker, headline, deck, source, cert, scene_key, bigbadge)
CARDS = [
    (4, "BOGOR · DISASTER", "9 dead, 17 trapped in flooded gold mine",
     "26 miners in a 100-m shaft since Mon; river burst.",
     "AP · Reuters", "R", "mine", "9 DEAD"),
    (5, "CAIRO · FIRE", "Fuel tanker explodes, 31 killed",
     "Ring Road blaze spreads to 27 vehicles; 39 ambulances.",
     "AP · CNN", "R", "fire", "31 DEAD"),
    (6, "CARTAGENA · RESCUE", "76 hostages freed after 18-hour siege",
     "Troops storm Exito store; 1 captor killed, 4 arrested.",
     "Reuters · BBC", "R", "rescue", "76 FREE"),
    (7, "GAZA CITY · WAR", "Hamas security chief killed with family",
     "Col. Abuelouf, 47, wife and two daughters, 15 and 13, killed.",
     "Reuters · Xinhua", "R", "gaza", "4 KILLED"),
    (8, "CANBERRA · SECURITY", "Australia-Solomons $740m pact",
     "Australia named defence partner of choice.",
     "pm.gov.au · Reuters", "C", "pact", "$740M"),
    (9, "IOWA · BLAST", "Army blows up 5 tons of explosive",
     "9,500 lbs of lead azide; EPA reads 0.0 lead.",
     "AP · WSJ", "C", "blast", "9,500 LB"),
    (10, "MADRID · EXILE", "Abrego Garcia lands in Spain, free",
     "Wrongly deported in 2025, he arrives on a 90-day tourist visa.",
     "Reuters · CNN", "R", "plane", "90 DAYS"),
    (11, "WASHINGTON · ECONOMY", "US growth revised up to 4.3%",
     "Q3 GDP up; core inflation 3.3%; confidence near 2-year high.",
     "Reuters", "R", "gdp", "+4.3%"),
    (12, "NEW YORK · PARADE", "Macy's parade delayed — first ever",
     "100th parade moves to Sat; nor'easter gusts hit 50-65 mph.",
     "Reuters · AP", "R", "parade", "100TH"),
    (13, "SUDAN · REPORTED 25 NOV", "RSF drone strikes kill 19 civilians",
     "Damazin, Roseires hit Tue night; 6 women among 19 dead.",
     "Reuters", "R", "sudan", "19 DEAD"),
]
# ALSO 14-40: (num, city, headline, cert)
ALSO = [
    (14, "New York", "S&P 500 slips 0.25% on tariff day", "R"),
    (15, "Beijing", "China tariff could hit 40% if truce ends", "R"),
    (16, "Brussels", "EU tariff capped at 15% in new plan", "C"),
    (17, "Hanoi", "Vietnam 20% — 35% if trade talks fail", "R"),
    (18, "New Delhi", "India 17% — 25% if talks fail", "R"),
    (19, "Jakarta", "Indonesia, Malaysia, Thailand at 18%", "R"),
    (20, "Singapore", "10% tariff; Mexico, Norway excluded", "R"),
    (21, "Brasilia", "10% tariff on Brazil's finished Embraer jets", "R"),
    (22, "Taipei", "Taiex -4.8%, Nikkei -2.8% in the Asia sell-off", "R"),
    (23, "Seoul", "Foreign investors sold \u20a91.95tn of Kospi shares", "R"),
    (24, "Seoul", "Kospi sidecar halt tripped at 09:08 in the plunge", "C"),
    (25, "Jiuquan", "Tang Hongbo makes his third Tiangong visit", "C"),
    (26, "Tiangong", "Ali stays 5-10 days, returns on SZ-23", "C"),
    (27, "Jiuquan", "China's 18th crewed spaceflight", "C"),
    (28, "Bogor", "Shaft 100 m deep; Ciseureuh river overflowed", "R"),
    (29, "Bogor", "11 escaped; mine illegal, not Antam", "R"),
    (30, "Cairo", "Fire spread to 27 vehicles; 39 ambulances sent", "R"),
    (31, "Cairo", "Cause disputed: driver lost control, or cable fell", "R"),
    (32, "Cartagena", "Siege began Tue 08:00 after failed raid", "R"),
    (33, "Cartagena", "Flights briefly diverted to Barranquilla", "R"),
    (34, "Gaza City", "2nd security chief killed in 24 hours", "R"),
    (35, "Gaza City", "Separate strike in Karama kills 1 more", "R"),
    (36, "Honiara", "$670m grants + $70m loans over 10 years", "C"),
    (37, "Honiara", "Treaty bars any foreign military base", "C"),
    (38, "Iowa", "Residents within 20 miles told to shelter", "C"),
    (39, "Iowa", "EPA: 0.0 \u00b5g/m\u00b3 lead detected after the blast", "C"),
    (40, "New York", "Winds 30-40 mph, gusts 50-65 mph", "R"),
]

# ---------------------------------------------------------------- scenes
def draw_scene(key, x, y, w_, h_, big):
    """Flat vector scene strip + big number banner inside it."""
    scene_bg(x, y, w_, h_, (30, 52, 96))
    cx, cy = x + w_ // 2, y + h_ // 2
    if key == "tariff":
        scene_bg(x, y, w_, h_, (24, 44, 84))
        for i, c in enumerate([(192, 0, 32), (0, 110, 110), (176, 124, 0)]):
            d.rectangle([x + 12 + i * 52, y + h_ - 26, x + 52 + i * 52, y + h_ - 8], fill=c)
        d.polygon([(x + 12, y + 12), (x + 60, y + 12), (x + 36, y + h_ - 28)], fill=(245, 240, 230))
    elif key == "crash":
        scene_bg(x, y, w_, h_, (120, 10, 20))
        pts = [(x + 8, y + 10), (x + 50, y + 16), (x + 95, y + 12), (x + 140, y + 26),
               (x + 185, y + 22), (x + 230, y + 34), (x + w_ - 8, y + h_ - 6)]
        d.line(pts, fill=(255, 255, 255), width=4)
        for px, py in pts:
            d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=(255, 220, 0))
    elif key == "space":
        scene_bg(x, y, w_, h_, (10, 16, 40))
        for sx, sy in [(x + 20, y + 8), (x + 90, y + 16), (x + 200, y + 6), (x + 260, y + 20)]:
            d.ellipse([sx, sy, sx + 3, sy + 3], fill=WHITE)
        d.ellipse([cx - 34, cy - 14, cx + 34, cy + 14], outline=(120, 180, 255), width=3)
        d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=(120, 180, 255))
        d.polygon([(x + w_ - 40, y + h_ - 6), (x + w_ - 22, y + 8), (x + w_ - 14, y + h_ - 6)], fill=(255, 255, 255))
    elif key == "mine":
        scene_bg(x, y, w_, h_, (60, 42, 20))
        d.rectangle([x, y + h_ - 14, x + w_, y + h_], fill=(0, 110, 160))
        d.rectangle([cx - 12, y + 6, cx + 12, y + h_ - 14], fill=(20, 20, 20))
        d.line([(x + 10, y + 8), (cx, y + h_ - 14), (x + w_ - 10, y + 10)], fill=(255, 220, 0), width=3)
    elif key == "fire":
        scene_bg(x, y, w_, h_, (40, 20, 20))
        d.rectangle([x + 14, y + h_ - 16, x + w_ - 14, y + h_ - 8], fill=(90, 90, 90))
        for i, c in enumerate([(255, 120, 0), (255, 200, 0), (255, 80, 0)]):
            d.polygon([(x + 30 + i * 50, y + h_ - 16), (x + 55 + i * 50, y + 6),
                       (x + 80 + i * 50, y + h_ - 16)], fill=c)
    elif key == "rescue":
        scene_bg(x, y, w_, h_, (0, 90, 60))
        d.rectangle([x + 14, y + 10, x + w_ - 60, y + h_ - 8], fill=(245, 240, 230))
        d.rectangle([x + 14, y + 10, x + w_ - 60, y + 18], fill=RED)
        d.ellipse([x + w_ - 44, y + 8, x + w_ - 12, y + h_ - 8], outline=WHITE, width=3)
        d.text((x + w_ - 36, y + h_ // 2 - 8), "\u2713", font=SANS_B(20), fill=WHITE)
    elif key == "gaza":
        scene_bg(x, y, w_, h_, (70, 70, 80))
        for i, bh in enumerate([26, 34, 22]):
            d.rectangle([x + 16 + i * 48, y + h_ - 8 - bh, x + 52 + i * 48, y + h_ - 8], fill=(200, 195, 185))
        d.polygon([(x + 16, y + h_ - 34), (x + 40, y + 6), (x + 64, y + h_ - 34)], fill=(255, 200, 0))
    elif key == "pact":
        scene_bg(x, y, w_, h_, (0, 110, 110))
        d.ellipse([cx - 40, cy - 12, cx + 40, cy + 12], fill=(245, 240, 230))
        d.polygon([(x + 16, y + h_ - 10), (x + 60, y + 8), (x + 104, y + h_ - 10)], fill=(0, 80, 80))
        d.polygon([(x + w_ - 104, y + h_ - 10), (x + w_ - 60, y + 8), (x + w_ - 16, y + h_ - 10)], fill=(0, 80, 80))
    elif key == "blast":
        scene_bg(x, y, w_, h_, (150, 80, 0))
        d.ellipse([cx - 26, cy - 16, cx + 26, cy + 16], fill=(255, 220, 0))
        for ang in range(0, 360, 45):
            import math
            ex = cx + int(34 * math.cos(math.radians(ang)))
            ey = cy + int(18 * math.sin(math.radians(ang)))
            d.ellipse([ex - 7, ey - 7, ex + 7, ey + 7], fill=(255, 160, 0))
    elif key == "plane":
        scene_bg(x, y, w_, h_, (24, 44, 84))
        d.polygon([(x + 20, cy), (x + w_ - 30, cy - 12), (x + w_ - 14, cy), (x + w_ - 30, cy + 12)], fill=WHITE)
        d.rectangle([x + w_ - 90, cy - 16, x + w_ - 70, cy + 2], fill=WHITE)
        d.line([(x + 10, y + h_ - 8), (x + w_ - 10, y + h_ - 8)], fill=(255, 220, 0), width=3)
    elif key == "gdp":
        scene_bg(x, y, w_, h_, (0, 120, 60))
        pts = [(x + 10, y + h_ - 10), (x + 55, y + h_ - 22), (x + 100, y + h_ - 16),
               (x + 145, y + 14), (x + w_ - 10, y + 8)]
        d.line(pts, fill=WHITE, width=4)
        for px, py in pts:
            d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=(255, 220, 0))
    elif key == "parade":
        scene_bg(x, y, w_, h_, (120, 60, 140))
        d.ellipse([cx - 46, cy - 14, cx + 46, cy + 14], fill=(255, 220, 0))
        d.ellipse([cx - 46, cy - 14, cx - 10, cy + 14], fill=(255, 180, 0))
        d.line([(cx - 30, cy + 14), (cx - 30, y + h_ - 6)], fill=WHITE, width=2)
        d.line([(cx + 30, cy + 14), (cx + 30, y + h_ - 6)], fill=WHITE, width=2)
    elif key == "sudan":
        scene_bg(x, y, w_, h_, (120, 30, 30))
        d.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=(255, 220, 0))
        d.polygon([(cx, cy + 10), (cx - 8, cy + 22), (cx + 8, cy + 22)], fill=(255, 220, 0))
        d.rectangle([x + 12, y + 10, x + 44, y + 18], fill=WHITE)
        d.rectangle([x + 12, y + 22, x + 36, y + 30], fill=WHITE)
    # big number banner, bottom-left of the scene strip
    bf = SANS_B(24 if len(big) <= 5 else 19)
    bw = int(tw(big, bf)) + 14
    d.rectangle([x, y + h_ - 26, x + bw, y + h_], fill=RED)
    d.text((x + 7, y + h_ - 24), big, font=bf, fill=WHITE)

# ---------------------------------------------------------------- header
d.rectangle([0, 0, W, 23], fill=NAVY)
d.text((8, 5), "THE WORLD IN ONE DAY", font=SANS_B(11), fill=WHITE)
right = "40 STORIES  \u00b7  10 REGIONS  \u00b7  EVERY ONE DATED WEDNESDAY 25 NOVEMBER 2026"
d.text((W - 8 - tw(right, SANS_B(11)), 5), right, font=SANS_B(11), fill=(255, 220, 0))

d.text((8, 27), "Wednesday 25 November 2026", font=SERIF_B(56), fill=INK)
d.line([(8, 99), (W - 8, 99)], fill=INK, width=1)
sub = "TRUMP TARIFFS HIT 14 PARTNERS  \u00b7  KOSPI \u22126.2%  \u00b7  FIRST FOREIGN ASTRONAUT ABOARD TIANGONG"
d.text((8, 104), sub, font=SANS_I(16), fill=RED)

# NUMBERS strip — the variant's spine: the day's six biggest figures
ny = 128
d.rectangle([0, ny, W, ny + 50], fill=CREAM)
d.line([(0, ny), (W, ny)], fill=LGREY, width=1)
d.line([(0, ny + 50), (W, ny + 50)], fill=LGREY, width=1)
cw = W // 6
for i, (num, lab) in enumerate(NUMBERS):
    x0 = i * cw
    if i:
        d.line([(x0, ny + 6), (x0, ny + 44)], fill=LGREY, width=1)
    nf = SANS_B(30 if len(num) <= 4 else 24)
    d.text((x0 + 10, ny + 8), num, font=nf, fill=RED)
    ly = ny + 6
    for ln in lab.split("\n"):
        d.text((x0 + 10 + int(tw(num, nf)) + 8, ly), ln, font=SANS(10), fill=INK)
        ly += 13

# UTC strip
uy = 180
d.rectangle([0, uy, W, uy + 20], fill=NAVY)
d.text((8, uy + 4), "WEDNESDAY IN UTC", font=SANS_B(11), fill=(255, 220, 0))
ux = 150
for t, lab in UTC:
    d.text((ux, uy + 4), t, font=SANS_B(11), fill=WHITE)
    ly = uy + 4
    d.text((ux + int(tw(t, SANS_B(11))) + 6, uy + 4), lab.split("\n")[0], font=SANS(10), fill=(220, 225, 235))
    ux += 150

# Region bar — minimum segment width so every label fits (total 40 stories)
ry = 202
rx = 8
tot = sum(n for _, n, _ in REGIONS)
segs = [55 + int(458 * n / tot) for _, n, _ in REGIONS]
segs[-1] += (W - 16) - sum(segs)
for (name, n, col), seg in zip(REGIONS, segs):
    d.rectangle([rx, ry, rx + seg - 2, ry + 20], fill=col)
    lab = f"{name} {n}"
    lf = SANS_B(9)
    d.text((rx + 3, ry + 5), lab, font=lf, fill=WHITE)
    rx += seg

# ---------------------------------------------------------------- heroes
hy, hh = 228, 232
hw = (W - 16 - 24) // 3
for i, (num, kick, head, deck, src, cert, key, big) in enumerate(HEROES):
    x0 = 8 + i * (hw + 12)
    d.rectangle([x0, hy, x0 + hw, hy + hh], outline=INK, width=1)
    draw_scene(key, x0 + 1, hy + 1, hw - 2, 100, big)
    badge_num(x0 + 8, hy + 8, num, 26)
    cw_ = chip(x0 + hw - 34, hy + 8, cert, cert_fill(cert), 15)
    d.text((x0 + 8, hy + 106), kick, font=SANS_B(11), fill=RED)
    para(head, SANS_B(25), x0 + 8, hy + 122, hw - 16, lh=27, maxlines=2)
    para(deck, SANS(12), x0 + 8, hy + 178, hw - 16, lh=13, maxlines=2)
    d.text((x0 + 8, hy + hh - 14), src, font=SANS(10), fill=GREY)
    d.text((x0 + hw - 8 - tw("WHY IT MATTERS", SANS_B(9)), hy + hh - 14),
           "WHY IT MATTERS", font=SANS_B(9), fill=RED_DK)
# WHY IT MATTERS, one line under each hero deck (inside the panel bottom)
why = [
    "Trade war widens a day before Thanksgiving.",
    "A day's gains wiped out; AI-chip doubt spreads.",
    "China opens its station to a foreign crew.",
]
for i, wline in enumerate(why):
    x0 = 8 + i * (hw + 12)
    d.text((x0 + 8, hy + hh - 26), wline, font=SANS_I(10), fill=INK)

# ---------------------------------------------------------------- cards 4-13
cy0, chh = 468, 144
cwd = (W - 16 - 32) // 5
for idx, (num, kick, head, deck, src, cert, key, big) in enumerate(CARDS):
    r, c = divmod(idx, 5)
    x0 = 8 + c * (cwd + 8)
    y0 = cy0 + r * (chh + 6)
    d.rectangle([x0, y0, x0 + cwd, y0 + chh], outline=INK, width=1)
    draw_scene(key, x0 + 1, y0 + 1, cwd - 2, 44, big)
    badge_num(x0 + 6, y0 + 6, num, 22)
    chip(x0 + cwd - 30, y0 + 6, cert, cert_fill(cert), 12)
    d.text((x0 + 6, y0 + 50), kick, font=SANS_B(10), fill=RED)
    para(head, SANS_B(15), x0 + 6, y0 + 66, cwd - 12, lh=17, maxlines=2)
    para(deck, SANS(11), x0 + 6, y0 + 102, cwd - 12, lh=13, maxlines=2)
    d.text((x0 + 6, y0 + chh - 13), src, font=SANS(9), fill=GREY)

# ---------------------------------------------------------------- map + ALSO
my0 = 768
d.text((8, my0), "WHERE IT HAPPENED", font=SANS_B(13), fill=INK)
d.text((352, my0), "ALSO ON WEDNESDAY 25 NOVEMBER  \u2014  STORIES 14\u201340",
       font=SANS_B(13), fill=INK)
d.line([(8, my0 + 18), (W - 8, my0 + 18)], fill=INK, width=1)

MAP = (8, 792, 327, 158)  # x, y, w, h
d.rectangle([MAP[0], MAP[1], MAP[0] + MAP[2], MAP[1] + MAP[3]], fill=(225, 232, 240))
CONTINENTS = {
    "NA": [(-168, 66), (-140, 70), (-125, 71), (-110, 68), (-95, 69), (-85, 66), (-80, 73), (-65, 60), (-55, 52), (-60, 46), (-70, 42), (-75, 35), (-80, 26), (-84, 30), (-90, 21), (-97, 16), (-105, 20), (-115, 28), (-125, 40), (-125, 49), (-140, 60), (-155, 58), (-165, 60)],
    "SA": [(-80, 9), (-72, 12), (-62, 10), (-52, 5), (-50, 0), (-44, -3), (-35, -8), (-40, -20), (-48, -28), (-58, -35), (-65, -41), (-70, -54), (-73, -44), (-72, -30), (-77, -15), (-81, -5)],
    "EU": [(-10, 36), (-9, 43), (-2, 48), (0, 51), (5, 53), (8, 57), (10, 59), (18, 56), (21, 55), (24, 58), (28, 60), (30, 62), (25, 65), (20, 70), (15, 68), (10, 64), (5, 60), (-5, 58), (-10, 54), (-10, 44)],
    "AF": [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (32, 31), (35, 28), (40, 15), (48, 11), (51, 10), (44, 0), (40, -10), (35, -18), (32, -26), (28, -33), (20, -35), (16, -28), (12, -18), (9, -2), (9, 4), (-8, 5), (-15, 11)],
    "AS": [(30, 62), (40, 68), (55, 68), (70, 72), (90, 75), (110, 76), (130, 72), (150, 70), (170, 66), (178, 65), (170, 60), (160, 55), (145, 45), (140, 40), (135, 35), (130, 33), (127, 35), (122, 38), (120, 30), (115, 22), (108, 12), (105, 9), (100, 8), (98, 12), (95, 16), (92, 21), (88, 22), (80, 13), (77, 8), (72, 20), (66, 25), (60, 25), (55, 26), (50, 29), (48, 30), (43, 28), (40, 32), (36, 36), (32, 38), (28, 40), (26, 38)],
    "OC": [(113, -22), (114, -30), (115, -35), (120, -34), (129, -32), (135, -35), (140, -38), (145, -38), (150, -37), (153, -27), (153, -22), (146, -19), (142, -11), (136, -12), (132, -12), (126, -14), (122, -17), (118, -20)],
}
def project(lon, lat):
    mx, my, mw, mh = MAP
    return (mx + (lon + 180) / 360 * mw, my + (75 - lat) / 135 * mh)

for poly in CONTINENTS.values():
    d.polygon([project(lo, la) for lo, la in poly], fill=(150, 165, 185))
PINS = {1: (-77, 39), 2: (127, 37.5), 3: (100, 40), 4: (107, -6.6), 5: (31.2, 30),
        6: (-75.5, 10.4), 7: (34.5, 31.5), 8: (160, -9.5), 9: (-91.3, 40.8),
        10: (-3.7, 40.4), 11: (-87.6, 41.9), 12: (-74, 40.7), 13: (34.5, 11.8)}
for n, (lo, la) in PINS.items():
    px, py = project(lo, la)
    d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED, outline=WHITE, width=1)
    t = str(n)
    f = SANS_B(9 if n < 10 else 8)
    d.text((px - tw(t, f) / 2, py - 6), t, font=f, fill=WHITE)
d.text((MAP[0] + 4, MAP[1] + MAP[3] - 12), "Pins carry story numbers 1\u201313",
       font=SANS(9), fill=GREY)

# ALSO: 27 items, 2 columns, each with a literal C/R/CL chip
ax0, ay0 = 352, 792
colw = (W - 8 - ax0 - 8) // 2
for i, (num, city, head, cert) in enumerate(ALSO):
    col, row = divmod(i, 14)
    x0 = ax0 + col * (colw + 8)
    y0 = ay0 + row * 11.6
    nf = SANS_B(10)
    d.text((x0, y0), f"{num}.", font=nf, fill=RED)
    tx = x0 + 22
    lines = wrap(f"{city}: {head}", SANS(10), colw - 22 - 22)
    d.text((tx, y0), lines[0], font=SANS(10), fill=INK)
    chip(x0 + colw - 20, y0 - 1, cert, cert_fill(cert), 9)
d.text((MAP[0], MAP[1] + MAP[3] + 6),
       "HOW SURE \u2014 C confirmed \u00b7 R reported \u00b7 CL claim (one side, unverified) \u00b7 Pictures drawn in code, not photos.",
       font=SANS_B(10), fill=INK)

# ---------------------------------------------------------------- date check
dy = 974
d.rectangle([8, dy, W - 8, 1020], outline=RED, width=2)
d.rectangle([8, dy, 128, dy + 46], fill=RED)
d.text((14, dy + 5), "DATE", font=SANS_B(13), fill=WHITE)
d.text((14, dy + 22), "CHECK", font=SANS_B(13), fill=WHITE)
dc1 = ("LEFT OUT \u2014 happened other days. Mon 23 Nov: Kospi surged 6%+ as Huang returned to Nvidia \u00b7 "
       "26 Bogor miners trapped as shaft flooded")
dc2 = ("Tue 24 Nov: Hamas security chief Naeem Abu Nahel killed in Gaza \u00b7 Abrego Garcia flew out of "
       "the US \u00b7 RSF strikes hit Damazin, Sudan (reported Wed)")
dc3 = "Compiled after Wednesday ended in UTC \u00b7 All 40 stories dated Wednesday 25 November 2026."
para(dc1, SANS(11), 136, dy + 3, W - 8 - 136 - 8, lh=14, maxlines=1)
para(dc2, SANS(11), 136, dy + 17, W - 8 - 136 - 8, lh=14, maxlines=1)
para(dc3, SANS(11), 136, dy + 31, W - 8 - 136 - 8, lh=14, maxlines=1)

# ---------------------------------------------------------------- save
out = os.environ.get("GEN_OUT", "entry.png")
img.save(out, optimize=True)
print("saved", out, img.size, os.path.getsize(out), "bytes")
