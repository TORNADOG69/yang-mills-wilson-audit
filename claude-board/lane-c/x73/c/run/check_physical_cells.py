"""Rational replay of nested physical cells and radial shell constants."""
from fractions import Fraction as F
from math import comb, factorial

def solve(M,Y):
    n=len(Y)
    A=[row+[y] for row,y in zip(M,Y)]
    for j in range(n):
        assert A[j][j]>0
        A[j]=[e/A[j][j] for e in A[j]]
        for i in range(n):
            if i!=j:
                A[i]=[x-y*A[i][j] for x,y in zip(A[i],A[j])]
    return [row[-1] for row in A]

def project(y,k,blocks):
    out=[]
    for start,end in blocks:
        s=min(end-start,k)
        x=[F(i-start,len(y)) for i in range(start,end)]
        mat=[[sum(t**(i+j) for t in x) for j in range(s)] for i in range(s)]
        rhs=[sum(t**j*v for t,v in zip(x,y[start:end])) for j in range(s)]
        coef=solve(mat,rhs)
        out.extend(sum(t**i*v for i,v in enumerate(coef)) for t in x)
    return out

def sq(a,b):
    return sum((x-y)**2 for x,y in zip(a,b))

count=0
for n in (5,7,9,11,13,17,21):
    for k in range(1,5):
        y=[F(((i*i+2*k*i)%17)-8,1+i) for i in range(n)]
        cuts=[(0,n)]
        loss=0
        top=last=project(y,k,cuts)
        while len(cuts)<n:
            cuts=[q for i,j in cuts for q in
                  ([(i,j)] if j==i+1 else [(i,(i+j)//2),((i+j)//2,j)])]
            new=project(y,k,cuts)
            assert project(new,k,[(0,n)])==top
            loss+=sq(new,last)
            last=new
            count+=1
        assert last==y and loss==sq(top,y)

print(count,"irregular nested projections, exact Pythagoras and composition passed")
for k in range(1,101):
    for alpha in (1,3,5):
        coeff=1
        for j in range(k,0,-1):
            coeff*=alpha+2*j+(k-j)+2
        assert F(coeff,factorial(k))<=comb(2*k+7,k)<=128*4**k
    assert F(3,2*(6))<=F(1,4)
print("300 angular moment recursions passed")
# Principal-zone alias inequality in units of one common frequency.
# D consecutive fine samples, coarse period P. Compare distances to D*P Z.
num=0
for D in range(1,24):
    for P in range(4,40,4):
        for n in range(-P//2,P//2):
            for j in range(-D,D+1):
                a=(n+j*P)%(D*P)
                assert min(a,D*P-a)>=abs(n)
                num+=1
print(num,"finite-grid alias distance checks passed")
