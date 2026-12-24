import itertools, numpy as np
L=4; V=L*L
edges=[]
for i in range(L):
    for j in range(L):
        v=i*L+j; edges.append((v,((i+1)%L)*L+j)); edges.append((v,i*L+(j+1)%L))
E=len(edges)
# enumerate even subgraphs via cycle space basis over GF(2)
M=np.zeros((V,E),dtype=np.uint8)
for k,(a,b) in enumerate(edges): M[a,k]=1; M[b,k]=1
# brute force over 2^32 too big; use transfer: iterate over subsets of edges in null space basis
# build nullspace basis
A=M.copy()%2; rows,cols=A.shape; piv=[];r=0
A=A.astype(np.uint8)
for c in range(cols):
    p=None
    for rr in range(r,rows):
        if A[rr,c]: p=rr;break
    if p is None: continue
    A[[r,p]]=A[[p,r]]
    for rr in range(rows):
        if rr!=r and A[rr,c]: A[rr]^=A[r]
    piv.append(c); r+=1
free=[c for c in range(cols) if c not in piv]
basis=[]
for f in free:
    x=np.zeros(cols,dtype=np.uint8); x[f]=1
    for i,c in enumerate(piv):
        x[c]=A[i,f]
    basis.append(x)
print("cycle space dim",len(basis))
B=np.array(basis)
tot=0;cnt=0
for m in range(1<<len(basis)):
    x=np.zeros(cols,dtype=np.uint8)
    for i in range(len(basis)):
        if m>>i&1: x^=B[i]
    deg=M@x
    tot+=2**int((deg==4).sum()); cnt+=1
print("even subgraphs",cnt,"with intertwiner multiplicity",tot, np.log2(tot))
