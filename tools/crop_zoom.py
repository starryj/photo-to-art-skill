import sys
from PIL import Image
src, box, out = sys.argv[1], sys.argv[2], sys.argv[3]
x,y,w,h = [float(v) for v in box.split(",")]
im = Image.open(src).convert("RGB")
W,H = im.size
c = im.crop((int(x*W),int(y*H),int((x+w)*W),int((y+h)*H)))
c = c.resize((c.width*3, c.height*3), Image.NEAREST)
c.save(out)
print(out, c.size)
