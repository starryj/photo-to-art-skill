import sys
from PIL import Image

for path in sys.argv[1:]:
    im = Image.open(path).convert("RGB")
    w, h = im.size
    im = im.crop((0, 0, int(w * 0.15), h)).resize((60, 400))
    W, H = im.size
    px = im.load()
    rows = []
    for y in range(int(0.55 * H), H):
        s = sum(0.2126 * px[x, y][0] + 0.7152 * px[x, y][1] + 0.0722 * px[x, y][2] for x in range(W)) / W
        rows.append((round(y / H, 3), round(s)))
    # find last transition: first row from top where L drops under 45 and stays under
    edge = None
    for i, (yy, ll) in enumerate(rows):
        if ll < 45 and all(r[1] < 60 for r in rows[i:i + 6]):
            edge = yy
            break
    print(path.split("\\")[-1], "dark_edge_y=", edge)
    print("  profile:", " ".join(f"{y}:{l}" for y, l in rows[::6]))
