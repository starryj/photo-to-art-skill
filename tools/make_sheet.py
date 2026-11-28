"""Build labeled contact sheets for the eight-style run.

Usage: python tools/make_sheet.py
Writes out/analysis/sheet-all.jpg and out/analysis/sheet-shoreline.jpg
"""
from __future__ import annotations

import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
EXP = ROOT / "out" / "exp"
ANA = ROOT / "out" / "analysis"
SRC = ROOT / "out" / "src" / "dsc-4003.webp"
FONT = "C:/Windows/Fonts/msyh.ttc"

CELL_W, CELL_H = 460, 307          # 3:2 picture area
PAD, CAP_H = 14, 54

# (file, label, dy_text, status)  status: ok / warn / bad
ROWS = [
    (SRC, "原片", "桥面 47.5%", "ref"),
    (EXP / "dsc-4003-wood-jimeng-2.png", "套色木刻 v2", "+0.0pp", "ok"),
    (EXP / "dsc-4003-wood-jimeng-1.png", "单色木刻 v1", "+1.6pp", "warn"),
    (EXP / "dsc-4003-mono-jimeng-1.png", "黑白银盐", "+0.2pp", "ok"),
    (EXP / "dsc-4003-ink-jimeng-1.png", "水墨 v1", "-13.0pp", "bad"),
    (EXP / "dsc-4003-ink2-jimeng-1.png", "水墨 v2（焦墨）", "-9.9pp", "bad"),
    (EXP / "dsc-4003-wc-jimeng-1.png", "水彩", "-0.1pp", "ok"),
    (EXP / "dsc-4003-pen-jimeng-1.png", "钢笔线描", "-0.1pp", "ok"),
    (EXP / "dsc-4003-oil-jimeng-1.png", "油画", "+0.2pp", "ok"),
    (EXP / "dsc-4003-pencil-jimeng-1.png", "素描", "未测", "warn"),
    (EXP / "dsc-4003-cel-jimeng-1.png", "赛璐璐 v1", "+1.5pp", "warn"),
    (EXP / "dsc-4003-cel2-jimeng-1.png", "赛璐璐 v2", "+4.1pp", "bad"),
    (EXP / "dsc-4003-wood-doubao-1.png", "豆包木刻 v1", "+2.9pp", "warn"),
    (EXP / "dsc-4003-wood-doubao-2.png", "豆包木刻 v2", "+2.9pp", "warn"),
]

COLORS = {
    "ref": (60, 60, 60),
    "ok": (22, 118, 74),
    "warn": (176, 108, 18),
    "bad": (168, 52, 44),
}


def cover(im: Image.Image, w: int, h: int) -> Image.Image:
    im = im.convert("RGB")
    sw, sh = im.size
    scale = max(w / sw, h / sh)
    im = im.resize((int(sw * scale + 0.5), int(sh * scale + 0.5)), Image.LANCZOS)
    left = (im.width - w) // 2
    top = (im.height - h) // 2
    return im.crop((left, top, left + w, top + h))


def sheet(items, cols: int, out: Path, title: str) -> None:
    rows = (len(items) + cols - 1) // cols
    W = PAD + cols * (CELL_W + PAD)
    H = PAD + rows * (CELL_H + CAP_H + PAD) + 46
    canvas = Image.new("RGB", (W, H), (247, 244, 238))
    draw = ImageDraw.Draw(canvas)
    f_title = ImageFont.truetype(FONT, 26)
    f_cap = ImageFont.truetype(FONT, 20)
    f_small = ImageFont.truetype(FONT, 17)
    draw.text((PAD, 14), title, font=f_title, fill=(40, 38, 34))

    for i, (path, label, dy, status) in enumerate(items):
        r, c = divmod(i, cols)
        x = PAD + c * (CELL_W + PAD)
        y = 46 + PAD + r * (CELL_H + CAP_H + PAD)
        if not path.exists():
            continue
        pic = cover(Image.open(path), CELL_W, CELL_H)
        canvas.paste(pic, (x, y))
        draw.rectangle([x, y, x + CELL_W - 1, y + CELL_H - 1], outline=(210, 202, 190))
        color = COLORS.get(status, (60, 60, 60))
        draw.rectangle([x, y + CELL_H, x + CELL_W - 1, y + CELL_H + CAP_H - 1], fill=(255, 253, 249))
        draw.rectangle([x, y + CELL_H, x + CELL_W - 1, y + CELL_H + CAP_H - 1], outline=(210, 202, 190))
        draw.text((x + 10, y + CELL_H + 6), label, font=f_cap, fill=(38, 36, 32))
        draw.text((x + 10, y + CELL_H + 30), dy, font=f_small, fill=color)

    canvas.save(out, quality=90)
    print(f"sheet -> {out}  ({W}x{H})")


def shoreline_sheet(out: Path) -> None:
    """Bottom 40% crops stacked so the shoreline drift is directly comparable."""
    picks = [
        (SRC, "原片：岸线 63.5%，滩占底 36%", "ref"),
        (EXP / "dsc-4003-wood-jimeng-2.png", "套色木刻：桥面准，滩压到 8%", "bad"),
        (EXP / "dsc-4003-ink-jimeng-1.png", "水墨：整幅抬成高调，桥面 −13pp", "bad"),
        (EXP / "dsc-4003-cel2-jimeng-1.png", "赛璐璐 v2：滩只剩一条，桥面 +4.1pp", "bad"),
    ]
    cw = 980
    crop_h = 300
    W = cw + 2 * PAD
    H = 46 + len(picks) * (crop_h + 40 + PAD) + PAD
    canvas = Image.new("RGB", (W, H), (247, 244, 238))
    draw = ImageDraw.Draw(canvas)
    f_title = ImageFont.truetype(FONT, 26)
    f_cap = ImageFont.truetype(FONT, 19)
    draw.text((PAD, 14), "下半幅对照：砾石滩与岸线被吃掉的程度", font=f_title, fill=(40, 38, 34))
    for i, (path, label, status) in enumerate(picks):
        y = 46 + PAD + i * (crop_h + 40 + PAD)
        im = Image.open(path).convert("RGB")
        w, h = im.size
        top = int(h * 0.58)
        band = im.crop((0, top, w, min(h, top + int(h * 0.40))))
        canvas.paste(cover(band, cw, crop_h), (PAD, y))
        draw.text((PAD + 4, y + crop_h + 8), label, font=f_cap,
                  fill=COLORS.get(status, (40, 40, 40)))
    canvas.save(out, quality=91)
    print(f"sheet -> {out}")


def main() -> None:
    ANA.mkdir(parents=True, exist_ok=True)
    sheet(ROWS, 4, ANA / "sheet-all.jpg", "photo-to-art 同片实测：一张原片，十三个成品")
    shoreline_sheet(ANA / "sheet-shoreline.jpg")


if __name__ == "__main__":
    main()
