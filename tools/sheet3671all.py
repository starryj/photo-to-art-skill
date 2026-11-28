from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

root = Path(r"G:\AI_Workspace\04-MadeMySkills\photo-to-art")
exp = root / "out" / "exp"
src = root / "out" / "src" / "dsc-3671.jpg"

items = [
    ("原片", src),
    ("黑白 即梦", exp / "dsc-3671-mono-jimeng-1.png"),
    ("水墨 即梦", exp / "dsc-3671-ink-jimeng-1.png"),
    ("水彩 即梦", exp / "dsc-3671-wc-jimeng-1.png"),
    ("钢笔 即梦", exp / "dsc-3671-pen-jimeng-1.png"),
    ("油画 豆包", exp / "dsc-3671-oil-doubao-1.png"),
    ("素描 豆包", exp / "dsc-3671-pencil-doubao-1.png"),
    ("赛璐璐 豆包", exp / "dsc-3671-cel-doubao-1.png"),
    ("套色木刻 豆包", exp / "dsc-3671-wood-doubao-1.png"),
]

CELL_W = 620
PAD = 14
LABEL_H = 44
font = ImageFont.truetype(r"C:\Windows\Fonts\msyh.ttc", 30)

cols, rows = 3, 3
first = Image.open(items[0][1])
ratio = first.height / first.width
cell_h = int(CELL_W * ratio)
W = cols * CELL_W + PAD * (cols + 1)
H = rows * (cell_h + LABEL_H) + PAD * (rows + 1)
sheet = Image.new("RGB", (W, H), (250, 248, 244))
draw = ImageDraw.Draw(sheet)

for i, (label, path) in enumerate(items):
    r, c = divmod(i, cols)
    x = PAD + c * (CELL_W + PAD)
    y = PAD + r * (cell_h + LABEL_H + PAD)
    if path.exists():
        im = Image.open(path).convert("RGB").resize((CELL_W, cell_h), Image.LANCZOS)
        sheet.paste(im, (x, y))
    else:
        draw.rectangle([x, y, x + CELL_W, y + cell_h], fill=(220, 220, 220))
        draw.text((x + 10, y + 10), "MISSING", fill=(160, 60, 60), font=font)
    draw.rectangle([x, y + cell_h, x + CELL_W, y + cell_h + LABEL_H], fill=(238, 234, 226))
    draw.text((x + 10, y + cell_h + 6), label, fill=(60, 55, 50), font=font)

out = root / "out" / "analysis" / "sheet-3671-all.jpg"
sheet.save(out, quality=92)
print(out, sheet.size)
