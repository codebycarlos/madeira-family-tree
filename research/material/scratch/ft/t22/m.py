"""m.py BOOK A B : margin strips of images A..B-1, five per montage"""
import sys,subprocess
T='/private/tmp/claude-501/s/941281921152/scratchpad/ft/t22'
b,a,z=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
ns=list(range(a,z))
out=subprocess.run(['python3','-I',T+'/g.py',b]+list(map(str,ns)),capture_output=True,text=True)
print(out.stderr[-300:])
for i in range(0,len(ns),5):
    g=ns[i:i+5]
    cmd=['ffmpeg','-loglevel','error','-y']
    for n in g: cmd+=['-i',f'{T}/{b}-{n:03d}.jpg']
    f=''.join(f"[{k}:v]scale=1000:1420,crop=250:1330:25:40,pad=256:1330:0:0:red[s{k}];" for k in range(len(g)))
    f+=''.join(f'[s{k}]' for k in range(len(g)))+(f'hstack={len(g)}' if len(g)>1 else 'null')
    p=f'{T}/m-{b}-{g[0]:03d}.jpg'
    subprocess.run(cmd+['-filter_complex',f,'-q:v','3',p]); print(p)
