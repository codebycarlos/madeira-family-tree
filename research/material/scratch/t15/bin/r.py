import sys; sys.path.insert(0,'bin'); from g import get
b=int(sys.argv[1])
for i in range(int(sys.argv[2]),int(sys.argv[3])+1): print(get(b,i),flush=True)
