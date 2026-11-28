import sys
from PIL import Image
root = r"G:\AI_Workspace\04-MadeMySkills\photo-to-art"
items=[("mono","mono"),("ink","ink"),("wc","wc"),("pen","pen"),("oil","oil")]
crops=[]
for name,s in items:
    im=Image.open(f"{root}\\out\\exp\\dsc-4003-{s}-jimeng-1.png").convert("RGB")
    W,H=im.size
    c=im.crop((0,0,int(W*0.22),int(H*0.12))).resize((440,int(440*(H*0.12)/(W*0.22))))
    crops.append((name,c))
h=max(c.height for _,c in crops)
sheet=Image.new("RGB",(440,(h+6)*len(crops)),(255,255,255))
for i,(n,c) in enumerate(crops): sheet.paste(c,(0,i*(h+6)))
out=root+r"\out\ab\corners.jpg"; sheet.save(out,quality=90); print(out,sheet.size)
