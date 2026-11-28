from PIL import Image, ImageDraw, ImageFont
import pathlib

root = pathlib.Path(r"G:\AI_Workspace\04-MadeMySkills\photo-to-art")
items = [
    ("原片", root / "out/src/dsc-3671-upload.jpg"),
    ("黑白银盐", root / "out/exp/dsc-3671-mono-jimeng-1.png"),
    ("水墨", root / "out/exp/dsc-3671-ink-jimeng-1.png"),
    ("水彩", root / "out/exp/dsc-3671-wc-jimeng-1.png"),
    ("钢笔", root / "out/exp/dsc-3671-pen-jimeng-1.png"),
]
W, H = 620, 413          # tile image size
BAR = 46
PAD = 14
cols = 3
rows = (len(items) + cols - 1) // cols
sheet_w = cols * W + (cols + 1) * PAD
sheet_h = rows * (H + BAR) + (rows + 1) * PAD
sheet = Image.new("RGB", (sheet_w, sheet_h), (24, 24, 24))
draw = ImageDraw.Draw(sheet)
font = ImageFont.truetype("C:/Windows/Fonts/msyh.ttc", 26)

for i, (label, path) in enumerate(items):
    r, c = divmod(i, cols)
    x = PAD + c * (W + PAD)
    y = PAD + r * (H + BAR + PAD)
    im = Image.open(path).convert("RGB")
    im.thumbnail((W, H), Image.LANCZOS)
    # center fit
    ox = x + (W - im.width) // 2
    oy = y + (H - im.height) // 2
    sheet.paste(im, (ox, oy))
    draw.rectangle([x, y, x + W - 1, y + H - 1], outline=(70, 70, 70))
    draw.text((x + 10, y + H + 8), label, fill=(235, 235, 235), font=font)

out = root / "out/analysis/sheet-3671.jpg"
sheet.save(out, quality=92)
print(out, sheet.size)
