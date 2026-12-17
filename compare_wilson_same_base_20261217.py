"""Match the axial and mixed-direction Taylor jets at identical quadrature grids."""
import argparse
import ast
import re
from pathlib import Path
def axis(path,index):
    out={}
    for line in Path(path).read_text().splitlines():
        m=re.fullmatch(r"AXIAL COEFFICIENT (\d+) (\d+) parts (\[.*\]) TOTAL ([-+\deE.]+)",line)
        if m:
            a,k,parts,value=m.groups()
            assert int(a)==index and abs(sum(ast.literal_eval(parts))-float(value))<1e-12
            out[int(k)]=float(value)
    return out
def mixed(path):
    out={}
    for line in Path(path).read_text().splitlines():
        m=re.fullmatch(r"M (\d+) pieces degree 1 and 3 .* total degree 1 and 3 (\[.*\])",line)
        if m:
            k,values=m.groups()
            out[int(k)]=ast.literal_eval(values)[1]
    return out
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('ax0'); p.add_argument('ax2'); p.add_argument('cubic')
    args=p.parse_args()
    a,b,d=axis(args.ax0,0),axis(args.ax2,2),mixed(args.cubic)
    print('M C01_02 C12_02 actual_cubic same_base_cubic residual')
    for m in sorted(a.keys() & b.keys() & d.keys()):
        v=(a[m]-b[m])/2
        print(m,*(f'{c:+.11f}' for c in (a[m],b[m],d[m],v,d[m]-v)))
    if not (a.keys() & b.keys() & d.keys()):
        print('No matched completed grids yet.')
        for m in sorted(a.keys() & d.keys()):
            print('Required C12_02 for exact cancellation:',m,a[m]-2*d[m])
