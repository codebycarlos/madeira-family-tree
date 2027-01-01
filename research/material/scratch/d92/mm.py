import g,subprocess,sys,json,glob,os
y,b=sys.argv[1],int(sys.argv[2]); l=g.ls(b); tiles=[]
for i in range(2,len(l)-2):
    t=f'u-{b}-{i:03}.jpg'
    subprocess.run(['magick',f'{b}-{i:03}.jpg','-resize','1000x','-crop','265x1450+30+0','+repage','-resize','64%','-fill','red','-pointsize','20','-gravity','NorthWest','-annotate','+2+2',f'{i}',t],check=True); tiles.append(t)
for k in range(0,len(tiles),12):
    subprocess.run(['magick']+tiles[k:k+12]+['+append',f'n-{y}-{k//12}.jpg'],check=True)
