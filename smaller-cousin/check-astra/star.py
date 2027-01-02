# exact rational check on one star: T_c^2 - T_old^2 - g_min^2 >= 0 (LDL over Q), Hodge bound, and identity moments
from fractions import Fraction as Fr
import itertools as I
V=[(a,s) for a in range(4) for s in(1,-1)]
Ed=[(u,v) for u,v in I.combinations(V,2) if u[0]!=v[0]]; ix={e:k for k,e in enumerate(Ed)}
Tr=[t for t in I.combinations(V,3) if len({x[0] for x in t})==3]
def row(t): r=[0]*24; r[ix[t[0],t[1]]]=1; r[ix[t[1],t[2]]]=1; r[ix[t[0],t[2]]]=-1; return r
def gram(rs): return [[Fr(sum(r[i]*r[j] for r in rs)) for j in range(24)] for i in range(24)]
d0=[[(-1 if e[0]==v else 1 if e[1]==v else 0) for v in V] for e in Ed]
def minpiv(M):
  M=[r[:] for r in M]; piv=[]; n=len(M)
  for k in range(n):
    p=M[k][k]
    if p==0:
      assert all(M[k][j]==0 for j in range(k,n)),"not psd"; piv.append(0); continue
    assert p>0,"not psd"; piv.append(p)
    for i in range(k+1,n):
      f=M[i][k]/p
      if f: M[i]=[a-f*b for a,b in zip(M[i],M[k])]
  return sum(x==0 for x in piv)
# L = 6I-A on K_{2,2,2,2}: eigenvalues 0,6,8. pinv = a I + b S + c J (S swaps opposites)
# symmetric-nonconst:8, antisym:6, const:0 => (1/6)(I-S)/2+(1/8)((I+S)/2 - J/8)
def Li(u,v):
  i=Fr(u==v); s=Fr(u[0]==v[0] and u!=v); return (i-s)/12+(i+s)/16-Fr(1,64)
Pex=[[sum(d0[e][a]*Li(V[a],V[b])*d0[f][b] for a in range(8) if d0[e][a] for b in range(8) if d0[f][b]) for f in range(24)] for e in range(24)]
Pc=[[Fr(e==f)-Pex[e][f] for f in range(24)] for e in range(24)]
assert all(sum(Pc[e][k]*Pc[k][f] for k in range(24))==Pc[e][f] for e in range(24) for f in range(24))
C=gram([row(t) for t in Tr]); O=gram([row(t) for t in Tr if all(x[1]==1 for x in t)])
print("edges,triangles",len(Ed),len(Tr))
f=lambda a,b,c:[[a*C[i][j]-b*O[i][j]-c*Pc[i][j] for j in range(24)] for i in range(24)]
print("T_c^2-4g^2 psd, null dim",minpiv(f(1,0,4)))
print("T_c^2-T_old^2-g^2 psd, null dim",minpiv(f(1,1,1)),"(7 = pure shifts)")
for c in(Fr(3,2),Fr(2),Fr(5,2),Fr(3)):
  try: minpiv(f(1,1,c)); print("  also with",c)
  except AssertionError: print("  fails with",c); break
