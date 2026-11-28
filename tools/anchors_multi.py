import sys, json
from PIL import Image

def lum(px):
    r,g,b = px
    return 0.2126*r + 0.7152*g + 0.0722*b

def analyze(path, dark=70):
    im = Image.open(path).convert("RGB")
    im = im.resize((480, int(480*im.height/im.width)))
    W,H = im.size; px = im.load()
    rows=[]
    for y in range(int(0.20*H), int(0.80*H)):
        xs=[x for x in range(W) if lum(px[x,y])<dark]
        # longest contiguous run
        best=cur=0
        for x in range(W):
            if lum(px[x,y])<dark: cur+=1; best=max(best,cur)
            else: cur=0
        rows.append((y/H, best/W, len(xs)/W))
    deck=max(rows, key=lambda r:(r[1]))
    # shoreline: gradient of row mean
    means=[]
    for y in range(int(0.40*H), int(0.85*H)):
        means.append((y/H, sum(lum(px[x,y]) for x in range(W))/W))
    grad=[(means[i][0], abs(means[i][1]-means[i-1][1])) for i in range(1,len(means))]
    shore=max(grad, key=lambda g:g[1])
    # people: dark frac bottom 22%
    ppl=sum(1 for y in range(int(0.78*H),H) for x in range(W) if lum(px[x,y])<dark)/(W*int(0.22*H))
    # towers: dark columns within deck band
    band=(int(max(0,deck[0]-0.06)*H), int(min(1,deck[0]+0.06)*H))
    cols=[]
    for x in range(W):
        c=sum(1 for y in range(band[0],band[1]) if lum(px[x,y])<dark)
        if c >= (band[1]-band[0])*0.6: cols.append(x/W)
    tw=[]
    if cols:
        grp=[cols[0]]
        for c in cols[1:]:
            if c-grp[-1] < 0.03: grp.append(c)
            else: tw.append(sum(grp)/len(grp)); grp=[c]
        tw.append(sum(grp)/len(grp))
    return dict(deck_y=round(deck[0],3), deck_run=round(deck[1],2),
                shore_y=round(shore[0],3), shore_grad=round(shore[1],1),
                people_frac=round(ppl,3), towers=[round(t,3) for t in tw][:4])

for p in sys.argv[1:]:
    try:
        print(p.split("\\")[-1], json.dumps(analyze(p), ensure_ascii=False))
    except Exception as ex:
        print(p, "ERR", ex)
