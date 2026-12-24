# Conditional exact pair overlap/covariance upper for full pure simple tail.
# Uses the exact finite-memory closed count file, matching-polynomial upper, actual Wilson moments.
from fractions import Fraction as F
from math import comb,factorial
from pathlib import Path
from importlib.machinery import SourceFileLoader
import contextlib,io
# Reuse exact counting routine without logging tables.
with contextlib.redirect_stdout(io.StringIO()):
 m=SourceFileLoader('matching',str(Path(__file__).with_name('check_r7_matching_far_simple_tail.py'))).load_module()
closed={int(l):int(n) for l,c,n in (line.split() for line in Path(__file__).with_name('closed_memory_W9_counts.txt').read_text().splitlines())}
N={l:min(n,closed.get(l,n)) for l,n,_ in m.rows}
R=F(1201,5000);rho=F(658048,10**6);q=F(576,1000)/rho
gap={int(h):min(int(v),5**(int(h)-1)) for _,h,v in (line.split() for line in Path(__file__).with_name("closed_memory_gap_W9_counts.txt").read_text().splitlines() if line.startswith("gap "))}
C=[[0]*65 for _ in range(33)];C[0][0]=1
for c in range(1,33):
 for z in range(c,65):C[c][z]=sum(C[c-1][z-h]*gap.get(h,5**(h-1)) for h in range(1,z-c+2))
V={l:1+3*F(275,1000)**((l+6)//7) for l in N}
# First moment uses exact cubic translation symmetry of all simple cycles (all charges).
# A j-edge subset on an L-cycle has c runs: L/c C(j-1,c-1) C(L-j-1,c-1).
# B cycle containing runs: fix first run orientation, order remaining runs, choose directions,
# distribute M-j gap lengths >=1, and use <=5^(gap-1) for each gap between fixed endpoints.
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
    J=min(L,M); moments=[min(moment_one(L,M,j),moment_one(M,L,j)) for j in range(J+1)]
    # Each color independently co-plaquette-free. For each side choose all exclusive selected edges.
    # Cov² ≤ product of squared conditional means; use actual L22 for ≤11 factors per side,
    # remaining pointwise rho; geometric average over the four colors.
    fs=[]
    for i in range(J+1):
        f=16*rho**((L+M)//2-i)*q**((min(L-i,11)+min(M-i,11))//2)
        fs.append(min(V[L]*V[M],f))
    assert all(fs[i]>=fs[i-1] for i in range(1,J+1))
    v=fs[0]*moments[0]
    for i in range(1,J+1):
        tail=min(F(moments[j],comb(i,j)) for j in range(i+1))
        v+=(fs[i]-fs[i-1])*tail
    return v*R**(L+M)
ls=sorted(N);A={}
for i,l in enumerate(ls):
    for m in ls[i:]: A[l,m]=cross(l,m)
for l in ls:
    tail=sum(v*(1 if a==b else 2) for (a,b),v in A.items() if a>=l)
    print('tail',l,'HS² <=',format(float(tail),'.10g'),'self',format(float(A[l,l]),'.10g'),'N',N[l])

for l,num,den in [(52,141014,10**9),(54,373948,10**12),(56,607231,10**15)]:
    tail=sum(v*(1 if a==b else 2) for (a,b),v in A.items() if a>=l); assert tail<F(num,den),(l,tail)
print("gap refined exact guards PASS")
