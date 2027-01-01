import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as nd
im=Image.open('/Users/carlossalazar/Code/familia-vieira/research/scans/602546/0027.jpg').convert('RGB')
c=im.crop((40,60,860,480)); c=c.resize((c.width*3,c.height*3),Image.LANCZOS)
a=np.asarray(c).astype(float)
def st(x,lo=1,hi=99):
    p,q=np.percentile(x,[lo,hi]); return Image.fromarray((np.clip((x-p)/(q-p),0,1)*255).astype(np.uint8))
def flat(x): 
    bg=nd.gaussian_filter(nd.grey_closing(x,size=25),15); return x/np.maximum(bg,1)
R,G,B=a[...,0],a[...,1],a[...,2]
tiles=[c,st(R),st(B),st(flat(G)),st(flat(R)),st(flat(B)/np.maximum(flat(R),.05))]
W,H=c.size
out=Image.new('RGB',(W*2,H*3))
for i,t in enumerate(tiles): out.paste(t.convert('RGB'),((i%2)*W,(i//2)*H))
out.resize((out.width//3*2,out.height//3*2)).save('s.png')
