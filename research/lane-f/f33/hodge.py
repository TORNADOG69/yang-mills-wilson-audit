import numpy as np
# decay of G0 curl^* p : p = heat weight at time l^2/16, torus 48^4 reduced: check |d^* G0 p| at distance r times r^3, and |p|^2 l^4
n=48;q=2*np.pi*np.arange(n)/n
c=[ (2-2*np.cos(q)).reshape([-1 if i==m else 1 for i in range(4)]) for m in range(4)]
lam=c[0]+c[1]+c[2]+c[3]
for l in (1,2,3,4):
    w=(1-lam/16)**(l*l); lz=lam.copy();lz[0,0,0,0]=1
    g=w/lz;g[0,0,0,0]=0;G=np.fft.ifftn(g).real
    D=np.roll(G,-1,0)-G
    print(l,"|p|^2 l^4",(w**2).mean()*l**4,"sup",abs(D).max(),"r^3|grad|",[round(max(abs(D[r,0,0,0]),abs(D[r//2,r//2,0,0]))*r**3,4) for r in (4,8,12,16)])
