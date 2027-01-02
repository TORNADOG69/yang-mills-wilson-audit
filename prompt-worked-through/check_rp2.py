# independent check of the surface found: closed, connected, one sheet at each vertex, not orientable; exact Haar integral by merging faces
import ast
from fractions import Fraction
F=ast.literal_eval(open('rp2_d4.txt').read().strip().splitlines()[-1]); D=4
E=[tuple(int(i==m) for i in range(D)) for m in range(D)]; add=lambda x,y:tuple(a+b for a,b in zip(x,y))
def word(f): x,(m,n)=f; return [((x,m),1),((add(x,E[m]),n),1),((add(x,E[n]),m),-1),((x,n),-1)]
deg={}
for f in F:
    for e,_ in word(f): deg[e]=deg.get(e,0)+1
assert set(deg.values())=={2}; V={p for f in F for p in (f[0],add(f[0],E[f[1][0]]),add(f[0],E[f[1][1]]),add(add(f[0],E[f[1][0]]),E[f[1][1]]))}
print("faces",len(F),"edges",len(deg),"vertices",len(V),"chi",len(V)-len(deg)+len(F))
# merge: integral dU chi(AU)chi(U^-1 B)=chi(AB)/2, and chi(W)=chi(W^-1) for SU(2)
P=[word(f) for f in F]; val=Fraction(1); cur=P.pop()
inv=lambda w:[(e,-s) for e,s in reversed(w)]
while P:
    done=False
    for i,w in enumerate(P):
        com=[e for e,_ in cur if any(e==g for g,_ in w)]
        if com:
            e=com[0]; a=[k for k,(g,_) in enumerate(cur) if g==e][0]; b=[k for k,(g,_) in enumerate(w) if g==e][0]
            if cur[a][1]==w[b][1]: w=inv(w); b=[k for k,(g,_) in enumerate(w) if g==e][0]
            cur=cur[a+1:]+cur[:a]+w[b+1:]+w[:b]; val/=2; P.pop(i); done=True; break
    assert done
# one polygon: reduce x x^-1, and aXa^-1Y -> chi(X)chi(Y)/2, aXaY -> -chi(X Y^-1)/2 ... recursive evaluation
def ev(ws):
    ws=[w for w in ws]; c=Fraction(1)
    out=[]
    for w in ws:
        ch=True
        while ch and w:
            ch=False
            for k in range(len(w)):
                if len(w)>=2 and w[k][0]==w[(k+1)%len(w)][0] and w[k][1]==-w[(k+1)%len(w)][1]:
                    j=(k+1)%len(w); w=[x for i,x in enumerate(w) if i not in(k,j)]; ch=True; break
        if not w: c*=2
        else: out.append(w)
    if not out: return c
    w=out[0]; e,s=w[0]; rest=out[1:]
    js=[k for k in range(1,len(w)) if w[k][0]==e]
    if js:
        j=js[0]; X=w[1:j]; Y=w[j+1:]
        if w[j][1]==-s: return c*Fraction(1,2)*ev([X,Y]+rest)      # int a X a^-1 Y
        return c*Fraction(-1,2)*ev([X+inv(Y)]+rest)                 # int a X a Y, quaternionic spin 1/2
    for i,v in enumerate(rest):
        for k,(g,t) in enumerate(v):
            if g==e:
                if t==s: v=inv(v); k=[q for q,(g2,_) in enumerate(v) if g2==e][0]
                return c*Fraction(1,2)*ev([w[1:]+v[k+1:]+v[:k]]+rest[:i]+rest[i+1:])
    return Fraction(0)
r=val*ev([cur]); print("exact Haar integral of the product of traces:",r,"= -2^(1-F)?",r==-Fraction(1,2**(len(F)-1)))
