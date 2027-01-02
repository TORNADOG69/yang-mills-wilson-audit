import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from cl import *
d=int(sys.argv[1]); b=float(sys.argv[2]); f1,f2,f0=sys.argv[3:6]; L=4;h=2
def load(f):
    f=open(f,'rb'); nb,nl=np.fromfile(f,np.int32,2); return np.fromfile(f,float,nb*nb).reshape(nb,nb)
s,fr,F,rs,rf=forms(d,4); s2,fr2,F2,r2,g2=forms(d,2)
K2=load(f0);K2=(K2+K2.T)/2; 
def coext(s): # gauge modes basis of pinned links of small box
    si={}; 
    for (x,m) in s:
        for y in(x,tuple(x[k]+(k==m) for k in range(d))): si.setdefault(y,len(si))
    G=np.zeros((len(s),len(si)))
    for (x,m),i in s.items(): G[i,si[tuple(x[k]+(k==m) for k in range(d))]]+=1;G[i,si[x]]-=1
    return G
def pin(K):
    for r in RC: pass
def cut(K2,mode):
    if mode=='gi': # exact gauge invariance restored on each small box
        u,sv,_=np.linalg.svd(coext(s2),full_matrices=True);P=u[:,(sv>1e-9).sum():];P=P@P.T;K2=P@K2@P
    big=dict(s);loc=[]
    for o in itertools.product(range(2),repeat=d):
        row=[]
        for (x,m) in s2:
            y=(tuple(x[k]+h*o[k] for k in range(d)),m); big.setdefault(y,len(big)); row.append(big[y])
        loc.append(row)
    KT=np.zeros((len(big),)*2)
    for r in loc: KT[np.ix_(r,r)]+=K2
    nb=len(s); D=KT[nb:,nb:]; w=np.linalg.eigvalsh(D)
    rc={'gi':1e-6}.get(mode,mode if mode!='gi' else 0)
    S=KT[:nb,:nb]-KT[:nb,nb:]@np.linalg.pinv(D,hermitian=True,rcond=rc)@KT[nb:,:nb]
    return (S+S.T)/2,w
u,sv,_=np.linalg.svd(coext(s),full_matrices=True);P=u[:,(sv>1e-9).sum():]
Q=P.T@resid(rs,rf,np.ones(len(fr),bool))@P; w,v=np.linalg.eigh(Q); N=v[:,w<1e-9]; R=v[:,w>1e-9]
Ks=[P.T@((K+K.T)/2)@P for K in(load(f1),load(f2))]; Fp=b*P.T@F@P
print('d',d,'b',b,'fields',Q.shape[0],'blind (no free plaquette sees them)',N.shape[1],'informative',R.shape[1])
print(' blind: max |K4-F| %.4f'%max(abs(np.linalg.eigvalsh(N.T@(K-Fp)@N)).max() for K in Ks))
for mode in(1e-2,1e-3,1e-4,1e-6,'gi'):
    S,wd=cut(K2,mode); S=P.T@S@P
    ws,vs=np.linalg.eigh(S);W=vs/np.sqrt(ws); M=[W.T@K@W for K in Ks]; e,q=np.linalg.eigh(M[0]); tot=q[:,-1]@M[1]@q[:,-1]
    # informative: loss relative to cut on complement, faces removed. Schur out blind block is unnecessary: both vanish there
    Sr=R.T@(S-Fp)@R; ws,vs=np.linalg.eigh(Sr);W=vs/np.sqrt(ws);M=[W.T@(R.T@(K-Fp)@R)@W for K in Ks]; e,q=np.linalg.eigh(M[0]); c=[q[:,-j]@M[1]@q[:,-j] for j in(1,2,3)]
    print(' rcond',mode,'D eig small',np.round(np.sort(abs(wd))[[0,3]],6),'of',round(wd.max(),3),'n below 1e-4:',(abs(wd)<1e-4*wd.max()).sum(),'| full top x-check %.4f'%tot,'| faces removed, informative: top same %.4f x-check'%e[-1],np.round(c,4),'bottom %.4f'%e[0],' blind |S-F| %.4f'%abs(np.linalg.eigvalsh(N.T@(S-Fp)@N)).max(),'min eig cut %.4f'%(ws[0]/b))
