import numpy as np
from PIL import Image, ImageOps
from scipy import ndimage as nd, optimize
D='/Users/carlossalazar/Code/familia-vieira/research/scans/'
def load(p): return np.asarray(Image.open(D+p).convert('L')).astype(float)
def ink(x): # 0 = paper, 1 = black
    bg=nd.gaussian_filter(nd.grey_closing(x,size=15),8); return np.clip(1-x/np.maximum(bg,1),0,1)
v=ink(load('602546/0027.jpg')); r=ink(load('48722/0026.jpg'))[:,::-1]
box=(slice(70,400),slice(120,860))
yy,xx=np.mgrid[box]
def warp(p,Y,X):
    dx,dy,th,sx,sy=p; cx,cy=490,235
    X0=(X-cx)*sx; Y0=(Y-cy)*sy
    return nd.map_coordinates(r,[cy+dy+Y0+th*X0, cx+dx+X0-th*Y0],order=1)
def score(p):
    a=nd.gaussian_filter(v[box],1); b=nd.gaussian_filter(warp(p,yy,xx),2)
    return -np.corrcoef(a.ravel(),b.ravel())[0,1]
# coarse shift search, then refine
best=min(((score([dx,dy,0,1,1]),dx,dy) for dx in range(-120,121,4) for dy in range(-80,81,4)))
res=optimize.minimize(score,[best[1],best[2],0,1,1],method='Nelder-Mead',options={'maxiter':1500,'initial_simplex':np.array([best[1],best[2],0,1,1])+np.vstack([np.zeros(5),np.diag([4,4,.02,.03,.03])])})
print(best,res.x,-res.fun)
w=warp(res.x,yy,xx); a=v[box]
b=nd.gaussian_filter(w,1.5)
m=b>.08
k=np.linalg.lstsq(np.c_[b[m],np.ones(m.sum())],a[m],rcond=None)[0][0]; print('k',k)
def save(x,n): Image.fromarray((np.clip(x,0,1)*255).astype(np.uint8)).resize((x.shape[1]*3,x.shape[0]*3),Image.LANCZOS).save(n)
sub=np.clip(a-1.3*max(k,0)*b,0,1)
save(1-sub/np.percentile(sub,99),'sub.png'); save(1-w/np.percentile(w,99),'w.png')
