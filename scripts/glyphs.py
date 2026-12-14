"""Siluet asli untuk semua ikon Aetherfall (tanpa emoji, hanya Pillow).

Koordinat memakai kanvas 100x100. Fungsi render() menghasilkan mask alpha:
putih = terlihat, bentuk dengan v=0 = lubang/potongan.
"""

from __future__ import annotations

import math

from PIL import Image, ImageDraw

S = 4  # supersampling


class Pen:
    def __init__(self) -> None:
        self.mask = Image.new("L", (100 * S, 100 * S), 0)
        self.d = ImageDraw.Draw(self.mask)

    def poly(self, pts, v=255):
        self.d.polygon([(x * S, y * S) for x, y in pts], fill=v)

    def circle(self, cx, cy, r, v=255):
        self.d.ellipse([(cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S], fill=v)

    def oval(self, x0, y0, x1, y1, v=255):
        self.d.ellipse([x0 * S, y0 * S, x1 * S, y1 * S], fill=v)

    def rect(self, x0, y0, x1, y1, r=0, v=255):
        self.d.rounded_rectangle([x0 * S, y0 * S, x1 * S, y1 * S], radius=r * S, fill=v)

    def line(self, pts, w, v=255):
        self.d.line([(x * S, y * S) for x, y in pts], fill=v, width=int(w * S), joint="curve")
        for x, y in (pts[0], pts[-1]):
            self.circle(x, y, w / 2, v)

    def arc(self, cx, cy, r, a0, a1, w, v=255):
        steps = 40
        pts = []
        for i in range(steps + 1):
            a = math.radians(a0 + (a1 - a0) * i / steps)
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
        self.line(pts, w, v)

    def star(self, cx, cy, r, inner, n=4, v=255, rot=-90):
        pts = []
        for i in range(n * 2):
            a = math.radians(rot + i * 180 / n)
            rad = r if i % 2 == 0 else inner
            pts.append((cx + rad * math.cos(a), cy + rad * math.sin(a)))
        self.poly(pts, v)


def mirror(pts):
    return [(100 - x, y) for x, y in pts]


def sword(p: Pen, tip, hilt, w=9):
    """Pedang dari ujung bilah ke pangkal gagang."""
    (tx, ty), (hx, hy) = tip, hilt
    length = math.hypot(hx - tx, hy - ty)
    ux, uy = (hx - tx) / length, (hy - ty) / length
    nx, ny = -uy, ux

    def at(dist, side=0.0):
        return (tx + ux * dist + nx * side, ty + uy * dist + ny * side)

    guard = length * 0.7
    p.poly([at(0), at(w * 1.3, w / 2), at(guard, w / 2), at(guard, -w / 2), at(w * 1.3, -w / 2)])
    p.line([at(guard, w * 1.35), at(guard, -w * 1.35)], w * 0.65)
    p.line([at(guard), at(length - 4)], w * 0.65)
    p.circle(*at(length - 2), w * 0.6)


def shield(p: Pen):
    p.poly([(50, 8), (84, 19), (81, 56), (68, 78), (50, 93), (32, 78), (19, 56), (16, 19)])


def rune(p: Pen, cx, cy, h, w, v):
    p.line([(cx, cy - h), (cx, cy + h)], w, v)
    p.line([(cx - h * 0.6, cy - h * 0.45), (cx, cy), (cx + h * 0.6, cy - h * 0.45)], w, v)


def bow(p: Pen):
    p.arc(20, 50, 46, -62, 62, 7)
    p.line([(41.6, 9.4), (41.6, 90.6)], 2.5)


def arrow(p: Pen, x0, x1, y):
    p.line([(x0, y), (x1 - 8, y)], 5)
    p.poly([(x1, y), (x1 - 14, y - 9), (x1 - 14, y + 9)])


# ---------------------------------------------------------------- peradaban
def sylvaneth(p):
    p.poly([(50, 6), (68, 20), (79, 40), (78, 57), (68, 71), (52, 79), (32, 71), (22, 57),
            (21, 40), (32, 20)])
    p.line([(50, 22), (50, 80)], 3.5, 0)
    for y in (38, 52, 66):
        p.line([(50, y), (34, y - 12)], 3, 0)
        p.line([(50, y), (66, y - 12)], 3, 0)
    p.line([(50, 76), (50, 93)], 6)


def khazadrun(p):
    p.poly([(5, 86), (32, 34), (41, 46), (56, 14), (95, 86)])
    p.rect(39, 60, 61, 90, 0, 0)
    p.circle(50, 61, 11, 0)
    p.poly([(56, 28), (64, 40), (56, 50), (48, 40)], 0)
    p.line([(50, 64), (50, 86)], 3)


def vashkar(p):
    horn = [(30, 34), (10, 30), (6, 8), (16, 20), (36, 22)]
    p.poly(horn)
    p.poly(mirror(horn))
    p.oval(24, 17, 76, 68)
    p.rect(34, 55, 66, 80, 6)
    for dx in (-13, 13):
        p.poly([(50 + dx - 10, 38), (50 + dx + 10, 38), (50 + dx + (6 if dx < 0 else -6), 54),
                (50 + dx - (6 if dx > 0 else -6), 52)], 0)
    p.poly([(50, 55), (45, 66), (55, 66)], 0)
    for x in (43, 50, 57):
        p.line([(x, 73), (x, 82)], 2.5, 0)
    tusk = [(34, 72), (24, 66), (24, 92), (38, 78)]
    p.poly(tusk)
    p.poly(mirror(tusk))


def infernal(p):
    horn = [(34, 34), (15, 27), (12, 5), (25, 18), (44, 24)]
    p.poly(horn)
    p.poly(mirror(horn))
    p.poly([(26, 28), (50, 21), (74, 28), (70, 62), (50, 93), (30, 62)])
    eye = [(32, 42), (46, 49), (44, 55), (34, 53)]
    p.poly(eye, 0)
    p.poly(mirror(eye), 0)
    p.line([(40, 68), (50, 74), (60, 68)], 4, 0)


def principality(p):
    p.circle(50, 42, 31)
    p.star(50, 42, 23, 7, 4, 0)
    p.poly([(31, 70), (69, 70), (76, 82), (24, 82)])
    p.rect(20, 83, 80, 92, 3)


# ---------------------------------------------------------------- teknologi
def studi_arkanum(p):
    page = [(8, 46), (28, 41), (48, 50), (48, 89), (28, 80), (8, 84)]
    p.poly(page)
    p.poly(mirror(page))
    for y in (55, 65):
        p.line([(16, y - 1), (40, y + 5)], 3, 0)
        p.line([(84, y - 1), (60, y + 5)], 3, 0)
    p.star(50, 22, 19, 5)
    p.star(78, 27, 8, 2.5)
    p.star(23, 24, 6, 2)


def tempa_rune(p):
    p.poly([(12, 46), (88, 46), (88, 58), (66, 62), (63, 72), (74, 80), (74, 90), (26, 90),
            (26, 80), (37, 72), (34, 60), (22, 56)])
    p.poly([(50, 4), (68, 22), (50, 40), (32, 22)])
    rune(p, 50, 22, 10, 3.5, 0)


def jalinan_elemen_tech(p):
    for cx, cy in ((50, 32), (32, 63), (68, 63)):
        p.arc(cx, cy, 22, 0, 360, 7)
    p.star(50, 53, 10, 3)


def perjanjian_roh(p):
    p.circle(50, 38, 29)
    p.poly([(21, 38), (79, 38), (81, 90), (70, 80), (60, 92), (50, 81), (40, 92), (30, 80), (19, 90)])
    p.oval(34, 31, 45, 49, 0)
    p.oval(55, 31, 66, 49, 0)
    p.oval(44, 54, 56, 66, 0)


def ilmu_pedang(p):
    sword(p, (50, 4), (50, 96), 13)
    for side in (1, -1):
        for y, x in ((28, 27), (44, 22), (60, 25)):
            cx = 50 - side * (50 - x)
            p.poly([(cx, y - 11), (cx + 5, y), (cx, y + 8), (cx - 5, y)])


def lore_naga(p):
    p.poly([(5, 50), (22, 31), (50, 22), (78, 31), (95, 50), (78, 69), (50, 78), (22, 69)])
    p.circle(50, 50, 22, 0)
    p.circle(50, 50, 17)
    p.poly([(50, 33), (56, 50), (50, 67), (44, 50)], 0)
    for x, h in ((24, 13), (50, 7), (76, 13)):
        p.poly([(x - 9, h + 10), (x, h - 3), (x + 9, h + 10)])
        p.poly([(x - 9, 90 - h), (x, 103 - h), (x + 9, 90 - h)])


def sihir_tinggi(p):
    p.arc(50, 50, 31, 0, 360, 5)
    p.star(50, 50, 30, 8, 4, rot=-45)
    p.star(50, 50, 46, 10, 4)
    p.circle(50, 50, 6, 0)


def panggilan_iblis(p):
    horn = [(28, 38), (12, 22), (16, 4), (24, 18), (44, 25)]
    p.poly(horn)
    p.poly(mirror(horn))
    p.circle(50, 58, 35)
    p.circle(50, 58, 27, 0)
    pts = [(50 + 24 * math.cos(math.radians(90 + i * 144)), 58 + 24 * math.sin(math.radians(90 + i * 144)))
           for i in range(6)]
    p.line(pts, 4)


# ---------------------------------------------------------------- unit
def penyihir_magang(p):
    p.poly([(27, 72), (45, 30), (60, 10), (82, 20), (65, 25), (75, 72)])
    p.oval(9, 65, 91, 88)
    p.line([(28, 67), (74, 67)], 4, 0)
    p.star(51, 47, 11, 4, 5, 0)


def penyihir_tempur(p):
    p.line([(16, 90), (57, 47)], 9)
    p.circle(67, 34, 17)
    p.poly([(52, 28), (58, 4), (66, 18), (78, 3), (78, 20), (97, 14), (84, 33), (95, 44), (78, 44)])
    p.circle(67, 36, 8, 0)
    p.circle(68, 37, 4)


def penyihir_agung(p):
    p.line([(50, 46), (50, 94)], 8)
    p.circle(50, 30, 25)
    p.circle(50, 20, 22, 0)
    p.star(50, 21, 16, 4.5)
    p.line([(37, 58), (63, 58)], 6)
    p.star(17, 64, 9, 3)
    p.star(83, 64, 9, 3)


def pendekar_pedang(p):
    sword(p, (12, 10), (86, 90), 10)
    sword(p, (88, 10), (14, 90), 10)


def ranger_hutan(p):
    bow(p)
    arrow(p, 12, 94, 50)
    p.poly([(12, 50), (4, 39), (17, 39), (26, 50), (17, 61), (4, 61)])


def penempa_rune(p):
    p.line([(20, 90), (58, 50)], 10)
    p.poly([(40, 26), (60, 7), (93, 40), (74, 60)])
    p.line([(58, 34), (76, 33)], 4, 0)
    p.line([(67, 24), (68, 45)], 4, 0)


def ksatria_iblis(p):
    horn = [(28, 38), (8, 30), (10, 6), (19, 21), (34, 25)]
    p.poly(horn)
    p.poly(mirror(horn))
    p.poly([(26, 36), (32, 20), (50, 13), (68, 20), (74, 36), (72, 78), (50, 92), (28, 78)])
    p.poly([(31, 41), (69, 41), (66, 51), (54, 51), (54, 75), (46, 75), (46, 51), (34, 51)], 0)


def naga_muda(p):
    p.poly([(30, 92), (34, 68), (27, 52), (32, 32), (46, 22), (43, 6), (58, 20), (70, 10), (66, 27),
            (82, 36), (95, 48), (92, 58), (70, 57), (86, 65), (78, 71), (62, 68), (66, 92)])
    p.circle(55, 37, 5, 0)
    p.circle(87, 49, 2.5, 0)
    for y in (48, 62, 76):
        p.poly([(31, y), (13, y + 4), (32, y + 12)])


def naga_purba(p):
    wing = [(46, 46), (30, 18), (4, 10), (12, 34), (6, 52), (20, 48), (18, 64), (32, 56), (36, 68), (46, 60)]
    p.poly(wing)
    p.poly(mirror(wing))
    p.poly([(44, 30), (56, 30), (60, 66), (50, 80), (40, 66)])
    p.poly([(38, 14), (50, 20), (62, 14), (59, 30), (50, 40), (41, 30)])
    p.circle(45.5, 27, 2.2, 0)
    p.circle(54.5, 27, 2.2, 0)
    p.line([(50, 76), (52, 88), (66, 92), (74, 84)], 6)
    p.poly([(70, 86), (82, 72), (80, 90)])


def pemanah_sylvaneth(p):
    bow(p)
    for y in (33, 50, 67):
        arrow(p, 26, 90, y)
    p.poly([(4, 50), (16, 36), (30, 34), (28, 48), (14, 56)])
    p.line([(8, 54), (27, 37)], 2, 0)


def penjaga_khazad(p):
    p.rect(20, 8, 80, 82, 8)
    p.poly([(20, 70), (80, 70), (50, 95)])
    p.rect(27, 15, 73, 72, 4, 0)
    p.rect(32, 20, 68, 68, 3)
    rune(p, 50, 44, 18, 6, 0)


def prajurit_gerombolan(p):
    p.line([(50, 12), (50, 93)], 9)
    blade = [(46, 22), (32, 20), (17, 9), (8, 34), (17, 59), (32, 48), (46, 46)]
    p.poly(blade)
    p.poly(mirror(blade))
    p.poly([(43, 14), (50, 2), (57, 14)])
    p.line([(43, 72), (57, 78)], 4)
    p.line([(43, 82), (57, 88)], 4)


def legiuner_infernal(p):
    p.line([(50, 38), (50, 95)], 9)
    p.line([(23, 22), (25, 42), (38, 52), (62, 52), (75, 42), (77, 22)], 8)
    p.line([(50, 18), (50, 52)], 8)
    for x, y in ((23, 24), (50, 16), (77, 24)):
        p.poly([(x, y - 14), (x + 10, y + 4), (x - 10, y + 4)])


def arkanis_kerajaan(p):
    p.poly([(18, 44), (12, 12), (33, 28), (50, 5), (67, 28), (88, 12), (82, 44)])
    p.rect(18, 47, 82, 55, 2)
    p.circle(50, 76, 18)
    p.star(50, 76, 13, 4, 4, 0)


# ---------------------------------------------------------------- bangunan
def perpustakaan(p):
    p.poly([(8, 24), (50, 5), (92, 24)])
    p.rect(10, 26, 90, 92, 2)
    for top in (32, 61):
        p.rect(16, top, 84, top + 24, 0, 0)
        x = 19
        for w, h in ((8, 22), (7, 18), (10, 23), (6, 16), (9, 21), (8, 19)):
            p.rect(x, top + 24 - h, x + w, top + 24)
            x += w + 2.6


def menara_penyihir(p):
    p.poly([(50, 3), (73, 36), (27, 36)])
    p.rect(32, 36, 68, 43)
    p.poly([(36, 43), (64, 43), (70, 92), (30, 92)])
    p.circle(50, 56, 6, 0)
    p.rect(44, 76, 56, 92, 5, 0)
    p.star(82, 16, 10, 3)
    p.star(18, 22, 7, 2)


def kuil_roh(p):
    p.poly([(50, 4), (66, 22), (80, 26), (20, 26), (34, 22)])
    p.poly([(31, 28), (69, 28), (69, 40), (31, 40)])
    p.poly([(28, 40), (72, 40), (92, 56), (8, 56)])
    p.rect(18, 58, 82, 86)
    p.rect(28, 62, 40, 86, 0, 0)
    p.rect(60, 62, 72, 86, 0, 0)
    p.circle(50, 70, 6, 0)
    p.rect(10, 87, 90, 94)


def dojo(p):
    p.poly([(5, 14), (26, 19), (74, 19), (95, 14), (92, 27), (8, 27)])
    p.rect(16, 36, 84, 44)
    p.rect(24, 24, 34, 93)
    p.rect(66, 24, 76, 93)
    p.rect(45, 27, 55, 36)


def tambang_rune(p):
    p.rect(62, 6, 76, 40)
    p.poly([(10, 92), (14, 48), (30, 30), (70, 30), (86, 48), (90, 92)])
    p.circle(50, 68, 22, 0)
    p.rect(28, 68, 72, 92, 0, 0)
    p.poly([(50, 48), (64, 70), (62, 84), (50, 90), (38, 84), (36, 70), (43, 74)])


def sarang_naga(p):
    for x0, y0 in ((14, 30), (38, 14), (62, 30)):
        p.oval(x0, y0, x0 + 24, y0 + 38)
    p.line([(38, 36), (38, 66)], 3, 0)
    p.line([(62, 36), (62, 66)], 3, 0)
    p.poly([(5, 58), (95, 58), (82, 84), (64, 92), (36, 92), (18, 84)])
    for a, b in (((12, 66), (52, 78)), ((88, 66), (46, 84)), ((24, 82), (66, 68))):
        p.line([a, b], 3, 0)


def gerbang_neraka(p):
    horn = [(26, 30), (8, 22), (8, 3), (17, 15), (36, 18)]
    p.poly(horn)
    p.poly(mirror(horn))
    p.circle(50, 46, 34)
    p.rect(16, 46, 84, 92)
    p.circle(50, 48, 21, 0)
    p.rect(29, 48, 71, 92, 0, 0)
    p.poly([(50, 36), (62, 60), (70, 54), (66, 82), (50, 90), (34, 82), (30, 54), (40, 62)])


def menara_agung(p):
    p.star(50, 12, 12, 3.5)
    p.poly([(50, 16), (64, 40), (36, 40)])
    p.rect(38, 40, 62, 92)
    for x in (10, 70):
        p.poly([(x + 10, 30), (x + 21, 50), (x - 1, 50)])
        p.rect(x + 2, 50, x + 18, 92)
        p.rect(x + 7, 57, x + 13, 66, 3, 0)
    p.rect(26, 62, 40, 92)
    p.rect(60, 62, 74, 92)
    p.rect(45, 48, 55, 60, 5, 0)
    p.rect(42, 74, 58, 92, 8, 0)
    p.rect(6, 92, 94, 96)


# ---------------------------------------------------------------- promosi
def fokus_arkanum(p):
    p.arc(50, 50, 33, 0, 360, 7)
    for a, b in (((50, 4), (50, 26)), ((50, 74), (50, 96)), ((4, 50), (26, 50)), ((74, 50), (96, 50))):
        p.line([a, b], 7)
    p.star(50, 50, 15, 5)


def jalinan_elemen_promo(p):
    for turn in (0, 120, 240):
        pts = []
        for i in range(31):
            a = math.radians(turn + i * 6)
            r = 6 + i * 1.25
            pts.append((50 + r * math.cos(a), 50 + r * math.sin(a)))
        p.line(pts, 9)
        p.circle(*pts[-1], 8)


def tebasan_baja(p):
    sword(p, (84, 14), (20, 84), 12)
    p.arc(36, 36, 30, 150, 290, 6)
    p.arc(64, 64, 30, -30, 110, 6)


def langkah_bayangan(p):
    for x, y in ((18, 40), (54, 8)):
        p.oval(x, y + 8, x + 24, y + 36)
        p.oval(x + 3, y + 38, x + 21, y + 52)
        for dx, dy, r in ((3, 4, 3.5), (10, 1, 4), (18, 3, 3.5)):
            p.circle(x + dx, y + dy + 2, r)


def penjaga_hutan(p):
    p.poly([(50, 4), (70, 32), (60, 32), (78, 56), (66, 56), (88, 80), (12, 80), (34, 56), (22, 56),
            (40, 32), (30, 32)])
    p.rect(43, 80, 57, 95)


def kulit_naga(p):
    shield(p)
    for row, y in enumerate(range(22, 84, 15)):
        for x in range(14 + (row % 2) * 9, 95, 18):
            p.arc(x, y, 9, 15, 165, 3.5, 0)


def darah_iblis(p):
    horn = [(34, 46), (18, 34), (20, 12), (29, 28), (46, 34)]
    p.poly(horn)
    p.poly(mirror(horn))
    p.poly([(50, 14), (72, 56), (28, 56)])
    p.circle(50, 66, 26)
    p.arc(50, 66, 15, 95, 170, 5, 0)


def rune_pelindung(p):
    shield(p)
    p.star(50, 46, 30, 30, 3, 0)
    rune(p, 50, 48, 17, 6, 255)


def sayap_wyrm(p):
    p.poly([(10, 88), (16, 50), (36, 20), (64, 8), (94, 10), (78, 22), (92, 40), (72, 40), (78, 62),
            (56, 56), (56, 80), (36, 68), (30, 84)])
    p.line([(14, 84), (38, 34), (80, 14)], 3, 0)
    for end in ((86, 38), (72, 58), (52, 76)):
        p.line([(38, 34), end], 3, 0)


# ---------------------------------------------------------------- sumber daya & peningkatan
def kristal_mana(p):
    p.poly([(50, 4), (66, 24), (62, 84), (38, 84), (34, 24)])
    p.poly([(10, 36), (27, 40), (38, 84), (22, 84)])
    p.poly([(90, 36), (73, 40), (62, 84), (78, 84)])
    p.poly([(12, 84), (88, 84), (78, 95), (22, 95)])
    p.line([(50, 10), (50, 80)], 3, 0)
    p.line([(36, 26), (34, 83)], 3, 0)
    p.line([(64, 26), (66, 83)], 3, 0)


def mithril(p):
    for x, y in ((8, 62), (52, 62), (30, 34)):
        p.poly([(x + 8, y), (x + 32, y), (x + 40, y + 24), (x, y + 24)])
        p.line([(x + 11, y + 6), (x + 29, y + 6)], 3, 0)
    p.star(74, 24, 15, 4)
    p.star(24, 20, 8, 2.5)


def kayu_purba(p):
    p.poly([(26, 30), (74, 30), (76, 72), (92, 92), (68, 86), (50, 94), (32, 86), (8, 92), (24, 72)])
    p.oval(26, 14, 74, 46)
    p.oval(32, 19, 68, 41, 0)
    p.oval(37, 22, 63, 38)
    p.oval(43, 26, 57, 34, 0)
    for x in (38, 50, 62):
        p.line([(x, 54), (x, 78)], 3, 0)


def bunga_bulan(p):
    for i in range(5):
        a = math.radians(-90 + i * 72)
        p.circle(50 + 22 * math.cos(a), 56 + 22 * math.sin(a), 16)
    p.circle(50, 56, 16)
    p.circle(50, 56, 12, 0)
    p.circle(50, 56, 7)
    p.circle(18, 18, 14)
    p.circle(24, 13, 13, 0)


def tambang_mana(p):
    p.line([(18, 90), (62, 38)], 8)
    p.arc(36, 58, 38, -105, 5, 9)
    p.poly([(70, 52), (86, 68), (80, 94), (60, 94), (54, 68)])
    p.line([(70, 58), (70, 90)], 3, 0)


def tambang_mithril(p):
    p.poly([(4, 90), (28, 30), (50, 8), (72, 30), (96, 90)])
    p.circle(50, 62, 22, 0)
    p.rect(28, 62, 72, 90, 0, 0)
    p.line([(34, 90), (44, 58)], 4)
    p.line([(66, 90), (56, 58)], 4)
    for y, h in ((64, 6), (75, 10), (86, 15)):
        p.line([(50 - h, y), (50 + h, y)], 3.5)


def leyline(p):
    p.poly([(38, 10), (56, 6), (66, 24), (64, 74), (36, 74), (34, 26)])
    rune(p, 50, 40, 17, 6, 0)
    for y in (78, 90):
        pts = [(6 + i * 4, y + 4 * math.sin(i * 0.8)) for i in range(23)]
        p.line(pts, 5)


def hutan_suci(p):
    p.arc(50, 22, 19, 180, 360, 5)
    p.circle(50, 38, 20)
    p.circle(31, 52, 18)
    p.circle(69, 52, 18)
    p.circle(50, 54, 20)
    p.poly([(44, 60), (56, 60), (60, 88), (76, 95), (24, 95), (40, 88)])
    p.star(50, 46, 13, 4, 4, 0)


# nama region -> fungsi gambar
GLYPHS = {
    "TechIcons/Studi Arkanum": studi_arkanum,
    "TechIcons/Tempa Rune": tempa_rune,
    "TechIcons/Jalinan Elemen": jalinan_elemen_tech,
    "TechIcons/Perjanjian Roh": perjanjian_roh,
    "TechIcons/Ilmu Pedang": ilmu_pedang,
    "TechIcons/Lore Naga": lore_naga,
    "TechIcons/Sihir Tinggi": sihir_tinggi,
    "TechIcons/Panggilan Iblis": panggilan_iblis,
    "ResourceIcons/Kristal Mana": kristal_mana,
    "ResourceIcons/Mithril": mithril,
    "ResourceIcons/Kayu Purba": kayu_purba,
    "ResourceIcons/Bunga Bulan": bunga_bulan,
    "ImprovementIcons/Tambang Mana": tambang_mana,
    "ImprovementIcons/Tambang Mithril": tambang_mithril,
    "ImprovementIcons/Leyline": leyline,
    "ImprovementIcons/Hutan Suci": hutan_suci,
    "BuildingIcons/Perpustakaan Arkanum": perpustakaan,
    "BuildingIcons/Menara Penyihir": menara_penyihir,
    "BuildingIcons/Kuil Roh": kuil_roh,
    "BuildingIcons/Dojo": dojo,
    "BuildingIcons/Tambang Rune": tambang_rune,
    "BuildingIcons/Sarang Naga": sarang_naga,
    "BuildingIcons/Gerbang Neraka": gerbang_neraka,
    "BuildingIcons/Menara Agung": menara_agung,
    "UnitIcons/Penyihir Magang": penyihir_magang,
    "UnitIcons/Penyihir Tempur": penyihir_tempur,
    "UnitIcons/Penyihir Agung": penyihir_agung,
    "UnitIcons/Pendekar Pedang": pendekar_pedang,
    "UnitIcons/Ranger Hutan": ranger_hutan,
    "UnitIcons/Penempa Rune": penempa_rune,
    "UnitIcons/Ksatria Iblis": ksatria_iblis,
    "UnitIcons/Naga Muda": naga_muda,
    "UnitIcons/Naga Purba": naga_purba,
    "UnitIcons/Pemanah Sylvaneth": pemanah_sylvaneth,
    "UnitIcons/Penjaga Khazad": penjaga_khazad,
    "UnitIcons/Prajurit Gerombolan": prajurit_gerombolan,
    "UnitIcons/Legiuner Infernal": legiuner_infernal,
    "UnitIcons/Arkanis Kerajaan": arkanis_kerajaan,
    "UnitPromotionIcons/Fokus Arkanum": fokus_arkanum,
    "UnitPromotionIcons/Jalinan Elemen": jalinan_elemen_promo,
    "UnitPromotionIcons/Tebasan Baja": tebasan_baja,
    "UnitPromotionIcons/Langkah Bayangan": langkah_bayangan,
    "UnitPromotionIcons/Penjaga Hutan": penjaga_hutan,
    "UnitPromotionIcons/Kulit Naga": kulit_naga,
    "UnitPromotionIcons/Darah Iblis": darah_iblis,
    "UnitPromotionIcons/Rune Pelindung": rune_pelindung,
    "UnitPromotionIcons/Sayap Wyrm": sayap_wyrm,
    "NationIcons/Konsorsium Sylvaneth": sylvaneth,
    "NationIcons/Benteng Khazadrun": khazadrun,
    "NationIcons/Gerombolan Vashkar": vashkar,
    "NationIcons/Dominion Infernal": infernal,
    "NationIcons/Principality Arkanum": principality,
}


def render(region: str, size: int = 100, color=(255, 255, 255)) -> Image.Image:
    """Siluet satu warna berlatar transparan."""
    pen = Pen()
    GLYPHS[region](pen)
    icon = Image.new("RGBA", (size, size), tuple(color) + (0,))
    icon.putalpha(pen.mask.resize((size, size), Image.LANCZOS))
    return icon
