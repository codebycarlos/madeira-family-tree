import g,subprocess,os,sys
books=[5991,42944,49079,49080,49060,49081,49075,49076,49077,49172,49173,49174,49059,49061,49187,49188,49189,49191,49190,49186]
for y,b in zip(range(1892,1912),books):
    try:
        l=g.ls(b); tiles=[]
        for i in range(2,len(l)-2):
            p=g.page(b,i); t=f'{g.S}/t-{b}-{i:03}.jpg'
            subprocess.run(['magick',p,'-resize','1000x','-gravity','West','-crop','300x1450+20+0','+repage','-background','white','-gravity','NorthWest','-extent','300x1450','-fill','red','-pointsize','22','-annotate','+2+2',f'{i}',t],check=True)
            tiles.append(t)
        for k in range(0,len(tiles),7):
            subprocess.run(['magick']+tiles[k:k+7]+['+append',f'{g.S}/m-{y}-{k//7:02}.jpg'],check=True)
        print(y,b,len(l),len(tiles),flush=True)
    except Exception as e: print('FAIL',y,b,e,flush=True)
