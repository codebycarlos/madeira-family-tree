import sys; sys.path.insert(0,sys.argv[1]); from g import *
for i in [49077,49172,49173,49174,49059,49061,49187,49188,49189,49191,49190,49186]:
    fs=files(i); n=[f['Name'] for f in fs]; print(i,len(n),n[:6],n[-8:])
