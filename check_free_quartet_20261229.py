"""M178: quartet information difference I(P/4)-I(P/2) in the exact free lattice transfer (6 towers, k=0 removed)."""
import numpy as np
def info(W,P,j):
    p=4*np.sin(np.pi*np.arange(W)/W)**2
    u,c=np.unique(np.round(p,13),return_counts=True)
    s=(u[:,None,None]+u[None,:,None]+u[None,None,:]).ravel(); m=(c[:,None,None]*c[None,:,None]*c[None,None,:]).ravel()
    s,m=s[1:],m[1:]                         # drop k=0
    w=np.arccosh(1+s/2); x=w*(P/2-j); y=w*P/2
    # 1-rho^2 with rho=cosh x/cosh y : (sinh(y+x) sinh(y-x))/cosh^2 y
    lr=np.log1p(np.exp(-2*(y-x))*1.0) ; rho=np.exp(x-y)*(1+np.exp(-2*x))/(1+np.exp(-2*y))
    return 6*(m*-.5*np.log1p(-rho**2)).sum()
print("aspect W/P=1 and W/P=2 : W, I(P/4), I(P/2), difference, difference/P")
for asp in (1,2):
    for P in (8,16,32,64,128):
        W=asp*P
        if W>256: continue
        a,b=info(W,P,P//4),info(W,P,P//2); print(asp,W,"%.4f %.4f %.4f %.5f"%(a,b,a-b,(a-b)/P))
print("fixed h=2,4 (shorter separation NOT diverging), W=P: difference/P^3")
for h in (2,4): print(h,["%.4f"%((info(P,P,h)-info(P,P,P//2))/P**3) for P in (16,32,64,128)])
