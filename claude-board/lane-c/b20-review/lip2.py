import numpy as np
w=0.1; R=np.pi+w
a=np.linspace(1e-3,R,500)[:,None,None]; b=np.linspace(1e-3,R,500)[None,:,None]; ph=np.linspace(0,np.pi,400)[None,None,:]
num=np.sqrt(a**2+b**2-2*a*b*np.cos(ph))
c=np.cos(a/2)*np.cos(b/2)+np.sin(a/2)*np.sin(b/2)*np.cos(ph)
den=2*np.arccos(np.clip(c,-1,1))
r=np.where(den>1e-6,num/np.maximum(den,1e-12),0)
i=np.unravel_index(np.argmax(r),r.shape)
print("global sup ratio",r.max(),"at |u|,|v|,phi",a.ravel()[i[0]],b.ravel()[i[1]],ph.ravel()[i[2]])
print("local (R/2)/sin(R/2)",(R/2)/np.sin(R/2))
lam=4*np.sin(np.pi/8)**2; f=2.1*np.sqrt(2/lam)
print("lam",lam,"factor",f,"r<",lam/12/(1+f))
