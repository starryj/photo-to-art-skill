import json, sys
from PIL import Image

path = sys.argv[1]
im = Image.open(path).convert("RGB")
resized = im.resize((400, int(400 * im.height / im.width)))
W, H = resized.size
px = resized.load()

def L(x, y):
    r, g, b = px[x, y]
    return 0.2126 * r + 0.7152 * g + 0.0722 * b

# deck: row with most dark pixels in 0.35..0.65
best = (0, 0)
for y in range(int(0.35 * H), int(0.65 * H)):
    d = sum(1 for x in range(W) if L(x, y) < 40) / W
    if d > best[1]:
        best = (y / H, d)
deck_y, deck_frac = best

# beach top: scan columns in the left 10%, from bottom up until bright water
tops = []
for xf in (0.02, 0.04, 0.06, 0.08):
    x = int(xf * W)
    t = None
    for y in range(H - 1, int(0.6 * H), -1):
        if L(x, y) > 90:
            t = (y + 1) / H
            break
    if t:
        tops.append(t)
beach_top = sum(tops) / len(tops) if tops else None

# towers: dark columns above the deck
ys = [int(deck_y * H) - k for k in range(2, int(0.12 * H))]
cols = []
for x in range(W):
    dark = sum(1 for y in ys if L(x, y) < 45) / len(ys)
    cols.append(dark)
tower_cols = [i / W for i, v in enumerate(cols) if v > 0.75]

def cluster(xs):
    out = []
    for x in xs:
        if out and x - out[-1][-1] < 0.01:
            out[-1].append(x)
        else:
            out.append([x])
    return [round(sum(c) / len(c), 3) for c in out]

print(json.dumps({
    "deck_y": round(deck_y, 3),
    "deck_dark_frac": round(deck_frac, 3),
    "beach_top": round(beach_top, 3) if beach_top else None,
    "towers": cluster(tower_cols),
}, ensure_ascii=False))
