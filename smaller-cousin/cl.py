import numpy as np, itertools
def geo(d,L):
    N=L+1; surf={};free={}
    bd=lambda x,ex:any(x[k] in(0,L) for k in range(d) if k not in ex)
    sites=list(itertools.product(range(N),repeat=d))
    for x in sites:
        x=x[::-1]
        for m in range(d):
            if x[m]<L:
                if bd(x,(m,)): surf[(x,m)]=len(surf)
    for x in sites:
        x=x[::-1]
        for m in range(d):
            if x[m]<L and not bd(x,(m,)): free[(x,m)]=len(free)
    pl=[]
    e=lambda x,m:tuple(x[k]+(k==m) for k in range(d))
    for x in sites:
        for m in range(d):
            for k in range(m+1,d):
                if x[m]<L and x[k]<L:
                    w=.5**sum(x[j] in(0,L) for j in range(d) if j not in(m,k))
                    pl.append(([(x,m),(e(x,m),k),(e(x,k),m),(x,k)],w))
    return surf,free,pl
def forms(d,L):
    """returns F (pinned face form), rows C_s,C_f of the free plaquettes, index"""
    s,f,pl=geo(d,L); F=np.zeros((len(s),)*2); rs=[];rf=[];sg=[1,1,-1,-1];typ=[]
    for q,w in pl:
        a=np.zeros(len(s));b=np.zeros(len(f))
        for l,g in zip(q,sg):
            if l in s:a[s[l]]+=g
            else:b[f[l]]+=g
        if not b.any(): F+=w*np.outer(a,a)
        else: rs.append(a);rf.append(b);assert w==1
    return s,f,F,np.array(rs),np.array(rf)
def resid(rs,rf,keep):
    """min over a (columns keep) of |rs t + rf a|^2"""
    B=rf[:,keep]; u,sv,_=np.linalg.svd(B,full_matrices=False); u=u[:,sv>1e-9]; M=rs-u@(u.T@rs); return M.T@M
