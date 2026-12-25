import itertools, sys
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from census import links, noleaf, paths, deg
from fractions import Fraction as F
# 1) minimal total label degree of gauge-invariant nonconstant configs, by charge
best = {}
for labs in itertools.product(range(5), repeat=8):
    if sum(labs)==0 or sum(labs)>6: continue
    ok=True
    for v in range(4):
        inc=[labs[e] for e in range(8) if v in links[e][:2] and labs[e]>0]
        if not inc: continue
        s=sum(inc)
        if s%2 or 2*max(inc)>s: ok=False;break
    if not ok: continue
    cx=sum(labs[e]%2 for e in range(8) if links[e][2]=='x' and links[e][3])%2
    cy=sum(labs[e]%2 for e in range(8) if links[e][2]=='y' and links[e][3])%2
    ch=cx+2*cy
    best[ch]=min(best.get(ch,99),sum(labs))
print("min total label degree by charge:",best)
# 2) Finner condition with Dot's exponent assignment
worst=F(0)
for S in noleaf:
    ps,d=paths(S)
    load=[F(0)]*4
    for p in ps:
        a,z=p['ends']
        if p['cycle'] or a==z: continue  # sup bound, q=inf
        q = 3 if max(d[a],d[z])==3 else 4
        load[a]+=F(1,q); load[z]+=F(1,q)
    worst=max(worst,max(load))
print("max Finner load over all supports/vertices:",worst)
