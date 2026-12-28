# Interval (mpmath iv) replay of found chains, reusing B66's verified step (b66/chain.py run()).
import sys; sys.argv=['x']; sys.path.insert(0,'lane-b/b66')
import importlib.util, io, contextlib
spec=importlib.util.spec_from_file_location('chain','lane-b/b66/chain.py')
src=open('lane-b/b66/chain.py').read().split('seqA=')[0]
ns={}; exec(src,ns); run=ns['run']; mp=ns['mp']
cases=[('0.0087',[2,3,4,6,9,13,19,27,39,57,83,120,174,252,365,511,690,1380]),
       ('0.0248',[2,4,5,7,10,14,20,29,42,61,88,128,186,270,378,529,688,1376]),
       ('0.0447',[2,5,6,9,13,19,27,39,57,83,120,174,252,365,511,690,1380]),
       ('0.0062',[10,14,20,29,42,61,88,128,186,270,378,529,688,1376]),
       ('0.0255',[10,20,27,40,58,84,122,177,257,360,504,680,1360])]
for h,seq in cases:
    z=run(h,seq,verbose=False)
    print(f"h={h} T={seq[0]} L={seq[1]}: certified terminal z({seq[-2]},{seq[-1]}) <= {mp.nstr(z,10)}  (<= .0232: {z<=mp.mpf('0.0232')})",flush=True)
