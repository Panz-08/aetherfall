#!/usr/bin/env python3
"""Bangun semua ikon Aetherfall, atlas Unciv, contact sheet, dan preview.

Ikon dibuat dari emoji Noto Color Emoji yang dirangkai di atas badge
fantasy (gradien kategori + bingkai emas). Semua output deterministik:
jalankan ulang script ini kapan saja untuk regenerasi.

Pemakaian:
    python3 scripts/build_icons.py
"""

from __future__ import annotations

import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
IMAGES = ROOT / "Images"
EMOJI_FONT = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SERIF_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"

ICON_SIZE = 100
ATLAS_COLS = 18
ATLAS_ROWS = 3
ATLAS_PAD = 4
ATLAS_STEP = ICON_SIZE + 8
ATLAS_W = 2048
ATLAS_H = 512

GOLD = (216, 180, 90)
DARK = (5, 7, 15)

PALETTES = {
    "TechIcons": ((22, 34, 74), (110, 168, 255)),
    "UnitIcons": ((58, 20, 32), (255, 122, 107)),
    "BuildingIcons": ((52, 36, 16), (255, 200, 107)),
    "ResourceIcons": ((16, 52, 56), (111, 255, 216)),
    "ImprovementIcons": ((21, 53, 29), (143, 224, 122)),
    "UnitPromotionIcons": ((42, 26, 68), (199, 155, 255)),
    "NationIcons": ((58, 42, 16), (255, 215, 107)),
}

# region name -> emoji
ICONS: dict[str, str] = {
    # Technologies
    "TechIcons/Studi Arkanum": "📖",
    "TechIcons/Tempa Rune": "⚒️",
    "TechIcons/Jalinan Elemen": "🌪️",
    "TechIcons/Perjanjian Roh": "👻",
    "TechIcons/Ilmu Pedang": "🗡️",
    "TechIcons/Lore Naga": "🐉",
    "TechIcons/Sihir Tinggi": "🌟",
    "TechIcons/Panggilan Iblis": "😈",
    # Resources
    "ResourceIcons/Kristal Mana": "💎",
    "ResourceIcons/Mithril": "💠",
    "ResourceIcons/Kayu Purba": "🪵",
    "ResourceIcons/Bunga Bulan": "🌸",
    # Tile improvements
    "ImprovementIcons/Tambang Mana": "⛏️",
    "ImprovementIcons/Tambang Mithril": "⛰️",
    "ImprovementIcons/Leyline": "🌀",
    "ImprovementIcons/Hutan Suci": "🌳",
    # Buildings
    "BuildingIcons/Perpustakaan Arkanum": "📚",
    "BuildingIcons/Menara Penyihir": "🗼",
    "BuildingIcons/Kuil Roh": "⛩️",
    "BuildingIcons/Dojo": "🥋",
    "BuildingIcons/Tambang Rune": "⚒️",
    "BuildingIcons/Sarang Naga": "🪺",
    "BuildingIcons/Gerbang Neraka": "🚪",
    "BuildingIcons/Menara Agung": "🏰",
    # Units
    "UnitIcons/Penyihir Magang": "🧙",
    "UnitIcons/Penyihir Tempur": "🧙‍♂️",
    "UnitIcons/Penyihir Agung": "🧙‍♀️",
    "UnitIcons/Pendekar Pedang": "⚔️",
    "UnitIcons/Ranger Hutan": "🏹",
    "UnitIcons/Penempa Rune": "🧔",
    "UnitIcons/Ksatria Iblis": "🐎",
    "UnitIcons/Naga Muda": "🐲",
    "UnitIcons/Naga Purba": "🐉",
    "UnitIcons/Pemanah Sylvaneth": "🧝",
    "UnitIcons/Penjaga Khazad": "🛡️",
    "UnitIcons/Prajurit Gerombolan": "🪓",
    "UnitIcons/Legiuner Infernal": "😈",
    "UnitIcons/Arkanis Kerajaan": "🔮",
    # Promotions
    "UnitPromotionIcons/Fokus Arkanum": "🎯",
    "UnitPromotionIcons/Jalinan Elemen": "🌪️",
    "UnitPromotionIcons/Tebasan Baja": "⚔️",
    "UnitPromotionIcons/Langkah Bayangan": "👣",
    "UnitPromotionIcons/Penjaga Hutan": "🌲",
    "UnitPromotionIcons/Kulit Naga": "🐲",
    "UnitPromotionIcons/Darah Iblis": "🩸",
    "UnitPromotionIcons/Rune Pelindung": "🛡️",
    "UnitPromotionIcons/Sayap Wyrm": "🪽",
    # Nations
    "NationIcons/Konsorsium Sylvaneth": "🧝",
    "NationIcons/Benteng Khazadrun": "🛡️",
    "NationIcons/Gerombolan Vashkar": "👹",
    "NationIcons/Dominion Infernal": "😈",
    "NationIcons/Principality Arkanum": "🔮",
}

# urutan tampil di contact sheet
CATEGORY_LABELS = [
    ("NationIcons", "Peradaban"),
    ("TechIcons", "Teknologi"),
    ("UnitIcons", "Unit"),
    ("BuildingIcons", "Bangunan & Keajaiban"),
    ("UnitPromotionIcons", "Promosi"),
    ("ResourceIcons", "Sumber Daya"),
    ("ImprovementIcons", "Peningkatan Tile"),
]


def mix(c1: tuple[int, int, int], c2: tuple[int, int, int], t: float) -> tuple[int, int, int]:
    return tuple(int(c1[i] * (1 - t) + c2[i] * t) for i in range(3))  # type: ignore[return-value]


def dark(c, t):
    return mix(c, DARK, t)


def light(c, t):
    return mix(c, (255, 250, 235), t)


def gradient(size: int, top, bottom) -> Image.Image:
    column = Image.new("RGB", (1, size))
    draw = ImageDraw.Draw(column)
    for y in range(size):
        draw.point((0, y), fill=mix(top, bottom, y / max(1, size - 1)))
    return column.resize((size, size), Image.NEAREST)


def rounded_mask(size: int, radius: int) -> Image.Image:
    mask = Image.new("L", (size, size), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, size - 1, size - 1], radius=radius, fill=255)
    return mask


def emoji(char: str, size: int) -> Image.Image:
    canvas = int(size * 2)
    layer = Image.new("RGBA", (canvas, canvas), (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    font = ImageFont.truetype(EMOJI_FONT, 109)
    draw.text((canvas / 2, canvas / 2), char, font=font, anchor="mm", embedded_color=True)
    bbox = layer.getbbox()
    if bbox:
        layer = layer.crop(bbox)
    width, height = layer.size
    scale = min(size / width, size / height)
    if scale != 1:
        layer = layer.resize((max(1, int(width * scale)), max(1, int(height * scale))), Image.LANCZOS)
    return layer


def make_icon(emoji_char: str, base, accent, size: int = 200, final_size: int = ICON_SIZE) -> Image.Image:
    icon = Image.new("RGBA", (size, size), (0, 0, 0, 0))

    shadow = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rounded_rectangle(
        [9, 11, size - 9, size - 7], radius=38, fill=(0, 0, 0, 155)
    )
    shadow = shadow.filter(ImageFilter.GaussianBlur(5))
    icon.alpha_composite(shadow)

    background = gradient(size, light(base, 0.18), dark(base, 0.62)).convert("RGBA")
    background.putalpha(rounded_mask(size, 36))
    icon.alpha_composite(background)

    glow = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse([38, 38, size - 38, size - 38], fill=accent + (58,))
    glow = glow.filter(ImageFilter.GaussianBlur(26))
    icon.alpha_composite(glow)

    ring = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    ImageDraw.Draw(ring).ellipse([34, 34, size - 34, size - 34], outline=accent + (55,), width=2)
    icon.alpha_composite(ring)

    draw = ImageDraw.Draw(icon)
    draw.rounded_rectangle([7, 7, size - 8, size - 8], radius=37, outline=GOLD + (235,), width=4)
    draw.rounded_rectangle(
        [11, 11, size - 12, size - 12], radius=34, outline=light(accent, 0.4) + (60,), width=1
    )
    for cx, cy in [(26, 26), (size - 27, 26), (26, size - 27), (size - 27, size - 27)]:
        draw.regular_polygon((cx, cy, 5), 4, rotation=45, fill=accent + (220,))

    glyph = emoji(emoji_char, 128)
    icon.alpha_composite(glyph, (size // 2 - glyph.width // 2, size // 2 - glyph.height // 2 - 2))
    return icon.resize((final_size, final_size), Image.LANCZOS)


def build_icons() -> list[str]:
    for region, glyph in ICONS.items():
        category, name = region.split("/", 1)
        base, accent = PALETTES[category]
        output = IMAGES / category / f"{name}.png"
        output.parent.mkdir(parents=True, exist_ok=True)
        make_icon(glyph, base, accent).save(output, "PNG", optimize=True)
    return sorted(ICONS)


def build_atlas(regions: list[str]) -> None:
    atlas = Image.new("RGBA", (ATLAS_W, ATLAS_H), (0, 0, 0, 0))
    lines = [
        "",
        "game.png",
        f"size: {ATLAS_W}, {ATLAS_H}",
        "format: RGBA8888",
        "filter: MipMapLinearLinear, MipMapLinearLinear",
        "repeat: none",
    ]
    for index, region in enumerate(regions):
        col = index % ATLAS_COLS
        row = index // ATLAS_COLS
        if row >= ATLAS_ROWS:
            raise SystemExit("Terlalu banyak ikon untuk atlas 2048x512")
        x = ATLAS_PAD + col * ATLAS_STEP
        y = ATLAS_PAD + row * ATLAS_STEP
        category, name = region.split("/", 1)
        icon = Image.open(IMAGES / category / f"{name}.png").convert("RGBA")
        atlas.alpha_composite(icon, (x, y))
        lines.extend(
            [
                region,
                "  rotate: false",
                f"  xy: {x}, {y}",
                f"  size: {ICON_SIZE}, {ICON_SIZE}",
                f"  orig: {ICON_SIZE}, {ICON_SIZE}",
                "  offset: 0, 0",
                "  index: -1",
            ]
        )
    atlas.save(ROOT / "game.png", "PNG", optimize=True)
    (ROOT / "game.atlas").write_text("\n".join(lines) + "\n", encoding="utf-8")


def build_contact_sheet() -> None:
    per_row = 5
    cell_w, cell_h = 168, 132
    margin = 40
    header_h = 96
    group_gap = 18
    title_font = ImageFont.truetype(SERIF_BOLD, 30)
    group_font = ImageFont.truetype(SANS_BOLD, 18)
    label_font = ImageFont.truetype(SANS, 12)

    groups = []
    for category, label in CATEGORY_LABELS:
        names = [r for r in sorted(ICONS) if r.startswith(category + "/")]
        rows = math.ceil(len(names) / per_row)
        groups.append((category, label, names, rows))

    width = margin * 2 + per_row * cell_w
    height = header_h + sum(34 + rows * cell_h + group_gap for _, _, _, rows in groups) + margin
    sheet = Image.new("RGBA", (width, height), (16, 19, 31, 255))
    draw = ImageDraw.Draw(sheet)

    # bintang latar tipis
    for i in range(90):
        x = (i * 167 + 53) % width
        y = (i * 97 + 31) % height
        alpha = 25 + (i * 13) % 35
        draw.ellipse([x, y, x + 2, y + 2], fill=(255, 225, 150, alpha))

    draw.text((margin, 26), "AETHERFALL — IKON ZAMAN ARKANUM", font=title_font, fill=(240, 213, 148, 255))
    draw.text((margin, 68), "Semua ikon dibuat khusus untuk mod ini.", font=label_font, fill=(160, 174, 196, 255))

    y = header_h
    for category, label, names, rows in groups:
        draw.text((margin, y), label.upper(), font=group_font, fill=PALETTES[category][1] + (255,))
        draw.line([(margin, y + 26), (width - margin, y + 26)], fill=(70, 78, 100, 255), width=1)
        y += 34
        for index, region in enumerate(names):
            col = index % per_row
            row = index // per_row
            cx = margin + col * cell_w + cell_w // 2
            cy = y + row * cell_h
            icon = Image.open(IMAGES / region.split("/", 1)[0] / f"{region.split('/', 1)[1]}.png")
            sheet.alpha_composite(icon, (cx - 50, cy + 4))
            name = region.split("/", 1)[1]
            text_box = draw.textbbox((0, 0), name, font=label_font)
            draw.text(
                (cx - (text_box[2] - text_box[0]) / 2, cy + 108),
                name,
                font=label_font,
                fill=(214, 220, 234, 255),
            )
        y += rows * cell_h + group_gap

    sheet.convert("RGB").save(ROOT / "screenshots" / "icons.png", "PNG", optimize=True)


def build_preview() -> None:
    width, height = 1200, 630
    image = Image.new("RGBA", (width, height), (8, 11, 22, 255))
    draw = ImageDraw.Draw(image)

    # langit bergradasi
    for y in range(height):
        t = y / height
        color = mix((10, 16, 34), (30, 22, 46), t)
        draw.line([(0, y), (width, y)], fill=color + (255,))

    # bintang
    for i in range(220):
        x = (i * 337 + 71) % width
        y = (i * 149 + 23) % int(height * 0.72)
        r = 1 if i % 3 else 2
        alpha = 40 + (i * 29) % 120
        draw.ellipse([x, y, x + r, y + r], fill=(255, 232, 176, alpha))

    # bulan
    moon_glow = Image.new("RGBA", (460, 460), (0, 0, 0, 0))
    ImageDraw.Draw(moon_glow).ellipse([20, 20, 440, 440], fill=(250, 226, 168, 40))
    moon_glow = moon_glow.filter(ImageFilter.GaussianBlur(34))
    image.alpha_composite(moon_glow, (834, -102))
    moon_disc = Image.new("RGBA", (300, 300), (0, 0, 0, 0))
    md = ImageDraw.Draw(moon_disc)
    md.ellipse([24, 24, 276, 276], fill=(238, 223, 184, 250))
    md.ellipse([70, 76, 104, 110], fill=(230, 214, 172, 255))
    md.ellipse([168, 138, 214, 184], fill=(232, 216, 175, 255))
    md.ellipse([118, 200, 146, 228], fill=(231, 215, 173, 255))
    md.ellipse([188, 66, 210, 88], fill=(233, 218, 178, 255))
    moon_disc = moon_disc.filter(ImageFilter.GaussianBlur(4))
    image.alpha_composite(moon_disc, (904, 4))

    # cincin rune
    for radius, alpha in [(250, 46), (220, 34), (190, 24)]:
        layer = Image.new("RGBA", (width, height), (0, 0, 0, 0))
        ImageDraw.Draw(layer).ellipse(
            [1006 - radius, 330 - radius, 1006 + radius, 330 + radius],
            outline=(142, 199, 255, alpha),
            width=2,
        )
        image.alpha_composite(layer)

    # siluet pegunungan
    ridge = [
        (-40, 500), (80, 420), (170, 470), (280, 380), (390, 455), (520, 350),
        (640, 440), (760, 365), (890, 450), (1010, 390), (1120, 460), (1240, 410),
        (1240, 630), (-40, 630),
    ]
    draw.polygon(ridge, fill=(11, 20, 27, 255))
    ridge2 = [
        (-40, 545), (110, 485), (240, 520), (360, 455), (500, 520), (650, 465),
        (800, 525), (930, 470), (1080, 530), (1240, 490), (1240, 630), (-40, 630),
    ]
    draw.polygon(ridge2, fill=(7, 13, 20, 255))

    # menara
    tower_x, tower_top = 1024, 308
    draw.polygon(
        [(tower_x - 30, 556), (tower_x - 15, tower_top + 54), (tower_x, tower_top),
         (tower_x + 15, tower_top + 54), (tower_x + 30, 556)],
        fill=(10, 16, 30, 255),
    )
    draw.polygon(
        [(tower_x - 44, 556), (tower_x - 20, tower_top + 96), (tower_x + 20, tower_top + 96), (tower_x + 44, 556)],
        fill=(12, 20, 38, 255),
    )
    for wy, half in ((370, 15), (424, 20), (480, 26), (526, 34)):
        draw.rectangle([tower_x - half, wy, tower_x + half, wy + 5], fill=(16, 26, 46, 255))
    for wy in (386, 438, 492, 538):
        draw.rectangle([tower_x - 4, wy, tower_x + 4, wy + 10], fill=(255, 201, 103, 205))
    draw.line([(tower_x, tower_top), (tower_x, tower_top - 28)], fill=(255, 220, 140, 255), width=3)
    flame = Image.new("RGBA", (80, 80), (0, 0, 0, 0))
    ImageDraw.Draw(flame).ellipse([18, 18, 62, 62], fill=(255, 214, 140, 70))
    flame = flame.filter(ImageFilter.GaussianBlur(9))
    image.alpha_composite(flame, (tower_x - 40, tower_top - 64))
    draw.ellipse([tower_x - 7, tower_top - 42, tower_x + 7, tower_top - 28], fill=(255, 234, 170, 255))

    # judul dengan gradasi emas
    title = "AETHERFALL"
    title_font = ImageFont.truetype(SERIF_BOLD, 92)
    title_mask = Image.new("L", (width, 160), 0)
    ImageDraw.Draw(title_mask).text((72, 18), title, font=title_font, fill=255)
    title_fill = gradient(160, (248, 226, 164), (170, 116, 44)).convert("RGBA").resize((width, 160))
    title_layer = Image.new("RGBA", (width, 160), (0, 0, 0, 0))
    title_layer.paste(title_fill, (0, 0), title_mask)
    image.alpha_composite(title_layer, (0, 96))

    # subjudul
    subtitle_font = ImageFont.truetype(SANS_BOLD, 30)
    draw.text((78, 250), "Z A M A N   A R K A N U M", font=subtitle_font, fill=(142, 199, 255, 255))
    tagline_font = ImageFont.truetype(SANS, 21)
    draw.text(
        (78, 300),
        "Mod fantasy untuk Unciv: sihir, naga, dan lima peradaban legendaris.",
        font=tagline_font,
        fill=(214, 220, 234, 255),
    )
    draw.text(
        (78, 330),
        "Bangun Menara Agung. Satukan jalur sihir. Tulis ulang dunia.",
        font=tagline_font,
        fill=(160, 174, 196, 255),
    )

    # lima ikon peradaban
    nations = [
        ("NationIcons/Konsorsium Sylvaneth", "Sylvaneth"),
        ("NationIcons/Benteng Khazadrun", "Khazadrun"),
        ("NationIcons/Gerombolan Vashkar", "Vashkar"),
        ("NationIcons/Dominion Infernal", "Infernal"),
        ("NationIcons/Principality Arkanum", "Arkanum"),
    ]
    start_x = 80
    label_font = ImageFont.truetype(SANS, 15)
    for index, (region, label) in enumerate(nations):
        category, name = region.split("/", 1)
        icon = Image.open(IMAGES / category / f"{name}.png").resize((82, 82), Image.LANCZOS)
        x = start_x + index * 150
        image.alpha_composite(icon, (x, 500))
        box = draw.textbbox((0, 0), label, font=label_font)
        draw.text(
            (x + 41 - (box[2] - box[0]) / 2, 590),
            label,
            font=label_font,
            fill=(190, 200, 220, 255),
        )

    draw.text((930, 596), "Unciv 4.22.14  •  panz-08", font=label_font, fill=(120, 134, 158, 255))

    image.convert("RGB").save(ROOT / "preview.png", "PNG", optimize=True)


def build_victory_illustration() -> None:
    size = 512
    image = Image.new("RGBA", (size, size), (7, 10, 20, 255))
    draw = ImageDraw.Draw(image)

    for y in range(size):
        t = y / size
        draw.line([(0, y), (size, y)], fill=mix((9, 15, 32), (34, 24, 48), t) + (255,))

    for i in range(150):
        x = (i * 271 + 37) % size
        y = (i * 109 + 19) % int(size * 0.8)
        radius = 1 if i % 4 else 2
        draw.ellipse([x, y, x + radius, y + radius], fill=(255, 232, 176, 45 + (i * 37) % 130))

    glow = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse([96, 96, size - 96, size - 96], fill=(142, 199, 255, 80))
    image.alpha_composite(glow.filter(ImageFilter.GaussianBlur(46)))

    ring_layer = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    ring_draw = ImageDraw.Draw(ring_layer)
    for radius, alpha in [(196, 120), (162, 80)]:
        ring_draw.ellipse(
            [size // 2 - radius, size // 2 - radius, size // 2 + radius, size // 2 + radius],
            outline=(216, 180, 90, alpha),
            width=2,
        )
    image.alpha_composite(ring_layer)

    base, accent = PALETTES["BuildingIcons"]
    tower = make_icon(ICONS["BuildingIcons/Menara Agung"], base, accent, size=440, final_size=340)
    image.alpha_composite(tower, ((size - tower.width) // 2, (size - tower.height) // 2))

    output = IMAGES / "VictoryIllustrations" / "Kebangkitan Arkanum" / "Won.png"
    output.parent.mkdir(parents=True, exist_ok=True)
    image.convert("RGB").save(output, "PNG", optimize=True)


def main() -> None:
    IMAGES.mkdir(exist_ok=True)
    (ROOT / "screenshots").mkdir(exist_ok=True)
    regions = build_icons()
    build_atlas(regions)
    build_contact_sheet()
    build_preview()
    build_victory_illustration()
    print(f"OK: {len(regions)} ikon, atlas, contact sheet, preview, dan ilustrasi kemenangan dibuat.")


if __name__ == "__main__":
    main()
