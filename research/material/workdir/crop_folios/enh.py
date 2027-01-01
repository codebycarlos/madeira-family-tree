import sys
from PIL import Image,ImageOps
a,o,x,y,w,h,s,c=sys.argv[1],sys.argv[2],*map(float,sys.argv[3:9])
im=Image.open(a).convert('RGB').crop((int(x),int(y),int(x+w),int(y+h)))
if c: im=ImageOps.autocontrast(im.split()[2],cutoff=c)
im.resize((int(w*s),int(h*s)),Image.LANCZOS).save(o,quality=92)
