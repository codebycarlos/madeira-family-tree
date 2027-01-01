import sys; sys.path.insert(0,sys.argv[1]); from g import *
from PIL import Image,ImageDraw
ids=[49077,49172,49173,49174,49059,49061,49187,49188,49189,49191,49190,49186]
P=[]
for i in ids:
    fs=files(i)[:-2]
    for f in [fs[-4],fs[-2]]:
        img(i,f); P.append(f"{S}/t17/img/{i}-{f['Name']}")
for k in range(0,len(P),8):
    C=Image.new('RGB',(2400,1700),'white');d=ImageDraw.Draw(C)
    for n,p in enumerate(P[k:k+8]):
        im=Image.open(p);im.thumbnail((600,850));x,y=(n%4)*600,(n//4)*850;C.paste(im,(x,y));d.rectangle((x,y,x+200,y+20),fill='white');d.text((x+5,y+5),p.split('/')[-1],fill='red')
    C.save(f'{S}/t17/sheet{k//8}.jpg')
