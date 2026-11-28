import sys
from PIL import Image, ImageDraw

out = sys.argv[1]
paths = sys.argv[2:]
W = 640
imgs = []
for p in paths:
    im = Image.open(p).convert("RGB")
    h = int(W * im.height / im.width)
    imgs.append(im.resize((W, h), Image.LANCZOS))
H = max(i.height for i in imgs)
sheet = Image.new("RGB", (W * len(imgs), H + 28), (255, 255, 255))
d = ImageDraw.Draw(sheet)
for k, im in enumerate(imgs):
    sheet.paste(im, (k * W, 28))
    d.text((k * W + 8, 8), paths[k].split("\\")[-1], fill=(0, 0, 0))
sheet.save(out, quality=92)
print(out, sheet.size)
