import sys
from PIL import Image, ImageDraw
root = r"G:\AI_Workspace\04-MadeMySkills\photo-to-art"
items = [
    ("source", root + r"\out\src\dsc-4003.webp"),
    ("mono", root + r"\out\exp\dsc-4003-mono-jimeng-1.png"),
    ("ink", root + r"\out\exp\dsc-4003-ink-jimeng-1.png"),
    ("wc", root + r"\out\exp\dsc-4003-wc-jimeng-1.png"),
    ("pen", root + r"\out\exp\dsc-4003-pen-jimeng-1.png"),
    ("oil", root + r"\out\exp\dsc-4003-oil-jimeng-1.png"),
]
W = 720
thumbs = []
for name, p in items:
    im = Image.open(p).convert("RGB")
    h = int(W * im.height / im.width)
    thumbs.append((name, im.resize((W, h))))
ch = max(t.height for _, t in thumbs)
sheet = Image.new("RGB", (W*3 + 40, (ch+34)*2 + 20), (245,245,245))
d = ImageDraw.Draw(sheet)
for i, (name, t) in enumerate(thumbs):
    x = (i % 3) * (W + 14) + 8
    y = (i // 3) * (ch + 34) + 8
    d.text((x+6, y+6), name, fill=(20,20,20))
    sheet.paste(t, (x, y+26))
out = root + r"\out\analysis\styles-sheet.jpg"
sheet.save(out, quality=88)
print(out, sheet.size)
