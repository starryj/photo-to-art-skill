"""做一张对照图：原图 vs 豆包木刻稿，叠三条同位置的水平参考线。"""
import sys
from PIL import Image, ImageDraw, ImageFont

SRC = r"G:\AI_Workspace\04-MadeMySkills\photo-to-art\out\src\dsc-4003.webp"
OUT = r"G:\AI_Workspace\04-MadeMySkills\photo-to-art\out\exp\dsc-4003-wood-doubao-1.png"
DST = r"G:\AI_Workspace\04-MadeMySkills\photo-to-art\out\analysis\compare-dsc-4003.png"

W = 820
GAP = 16

lines = [
    (0.489, (60, 130, 220), "bridge deck 0.489"),
    (0.635, (40, 160, 90), "shoreline in photo 0.635"),
    (0.900, (210, 60, 50), "shoreline in woodcut 0.900"),
]


def load(p):
    im = Image.open(p).convert("RGB")
    h = round(im.height * W / im.width)
    return im.resize((W, h), Image.LANCZOS)


a, b = load(SRC), load(OUT)
H = max(a.height, b.height)
canvas = Image.new("RGB", (W * 2 + GAP, H + 34), (18, 18, 20))
canvas.paste(a, (0, 34))
canvas.paste(b, (W + GAP, 34))

d = ImageDraw.Draw(canvas)
try:
    font = ImageFont.truetype("C:/Windows/Fonts/msyh.ttc", 15)
except Exception:
    font = ImageFont.load_default()

d.text((8, 8), "ORIGINAL  dsc-4003", fill=(235, 235, 235), font=font)
d.text((W + GAP + 8, 8), "DOUBAO  woodcut attempt", fill=(235, 235, 235), font=font)

for panel_x, im in ((0, a), (W + GAP, b)):
    for y_frac, color, _ in lines:
        y = 34 + int(y_frac * im.height)
        for x in range(panel_x, panel_x + W, 14):
            d.line([(x, y), (min(x + 7, panel_x + W), y)], fill=color, width=2)

# 图例
ly = H + 44 - 14
for i, (_, color, label) in enumerate(lines):
    x = 10
    d.rectangle([x + i * 250, ly - 5, x + i * 250 + 18, ly + 5], fill=color)
    d.text((x + i * 250 + 24, ly - 8), label, fill=(220, 220, 220), font=font)

canvas.save(DST, quality=92)
print("WROTE", DST, canvas.size)
