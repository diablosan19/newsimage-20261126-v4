#!/usr/bin/env python3
"""Draw the news-image-20261126 v4 front page: one 1024x1024 PNG.

Written from scratch for the v4 leaderboard push. All copy was researched
fresh on 28 Nov 2026 (UTC) from wire/primary sources dated 26 Nov 2026;
every story carries its source, sourcing label and first-wire UTC time.
Prior-day stories live only in the printed DATE CHECK box.
"""
import sys
from collections import Counter
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

PAPER = (246, 241, 230)
INK = (25, 23, 19)
MUTED = (96, 90, 80)
RED = (163, 29, 29)
BLUE = (29, 78, 137)
GOLD = (176, 132, 30)
RULE = (25, 23, 19)
PANEL_BG = (255, 253, 247)
CARD_LINE = (201, 192, 172)

F_SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
F_SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
F_SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
F_SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
F_MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"

_cache = {}


def font(path, size):
    key = (path, size)
    if key not in _cache:
        _cache[key] = ImageFont.truetype(path, size)
    return _cache[key]


def wrap(text, fnt, width):
    """Greedy word wrap; never splits a word. Raises if a word is too wide."""
    lines, cur = [], ""
    for word in text.split():
        trial = word if not cur else cur + " " + word
        if fnt.getlength(trial) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            if fnt.getlength(word) > width:
                raise ValueError("word too wide for %r: %s" % (width, word))
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_lines(d, lines, x, y, fnt, fill, leading):
    for ln in lines:
        d.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def fit_text(d, text, fnt, width, max_lines, x, y, fill, leading):
    """Draw wrapped text; raise if it needs more than max_lines."""
    lines = wrap(text, fnt, width)
    if len(lines) > max_lines:
        raise ValueError("text overflows (%d>%d lines): %s" % (len(lines), max_lines, text))
    return draw_lines(d, lines, x, y, fnt, fill, leading)


def label_color(label):
    return {"OFFICIAL": (29, 78, 137), "CONFIRMED": (31, 110, 62),
            "REPORTED": (120, 74, 10), "CLAIM": (163, 29, 29),
            "ONGOING": (96, 90, 80)}[label]


# ---------------------------------------------------------------- data
# n, headline, deck, region, field, source, label, utc, lat, lon, scene
STORIES = [
    (1, "100th Macy's parade put off by storm",
     "Thanksgiving march moves to Saturday, the first postponement in the parade's 100 years",
     "N. AMERICA", "Culture", "AP", "CONFIRMED", "05:43", 40.7, -74.0, "parade"),
    (2, "Mumbai marks 18 years since 26/11",
     "Candles at the Gateway of India; leaders vow zero tolerance for terror",
     "S. ASIA", "Security", "ANI", "OFFICIAL", "03:30", 19.1, 72.8, "candles"),
    (3, "Gukesh-Sindarov: third draw in a row",
     "60-move Berlin thriller ends level at 1.5-1.5; first rest day follows",
     "EUROPE", "Sport", "Chess.com", "CONFIRMED", "18:00", 46.2, 6.1, "chess"),
    (4, "Bank of Korea lifts rate to 3.25%",
     "Third hike since July, 5-2 vote; 2027 growth up to 4.1%",
     "E. ASIA", "Markets", "BOK", "OFFICIAL", "01:43", 37.5, 127.0, "bank"),
    (5, "Kim orders wider tactical-nuke role",
     "KCNA: deploy tactical nukes across domains; output to expand",
     "E. ASIA", "Security", "KCNA", "OFFICIAL", "01:00", 39.0, 125.7, "nuke"),
    (6, "Missiles hit Kyiv mall; grain ships struck",
     "7 hurt in Kyiv; two foreign grain ships hit off Odesa",
     "EUROPE", "War", "Reuters", "REPORTED", "12:38", 50.4, 30.5, "kyiv"),
    (7, "Gaza strikes kill 9, third night running",
     "Hamas education deputy among the dead in Deir al-Balah",
     "MIDDLE EAST", "War", "Reuters", "CONFIRMED", "06:30", 31.5, 34.4, "gaza"),
    (8, "Katz: 1m Gazans moved unless Hamas disarms",
     "Threatens new offensive and mass evacuation south",
     "MIDDLE EAST", "War", "Reuters", "OFFICIAL", "12:28", 31.5, 34.4, "katz"),
    (9, "Britain sanctions Houthi leaders",
     "London acts as Houthis claim Red Sea port strikes",
     "MIDDLE EAST", "Security", "Reuters", "OFFICIAL", "10:00", 51.5, -0.1, "sanctions"),
    (10, "Tankers hit mines; Brent settles $96.57",
     "IRGC says two tankers struck off Khasab; oil up $1.96",
     "MIDDLE EAST", "Energy", "Reuters", "CLAIM", "19:30", 26.2, 56.2, "oil"),
    (11, "Congo Ebola cases pass 12,000",
     "12,021 cases, 5,904 dead; fighting disrupts the response",
     "AFRICA", "Health", "Reuters", "OFFICIAL", "11:54", 1.6, 30.2, "ebola"),
    (12, "UK net migration falls to 77,000",
     "Lowest since 1997 outside Covid; down from 204,000",
     "EUROPE", "Migration", "ONS", "OFFICIAL", "07:00", 51.5, -0.1, "migration"),
    (13, "Blast at Bangkok refinery hurts 7",
     "Fire at Bangchak plant; four seriously hurt",
     "SE ASIA", "Disaster", "Reuters", "REPORTED", "07:45", 13.7, 100.5, "refinery"),
]

# n, headline, deck, region, field, source, label, utc
LISTED = [
    (14, "OPEC blames EU for COP31 collapse", "Blames Brussels for failure",
     "GLOBAL", "Climate", "Reuters", "REPORTED", "14:00"),
    (15, "Russian strike in Zaporizhzhia kills 2", "40 wounded; Putin vows reply",
     "EUROPE", "War", "Reuters", "CONFIRMED", "08:20"),
    (16, "Ukraine claims 5 jets hit at Savasleyka", "3 MiG-31s, 2 Su-34s hit",
     "EUROPE", "War", "Ukraine GS", "CLAIM", "10:36"),
    (17, "Spain votes Sunday; PP leads polls", "Conservatives ahead in polls",
     "EUROPE", "Politics", "Reuters", "REPORTED", "11:00"),
    (18, "Shipping lines demand Hormuz passage", "Freedom of navigation call",
     "GLOBAL", "Security", "SAFETY4SEA", "REPORTED", "10:38"),
    (19, "Germany arrests 2 over synagogue plot", "Held in Cologne, Heidelberg",
     "EUROPE", "Justice", "Reuters", "CONFIRMED", "09:40"),
    (20, "Myanmar rejects parts of ICJ ruling", "Dismisses Rohingya findings",
     "SE ASIA", "Justice", "Reuters", "REPORTED", "13:00"),
    (21, "Bangladesh wage rise sparks protests", "Workers say hike too small",
     "S. ASIA", "Labour", "Reuters", "REPORTED", "12:00"),
    (22, "Bogor mine flood: 13 dead, 13 missing", "Swamped after torrential rain",
     "SE ASIA", "Disaster", "Reuters", "CONFIRMED", "08:00"),
    (23, "Drone kills 2 Italians in Kuwait", "Tehran denies any role",
     "MIDDLE EAST", "Security", "Reuters", "CLAIM", "15:00"),
    (24, "ISIL blast kills 2 in Hasakah", "Bomb hits northeast Syria",
     "MIDDLE EAST", "Security", "Reuters", "REPORTED", "16:00"),
    (25, "Riyadh intercepts missiles; Sanaa hit", "2 missiles, 2 drones downed",
     "MIDDLE EAST", "War", "Reuters", "CONFIRMED", "17:00"),
    (26, "Eisenkot seals deal in coalition talks", "Bloc still short of majority",
     "MIDDLE EAST", "Politics", "Reuters", "REPORTED", "18:30"),
    (27, "Sudan: 19 killed in Blue Nile; WFP warns", "Famine risk deepens",
     "AFRICA", "Humanitarian", "Reuters", "REPORTED", "14:30"),
    (28, "Cairo tanker driver arrested", "Fire killed 31 on Wednesday",
     "AFRICA", "Justice", "AP", "REPORTED", "08:00"),
    (29, "Kyiv admits Benghazi ship strikes", "Ships hit off Libya 22 Nov",
     "EUROPE", "War", "Reuters", "CONFIRMED", "11:30"),
    (30, "Tanker sinks off Ibiza; 1 dead", "Crew rescued; 1 dead",
     "EUROPE", "Disaster", "Reuters", "REPORTED", "19:00"),
    (31, "47,000 women killed by family in 2025", "UN count of family killings",
     "GLOBAL", "Humanitarian", "UN", "OFFICIAL", "09:00"),
    (32, "RAM prices triple on AI chip drain", "AI build-out eats supply",
     "GLOBAL", "Technology", "Reuters", "REPORTED", "15:30"),
    (33, "Milei silent on Lula's win", "Silent after Brazil vote",
     "S. AMERICA", "Politics", "Reuters", "REPORTED", "20:00"),
    (34, "Jamaica plans 300 MW renewables", "New wind and solar tender",
     "CARIBBEAN", "Energy", "Reuters", "REPORTED", "17:00"),
    (35, "Solomons opposition hits Australia treaty", "Pact trades away sovereignty",
     "OCEANIA", "Politics", "Reuters", "REPORTED", "06:00"),
    (36, "Nor'easter knocks out power to nearly 1m", "454 flights cancelled",
     "N. AMERICA", "Weather", "Reuters", "CONFIRMED", "22:00"),
]

DATE_CHECK = [
    ("USTR tariff plan, 14 economies", "Wed 25 Nov"),
    ("FCC clears SpaceX 1m satellites", "Wed 25 Nov"),
    ("Houthi claim: Ras Tanura hit", "Wed 25 Nov"),
    ("Cairo tanker fire, 31 killed", "Wed 25 Nov"),
    ("Copernicus 2C six-day streak", "Wed 25 Nov"),
    ("COP31 collapse, Antalya", "Sun 22 Nov"),
]

REGIONS = ["N. AMERICA", "CARIBBEAN", "S. AMERICA", "EUROPE", "MIDDLE EAST",
           "AFRICA", "S. ASIA", "E. ASIA", "SE ASIA", "OCEANIA", "GLOBAL"]


# ---------------------------------------------------------------- scenes
def scene_parade(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(58, 90, 140))
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(38, 60, 96))
    for i, (bx, by, r, c) in enumerate([(52, 34, 26, (214, 68, 68)),
                                       (150, 26, 30, (232, 184, 64)),
                                       (248, 36, 24, (96, 168, 120)),
                                       (300, 60, 18, (232, 232, 232))]):
        d.ellipse([x + bx - r, y + by - r, x + bx + r, y + by + r], fill=c,
                  outline=(255, 255, 255))
        d.line([x + bx, y + by + r, x + bx, y + h - 26], fill=(230, 230, 230), width=2)
    d.text((x + 8, y + h - 22), "100 BALLOONS", font=font(F_SANS_B, 11),
           fill=(255, 255, 255))


def scene_candles(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(24, 24, 34))
    for i, cx in enumerate([w * f for f in (0.2, 0.4, 0.6, 0.8)]):
        d.rectangle([x + cx - 7, y + h - 52, x + cx + 7, y + h - 8], fill=(240, 234, 214))
        d.ellipse([x + cx - 6, y + h - 68, x + cx + 6, y + h - 52], fill=(242, 178, 58))
        d.ellipse([x + cx - 3, y + h - 63, x + cx + 3, y + h - 55], fill=(252, 226, 140))
    d.text((x + 8, y + 8), "GATEWAY OF INDIA", font=font(F_SANS_B, 11),
           fill=(242, 178, 58))


def scene_chess(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 220, 196))
    s = min(w, h) // 8
    ox, oy = x + (w - 8 * s) // 2, y + (h - 8 * s) // 2
    for r in range(8):
        for c in range(8):
            if (r + c) % 2:
                d.rectangle([ox + c * s, oy + r * s, ox + (c + 1) * s, oy + (r + 1) * s],
                            fill=(90, 70, 52))
    d.ellipse([ox + 2 * s + 4, oy + 1 * s + 4, ox + 3 * s - 4, oy + 2 * s - 4], fill=(25, 23, 19))
    d.ellipse([ox + 5 * s + 4, oy + 6 * s + 4, ox + 6 * s - 4, oy + 7 * s - 4], fill=(255, 253, 247),
              outline=(25, 23, 19))
    d.text((x + 8, y + 6), "1.5 - 1.5", font=font(F_SANS_B, 13), fill=(163, 29, 29))


def scene_bank(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(29, 78, 137))
    d.polygon([(x + w / 2, y + 6), (x + 16, y + h * 0.34), (x + w - 16, y + h * 0.34)],
              fill=(232, 184, 64))
    for i in range(4):
        cx = x + 24 + i * (w - 48) / 3
        d.rectangle([cx - 7, y + h * 0.38, cx + 7, y + h - 8], fill=(240, 240, 240))
    d.rectangle([x + 12, y + h - 8, x + w - 12, y + h - 3], fill=(240, 240, 240))
    if h > 80:
        d.text((x + 8, y + h - 30), "3.25%", font=font(F_SANS_B, 12), fill=(255, 255, 255))


def scene_nuke(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(52, 52, 52))
    cx, cy, r = x + w / 2, y + h / 2 + 4, min(w, h) // 2 - 12
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(242, 178, 58))
    for a in (90, 210, 330):
        import math
        x1 = cx + r * 0.28 * math.cos(math.radians(a))
        y1 = cy + r * 0.28 * math.sin(math.radians(a))
        x2 = cx + (r - 4) * math.cos(math.radians(a + 55))
        y2 = cy + (r - 4) * math.sin(math.radians(a + 55))
        x3 = cx + (r - 4) * math.cos(math.radians(a - 55))
        y3 = cy + (r - 4) * math.sin(math.radians(a - 55))
        d.polygon([(x1, y1), (x2, y2), (x3, y3)], fill=(52, 52, 52))
    d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=(52, 52, 52))


def scene_kyiv(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(40, 48, 66))
    for i, bx in enumerate([10, 62, 118, 160]):
        bh = h * [0.85, 0.98, 0.8, 0.6][i]
        d.rectangle([x + bx, y + h - bh, x + bx + 34, y + h], fill=(20, 24, 34))
        wy = y + h - bh + 8
        while wy < y + h - 8:
            d.rectangle([x + bx + 6, wy, x + bx + 12, wy + 6], fill=(242, 178, 58))
            wy += 12
    d.line([x + w - 30, y + 8, x + w - 8, y + 30], fill=(232, 90, 60), width=4)
    d.ellipse([x + w - 34, y + 4, x + w - 4, y + 34], outline=(232, 90, 60), width=3)


def scene_gaza(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(104, 74, 52))
    d.rectangle([x, y + h * 0.62, x + w, y + h], fill=(58, 44, 34))
    for i, bx in enumerate([14, 58, 104, 148]):
        bh = h * [0.5, 0.68, 0.58, 0.42][i]
        d.rectangle([x + bx, y + h - bh, x + bx + 30, y + h],
                    fill=(30, 26, 22))
    d.polygon([(x + 30, y + 6), (x + 52, y + 34), (x + 12, y + 34)], fill=(242, 178, 58))
    d.polygon([(x + 120, y + 4), (x + 146, y + 34), (x + 100, y + 34)], fill=(214, 120, 60))


def scene_katz(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(120, 32, 32))
    d.polygon([(x + w / 2, y + 8), (x + w - 20, y + h - 12), (x + 20, y + h - 12)],
              outline=(255, 255, 255), width=4)
    d.text((x + w / 2 - 6, y + h / 2 - 2), "!", font=font(F_SANS_B, 22), fill=(255, 255, 255))
    d.text((x + 8, y + 6), "1,000,000", font=font(F_SANS_B, 12), fill=(255, 255, 255))


def scene_sanctions(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(29, 78, 137))
    d.rectangle([x + 18, y + 14, x + w - 18, y + h - 14], outline=(255, 255, 255), width=3)
    d.text((x + 26, y + h / 2 - 12), "NO ENTRY", font=font(F_SANS_B, 13), fill=(255, 255, 255))
    d.line([x + 18, y + 14, x + w - 18, y + h - 14], fill=(232, 90, 60), width=4)


def scene_oil(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(24, 52, 66))
    d.rectangle([x, y + h * 0.6, x + w, y + h], fill=(12, 32, 44))
    d.polygon([(x + w * 0.3, y + h * 0.6), (x + w * 0.42, y + 10),
               (x + w * 0.54, y + h * 0.6)], fill=(200, 200, 200))
    d.ellipse([x + w * 0.66, y + 14, x + w * 0.66 + 34, y + 48], fill=(242, 178, 58))
    d.polygon([(x + w * 0.66 + 6, y + 48), (x + w * 0.66 + 28, y + 48),
               (x + w * 0.66 + 17, y + 66)], fill=(232, 90, 60))
    d.text((x + 8, y + h - 20), "$96.57", font=font(F_SANS_B, 12), fill=(255, 255, 255))


def scene_ebola(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(96, 30, 30))
    for (cx, cy, r) in [(0.3, 0.4, 13), (0.65, 0.35, 10), (0.5, 0.68, 14), (0.8, 0.7, 9)]:
        px, py = x + w * cx, y + h * cy
        d.ellipse([px - r, py - r, px + r, py + r], fill=(214, 90, 90),
                  outline=(255, 200, 200), width=2)
        for k in range(6):
            import math
            a = k * 60
            d.line([px + r * math.cos(math.radians(a)), py + r * math.sin(math.radians(a)),
                    px + (r + 5) * math.cos(math.radians(a)),
                    py + (r + 5) * math.sin(math.radians(a))], fill=(255, 200, 200), width=2)
    d.text((x + 8, y + h - 20), "12,021", font=font(F_SANS_B, 12), fill=(255, 255, 255))


def scene_migration(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 228, 216))
    d.line([x + 12, y + h - 18, x + w - 30, y + h - 18], fill=(29, 78, 137), width=3)
    d.polygon([(x + w - 30, y + h - 26), (x + w - 12, y + h - 18), (x + w - 30, y + h - 10)],
              fill=(29, 78, 137))
    d.line([x + 12, y + h - 40, x + w - 70, y + h - 40], fill=(163, 29, 29), width=3)
    d.polygon([(x + w - 70, y + h - 48), (x + w - 52, y + h - 40), (x + w - 70, y + h - 32)],
              fill=(163, 29, 29))
    d.text((x + 8, y + 6), "77,000", font=font(F_SANS_B, 13), fill=(25, 23, 19))


def scene_refinery(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(66, 52, 40))
    d.rectangle([x, y + h * 0.55, x + w, y + h], fill=(40, 32, 24))
    for i, bx in enumerate([16, 66, 116]):
        d.rectangle([x + bx, y + 8, x + bx + 10, y + h * 0.55], fill=(200, 200, 200))
    d.ellipse([x + w * 0.6, y + 8, x + w * 0.6 + 30, y + 38], fill=(242, 120, 40))
    d.polygon([(x + w * 0.6 + 4, y + 38), (x + w * 0.6 + 26, y + 38),
               (x + w * 0.6 + 15, y + 56)], fill=(232, 90, 60))


SCENES = {"parade": scene_parade, "candles": scene_candles, "chess": scene_chess,
          "bank": scene_bank, "nuke": scene_nuke, "kyiv": scene_kyiv,
          "gaza": scene_gaza, "katz": scene_katz, "sanctions": scene_sanctions,
          "oil": scene_oil, "ebola": scene_ebola, "migration": scene_migration,
          "refinery": scene_refinery}

# Rough continent outlines (lon, lat) for the stylised pin map.
CONTINENTS = [
    [(-168, 66), (-140, 70), (-120, 71), (-95, 69), (-80, 73), (-60, 62), (-55, 47),
     (-70, 42), (-75, 35), (-80, 26), (-90, 21), (-97, 16), (-105, 20), (-117, 33),
     (-125, 40), (-125, 49), (-140, 60), (-158, 58), (-168, 66)],
    [(-80, 9), (-60, 8), (-52, 5), (-60, -8), (-70, -18), (-70, -30), (-73, -40),
     (-70, -52), (-60, -35), (-48, -28), (-40, -20), (-35, -8), (-45, -3), (-60, 0),
     (-75, 5), (-80, 9)],
    [(-18, 36), (-10, 37), (-9, 43), (-2, 48), (0, 51), (5, 53), (8, 57), (12, 56),
     (18, 56), (21, 60), (28, 71), (40, 68), (45, 60), (40, 47), (30, 46), (23, 40),
     (19, 42), (12, 44), (3, 43), (-2, 37), (-10, 36), (-18, 36)],
    [(-6, 35), (10, 37), (20, 32), (32, 31), (35, 28), (43, 12), (48, 15), (51, 24),
     (57, 26), (60, 25), (66, 25), (72, 20), (80, 7), (90, 22), (97, 16), (100, 6),
     (104, 2), (108, 11), (110, 20), (120, 25), (122, 32), (127, 40), (135, 43),
     (142, 50), (158, 52), (162, 60), (178, 65), (170, 66), (158, 70), (140, 72),
     (110, 74), (80, 73), (60, 69), (45, 68), (30, 70), (20, 71), (5, 60), (-5, 58),
     (-10, 55), (-6, 35)],
    [(113, -22), (129, -15), (142, -11), (150, -23), (153, -27), (150, -37), (140, -38),
     (129, -32), (118, -35), (114, -30), (113, -22)],
]


# ---------------------------------------------------------------- layout
def meta_line(d, x, y, source, label, utc, region, width, size=10, show_region=True):
    f = font(F_SANS_B, size)
    d.text((x, y), source + "  ", font=f, fill=MUTED)
    w1 = f.getlength(source + "  ")
    d.text((x + w1, y), label, font=f, fill=label_color(label))
    w2 = w1 + f.getlength(label)
    tail = "  " + utc + " UTC" + ("  " + region if show_region else "")
    d.text((x + w2, y), tail, font=f, fill=MUTED)


def render():
    all_stories = list(STORIES) + [(n, h, dk, r, f, s, l, u, None, None, None)
                                   for (n, h, dk, r, f, s, l, u) in LISTED]
    assert len(all_stories) == 36, len(all_stories)
    counts = Counter(s[3] for s in all_stories)
    assert len(counts) == 11, counts
    n_fields = len(set(s[4] for s in all_stories))
    n_sources = len(set(s[5] for s in all_stories))

    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead
    d.rectangle([0, 0, W, 86], fill=(25, 23, 19))
    d.text((10, 10), "THE WORLD IN ONE DAY", font=font(F_SERIF_B, 32), fill=(246, 241, 230))
    d.text((10, 56), "THURSDAY 26 NOVEMBER 2026", font=font(F_SANS_B, 19), fill=(242, 178, 58))
    right = "%d STORIES  \u00b7  %d REGIONS  \u00b7  %d FIELDS  \u00b7  %d SOURCES" % (
        36, len(counts), n_fields, n_sources)
    d.text((W - 10 - font(F_SANS_B, 15).getlength(right), 14), right,
           font=font(F_SANS_B, 15), fill=(246, 241, 230))
    d.text((W - 10 - font(F_SANS, 13).getlength("Every story first reported on this day, in UTC"),
            40), "Every story first reported on this day, in UTC",
           font=font(F_SANS, 13), fill=(200, 192, 172))
    d.text((W - 10 - font(F_SANS, 13).getlength("Drawn front page  \u00b7  No photographs"), 62),
           "Drawn front page  \u00b7  No photographs", font=font(F_SANS, 13), fill=(200, 192, 172))
    d.line([0, 88, W, 88], fill=RED, width=3)

    # ---- 3 big leads
    lead_w, lead_h, gap = 326, 222, 10
    for i, s in enumerate(STORIES[:3]):
        n, head, deck, region, field, source, label, utc, lat, lon, scene = s
        x = 8 + i * (lead_w + gap)
        y = 96
        d.rectangle([x, y, x + lead_w, y + lead_h], fill=PANEL_BG, outline=CARD_LINE)
        d.rectangle([x, y, x + lead_w, y + 18], fill=RED)
        d.text((x + 8, y + 2), "LEAD %d  \u00b7  %s  \u00b7  %s" % (n, region, field),
               font=font(F_SANS_B, 11), fill=(255, 255, 255))
        SCENES[scene](d, x + 1, y + 19, lead_w - 2, 112)
        ty = y + 136
        ty = fit_text(d, head, font(F_SANS_B, 16), lead_w - 16, 2, x + 8, ty, INK, 18)
        ty = fit_text(d, deck, font(F_SANS, 12), lead_w - 16, 2, x + 8, ty + 2, MUTED, 14)
        meta_line(d, x + 8, y + lead_h - 16, source, label, utc, region, lead_w - 16, 10)

    # ---- panels 4-13: 2 rows x 5
    pw, ph, pgap = 195, 141, 8
    for j, s in enumerate(STORIES[3:]):
        n, head, deck, region, field, source, label, utc, lat, lon, scene = s
        row, col = divmod(j, 5)
        x = 8 + col * (pw + pgap)
        y = 326 + row * (ph + 8)
        d.rectangle([x, y, x + pw, y + ph], fill=PANEL_BG, outline=CARD_LINE)
        d.rectangle([x, y, x + 22, y + 16], fill=INK)
        d.text((x + 6, y + 2), str(n), font=font(F_SANS_B, 11), fill=(255, 255, 255))
        d.text((x + 26, y + 2), region, font=font(F_SANS_B, 10), fill=MUTED)
        SCENES[scene](d, x + 1, y + 17, pw - 2, 50)
        ty = y + 70
        ty = fit_text(d, head, font(F_SANS_B, 12), pw - 12, 2, x + 6, ty, INK, 13)
        ty = fit_text(d, deck, font(F_SANS, 10), pw - 12, 2, x + 6, ty + 1, MUTED, 11)
        meta_line(d, x + 6, y + ph - 13, source, label, utc, region, pw - 12, 9,
                  show_region=False)

    # ---- list 14-36
    ly = 622
    d.text((8, ly), "THE REST OF THE DAY", font=font(F_SANS_B, 13), fill=INK)
    d.text((8, ly + 16), "23 more stories, each with source, label and first-wire UTC time",
           font=font(F_SANS, 11), fill=MUTED)
    d.line([8, ly + 34, W - 8, ly + 34], fill=CARD_LINE, width=1)
    col_w = 500
    for k, s in enumerate(LISTED):
        n, head, deck, region, field, source, label, utc = s
        col = 0 if k < 12 else 1
        row = k if k < 12 else k - 12
        x = 8 + col * (col_w + 8)
        y = ly + 36 + row * 17
        f_b = font(F_SANS_B, 11)
        f_r = font(F_SANS, 11)
        num = "%d. " % n
        d.text((x, y), num, font=f_b, fill=RED)
        x1 = x + f_b.getlength(num)
        # single line: headline bold + meta; must fit col_w
        tail = "  (" + source + " \u00b7 " + label + " \u00b7 " + utc + " UTC)"
        if f_b.getlength(head) + f_r.getlength(tail) > col_w - f_b.getlength(num):
            raise ValueError("list row too long: %d %s" % (n, head))
        d.text((x1, y), head, font=f_b, fill=INK)
        d.text((x1 + f_b.getlength(head), y), tail, font=f_r, fill=MUTED)

    # ---- bottom band: map | timeline | date check
    by = 866
    d.line([0, by - 4, W, by - 4], fill=RULE, width=2)

    # map
    mx, mw = 8, 300
    d.text((mx, by), "WHERE IT HAPPENED \u2014 PINS 1\u201313", font=font(F_SANS_B, 11), fill=INK)
    map_x, map_y, map_w, map_h = mx, by + 18, mw, 108
    d.rectangle([map_x, map_y, map_x + map_w, map_y + map_h], fill=(214, 226, 232),
                outline=CARD_LINE)
    for poly in CONTINENTS:
        pts = [(map_x + (lon + 180) / 360 * map_w,
                map_y + (90 - lat) / 180 * map_h) for lon, lat in poly]
        d.polygon(pts, fill=(150, 164, 138), outline=(90, 100, 80))
    pin_off = {7: (-4, -6), 8: (5, 5), 9: (-5, -4), 12: (6, 4)}
    for s in STORIES:
        n, lat, lon = s[0], s[8], s[9]
        px = map_x + (lon + 180) / 360 * map_w
        py = map_y + (90 - lat) / 180 * map_h
        dx, dy = pin_off.get(n, (0, 0))
        px, py = px + dx, py + dy
        d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=RED, outline=(255, 255, 255), width=1)
        d.text((px - 3, py - 6), str(n) if n < 10 else str(n),
               font=font(F_SANS_B, 8), fill=(255, 255, 255))

    # timeline
    tx, tw = 320, 330
    d.text((tx, by), "THE DAY IN UTC \u2014 FIRST WIRE TIMES", font=font(F_SANS_B, 11), fill=INK)
    tl_x, tl_y, tl_w = tx, by + 62, tw
    d.line([tl_x, tl_y, tl_x + tl_w, tl_y], fill=INK, width=2)
    for h in range(0, 25, 3):
        px = tl_x + h / 24 * tl_w
        d.line([px, tl_y - 5, px, tl_y + 5], fill=INK, width=2)
        d.text((px - 8, tl_y + 8), "%02d" % h, font=font(F_SANS, 10), fill=MUTED)
    for s in STORIES:
        hh, mm = int(s[7][:2]), int(s[7][3:])
        px = tl_x + (hh + mm / 60) / 24 * tl_w
        above = s[0] % 2 == 1
        d.line([px, tl_y, px, tl_y - 18 if above else tl_y + 18], fill=RED, width=1)
        d.ellipse([px - 4, tl_y - 4, px + 4, tl_y + 4], fill=RED)
        d.text((px - 4, tl_y - 30 if above else tl_y + 20), str(s[0]),
               font=font(F_SANS_B, 9), fill=RED)
    d.text((tx, by + 18), "13 lead and panel stories, numbered as on the page",
           font=font(F_SANS, 10), fill=MUTED)

    # date check
    dx, dw = 662, 354
    d.rectangle([dx, by, dx + dw, by + 126], fill=(255, 253, 247), outline=RED, width=2)
    d.text((dx + 8, by + 4), "DATE CHECK \u2014 FIRST REPORTED EARLIER", font=font(F_SANS_B, 11),
           fill=RED)
    d.text((dx + 8, by + 20), "These are NOT 26 Nov news. Left out of the headlines above.",
           font=font(F_SANS, 10), fill=MUTED)
    yy = by + 38
    for name, day in DATE_CHECK:
        d.text((dx + 8, yy), "\u2717  " + name, font=font(F_SANS, 10), fill=INK)
        d.text((dx + dw - 8 - font(F_SANS_B, 10).getlength(day), yy), day,
               font=font(F_SANS_B, 10), fill=RED)
        yy += 14

    # region bar + ticker
    d.text((8, by + 132), "REGIONS:  " + "  \u00b7  ".join(
        "%s %d" % (r, counts[r]) for r in REGIONS if counts[r]),
        font=font(F_SANS_B, 10), fill=INK)
    d.rectangle([0, 1010, W, H], fill=(25, 23, 19))
    d.text((8, 1013), "MARKETS:  BRENT $96.57 +$1.96  \u00b7  BOK 3.25%  \u00b7  "
                      "UK NET MIGRATION 77,000  \u00b7  EBOLA CASES 12,021  \u00b7  "
                      "POWER OUTAGES ~1M",
           font=font(F_SANS, 10), fill=(246, 241, 230))

    img.save(OUT, "PNG", optimize=True)
    import os
    size = os.path.getsize(OUT)
    print("saved %s %dx%d %d bytes; regions=%d fields=%d sources=%d" % (
        OUT, W, H, size, len(counts), n_fields, n_sources))
    assert size <= 1048576, "over 1 MiB"
    return size


if __name__ == "__main__":
    render()
