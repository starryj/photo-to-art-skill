import sys
from PIL import Image
for p in sys.argv[1:]:
    im=Image.open(p).convert("L").resize((640, int(640*Image.open(p).height/Image.open(p).width)))
    W,H=im.size; px=im.load()
    rows=[]
    for y in range(int(0.18*H), int(0.70*H)):
        e=sum(abs(px[x+1,y]-px[x,y]) for x in range(W-1))/(W-1)
        m=sum(px[x,y] for x in range(W))/W
        rows.append((round(y/H,3), round(e,2), round(m)))
    top=sorted(rows, key=lambda r:-r[1])[:5]
    print(p.split("\\")[-1], "energy_top:", top)
