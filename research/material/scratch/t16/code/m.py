import glob
from PIL import Image,ImageDraw
fs=sorted(glob.glob('../img/*.jpg'))
for k in range(0,len(fs),8):
    S=Image.new('RGB',(2400,1700),'white');d=ImageDraw.Draw(S)
    for n,f in enumerate(fs[k:k+8]):
        im=Image.open(f);im.thumbnail((600,850));x,y=(n%4)*600,(n//4)*850;S.paste(im,(x,y));d.rectangle((x,y,x+300,y+20),fill='white');d.text((x+5,y+5),f.split('/')[-1],fill='red')
    S.save(f'../sheet{k//8}.jpg')
