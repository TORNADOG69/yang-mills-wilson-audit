# M170: independent checks of CutDensity's multiplier identities (written without Astra's check_cut_density.py).
import numpy as np
rng=np.random.default_rng(7); worst=[0,0,0,0]
for _ in range(3000):
    k=rng.uniform(-np.pi,np.pi,3); d=np.exp(1j*k)-1; s=float((abs(d)**2).sum())
    # (a) 4D curl projector, components 12,13, integrated over the time frequency t
    ts=np.linspace(-np.pi,np.pi,20001)[:-1]; dens=1/(s+2-2*np.cos(ts)); integ=dens.mean()
    m=np.sqrt(s*(s+4)); worst[0]=max(worst[0],abs(integ-1/m)*m)
    P=np.array([[abs(d[0])**2+abs(d[1])**2, d[1]*np.conj(d[2])],[d[2]*np.conj(d[1]), abs(d[0])**2+abs(d[2])**2]])
    w=d[1:]; C=(abs(d[0])**2*np.eye(2)+np.outer(w,np.conj(w)))/m
    worst[1]=max(worst[1],abs(np.linalg.det(C)-abs(d[0])**2/(s+4))/(abs(d[0])**2/(s+4)+1e-300))
    # (b) extension A_sp(t)=rho^|t| u, A_0(t)=(rho^|t+1|-rho^|t|) d*u/s ; energy of temporal curls d0 A_i - d_i A_0 summed over t
    rho=(s+2-m)/2; u=np.array([0,*(rng.normal(size=2)+1j*rng.normal(size=2))])
    T=np.arange(-400,401); Asp=np.outer(rho**abs(T),u); A0=(rho**abs(T+1)-rho**abs(T))*(np.conj(d)@u)/s
    curl=(np.roll(Asp,-1,0)-Asp)-np.outer(A0,d)          # forward time difference minus spatial gradient of A_0
    E=(abs(curl[:-1])**2).sum()
    # spatial curls of each slice: |d ^ A_sp|^2 = |d|^2|A|^2 - |d.A|^2 per slice
    Es=sum((s*np.vdot(a,a)-abs(np.conj(d)@a)**2).real for a in Asp)
    uperp=u-d*(np.conj(d)@u)/s
    worst[2]=max(worst[2],abs(E+Es-m*np.vdot(uperp,uperp).real)/(m*np.vdot(uperp,uperp).real))
    q=m*(np.eye(2)-np.outer(w,np.conj(w))/s); worst[3]=max(worst[3],abs(np.linalg.det(q)-(s+4)*abs(d[0])**2)/((s+4)*abs(d[0])**2))
print("rel. errors: time integral 1/sqrt(s(s+4)) %.1e, det C %.1e, extension energy m|u_perp|^2 %.1e, det q %.1e"%tuple(worst))
