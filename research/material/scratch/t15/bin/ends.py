import sys; sys.path.insert(0,'bin'); from g import get
for b in [42937,42938,6000,5999,42939,6002,42940,6001,6003,5998,6005,5994]:
    for i in (-3,-4): print(get(b,i),flush=True)
