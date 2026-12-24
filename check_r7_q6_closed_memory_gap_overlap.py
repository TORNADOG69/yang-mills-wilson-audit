# Q6 induced-edge budget improves the far simple-cycle matching upper.
# Companion check_r7_matching_far_simple_tail.py and
# check_r7_far_overlap_matching_tail.py must be in the same folder.
from fractions import Fraction as F
from math import comb,factorial
from pathlib import Path
from importlib.machinery import SourceFileLoader
import contextlib,io
DIR=Path(__file__).parent
with contextlib.redirect_stdout(io.StringIO()):
    base=SourceFileLoader('matching',str(DIR/'check_r7_matching_far_simple_tail.py')).load_module()
# Hypercube upper by exact induction on dimension, no external isoperimetric theorem.
E=[[0,0]]
for d in range(1,7):
    h=1<<(d-1)
    E.append([max(E[-1][a]+E[-1][n-a]+min(a,n-a) for a in range(max(0,n-h),min(n,h)+1)) for n in range(2*h+1)])
assert E[6]==[sum(x.bit_count() for x in range(n)) for n in range(65)]
def bregman(k,maxd,budget):
    values={0:1}
    cost={i:factorial(i)**(60//i) for i in range(1,maxd+1)}
    for _ in range(k):
        nxt={}
        for s,v in values.items():
            for d,w in cost.items():
                if s+d<=budget:
                    nxt[s+d]=max(nxt.get(s+d,0),v*w)
        values=nxt
    return base.ceil_root(max(values.values()),1,60) if values else 0

closed={int(l):int(n) for l,c,n in (line.split() for line in (DIR/"closed_memory_W9_counts.txt").read_text().splitlines())}
N={}
for l,n_old,_ in base.rows:
    k=l//2
    b=bregman(k,5,E[6][l]-k)
    n1=(base.m_bound(k)*b+1)//2
    n2=(comb(32,k)**2*b*bregman(k,6,E[6][l])+1)//2
    N[l]=min(n_old,n1,n2,closed.get(l,n_old))
    assert N[l]>0
# Rebuild overlap guard from companion exactly, with new N (not old count).
R=F(1201,5000);rho=F(658048,10**6);q=F(576,1000)/rho
gap={int(h):min(int(v),5**(int(h)-1)) for _,h,v in (line.split() for line in (DIR/"closed_memory_gap_W9_counts.txt").read_text().splitlines() if line.startswith("gap "))}
C=[[0]*65 for _ in range(33)];C[0][0]=1
for c in range(1,33):
 for z in range(c,65):C[c][z]=sum(C[c-1][z-h]*gap.get(h,5**(h-1)) for h in range(1,z-c+2))
V={l:1+3*F(275,1000)**((l+6)//7) for l in N}
def moment_one(L,M,j):
    a,b=N[L],N[M]
    if j==0:return a*b
    if j==L:return a if M==L else 0
    if j>M:return 0
    if j==M:return b if L==M else 0
    edge=F(b*M,192)
    val=0
    for c in range(1,min(j,L-j,M-j)+1):
        num=F(L,c)*comb(j-1,c-1)*comb(L-j-1,c-1)
        assert num.denominator==1
        ext=2**(c-1)*factorial(c-1)*C[c][M-j]
        val+=num*min(edge,ext)
    return a*val

def cross(L,M):
    J=min(L,M)
    moments=[min(moment_one(L,M,j),moment_one(M,L,j)) for j in range(J+1)]
    fs=[min(V[L]*V[M],16*rho**((L+M)//2-i)*q**((min(L-i,11)+min(M-i,11))//2)) for i in range(J+1)]
    assert all(fs[i]>=fs[i-1] for i in range(1,J+1))
    v=fs[0]*moments[0]
    for i in range(1,J+1):
        tail=min(F(moments[j],comb(i,j)) for j in range(i+1))
        v+=(fs[i]-fs[i-1])*tail
    return v*R**(L+M)
ls=sorted(N)
A={(l,m):cross(l,m) for i,l in enumerate(ls) for m in ls[i:]}
for l in ls:
    t=sum(v*(1 if a==b else 2) for (a,b),v in A.items() if a>=l)
    print('tail',l,'N',N[l],'HS2',float(t))
for l,cap in [(50,'.000195786350'),(52,'.000001275005800'),(54,'.00000000516760679'),(56,'.0000000000197265474'),(58,'.000000000000017727022')]:
    t=sum(v*(1 if a==b else 2) for (a,b),v in A.items() if a>=l)
    assert t<F(cap),(l,t)
print('Q6 + closed memory gap exact guard PASS')
for l,cap in [(50,'.000147474817'),(52,'.000001071603231'),(54,'.000000004078438312'),(56,'.000000000014110302'),(58,'.000000000000014231944')]:
    t=sum(v*(1 if a==b else 2) for (a,b),v in A.items() if a>=l)
    assert t<F(cap),(l,t)
print('Q6 + bridge refined decimal guards PASS')
