# zeros of the bubble Pi(p;w) in the right half plane w, for real p: winding number on a contour around {Re w>0} minus [0,4]
import numpy as np
M=512; k=2*np.pi*(np.arange(M)+.5)/M; c0,c1=np.meshgrid(k,k,indexing='ij')
def a(x,y): return 2*np.cos(x)+2*np.cos(y)
eps=.12  # distance from the cut (grid sum is accurate for eps*M>>4)
R=40
t=np.linspace(0,1,160)
def seg(z0,z1,n): return z0+(z1-z0)*np.linspace(0,1,n,endpoint=False)
C=np.concatenate([seg(eps*1j,4+eps*1j,160),4+eps*np.exp(1j*np.linspace(np.pi/2,-np.pi/2,60,endpoint=False)),seg(4-eps*1j,-eps*1j,160),seg(-eps*1j,-R*1j,300),R*np.exp(1j*np.linspace(-np.pi/2,np.pi/2,80,endpoint=False)),seg(R*1j,eps*1j,300)])
ps=[(i*np.pi/6,j*np.pi/6) for i in range(7) for j in range(i+1)]
worst=0; out=[]
A=a(c0,c1).ravel()
import sys
part=int(sys.argv[1]); 
for n,(p,q) in enumerate(ps):
    if n%4!=part: continue
    B=a(c0+p,c1+q).ravel(); h,xe,ye=np.histogram2d(A,B,bins=90,range=[[-4,4],[-4,4]],weights=None)
    wa=np.histogram2d(A,B,bins=90,range=[[-4,4],[-4,4]],weights=A)[0]; wb=np.histogram2d(A,B,bins=90,range=[[-4,4],[-4,4]],weights=B)[0]
    m=h>0; h_,x,y=h[m]/M**2,wa[m]/h[m],wb[m]/h[m]
    P=np.array([(h_/((w-x)*(w-y))).sum() for w in C]); ph=np.unwrap(np.angle(P)); wind=(ph[-1]+np.angle(P[0]/P[-1])-ph[0])/(2*np.pi)
    dst=abs(C-np.clip(C.real,-4,4)); out.append((p/np.pi,q/np.pi,round(wind,3),round(np.abs(np.diff(ph)).max(),2),np.abs(P).min()))
    print('p=(%.3f,%.3f)pi  zeros %.3f  max phase step %.2f'%out[-1][:4],flush=True)
