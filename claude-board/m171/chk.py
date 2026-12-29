import numpy as np
N=48
k=2*np.pi*(np.arange(N)+0.5)/N
K1,K2,K3=np.meshgrid(k,k,k,indexing='ij')
d1=np.exp(1j*K1)-1; d2=np.exp(1j*K2)-1; d3=np.exp(1j*K3)-1
s=abs(d1)**2+abs(d2)**2+abs(d3)**2
m=np.sqrt(s*(s+4))
print("mean log det C", np.mean(np.log(abs(d1)**2/(s+4))), " -mean log det q", -np.mean(np.log((s+4)*abs(d1)**2)))
# compression of C to r^3 cube, via real-space kernel
Nk=64
k=2*np.pi*np.arange(Nk)/Nk
K1,K2,K3=np.meshgrid(k,k,k,indexing='ij')
d1=np.exp(1j*K1)-1; d2=np.exp(1j*K2)-1; d3=np.exp(1j*K3)-1
s=abs(d1)**2+abs(d2)**2+abs(d3)**2; s[0,0,0]=1e-30
m=np.sqrt(s*(s+4))
C=np.zeros((2,2)+s.shape,complex)
w=[d2,d3]
for a in range(2):
  for b in range(2):
    C[a,b]=((abs(d1)**2)*(a==b)+w[a]*np.conj(w[b]))/m
C[:,:,0,0,0]=0
ker=np.fft.ifftn(C,axes=(2,3,4))  # ker[a,b,x] = int C e^{ikx}
target=np.mean(np.log(np.clip(abs(d1)**2/(s+4),1e-300,None)[1:,:,:]))
for r in [2,3,4,5,6]:
  idx=[(x,y,z) for x in range(r) for y in range(r) for z in range(r)]
  n=len(idx); M=np.zeros((2*n,2*n),complex)
  for i,p in enumerate(idx):
    for j,q in enumerate(idx):
      dx=tuple((np.array(p)-np.array(q))%Nk)
      M[2*i:2*i+2,2*j:2*j+2]=ker[:,:,dx[0],dx[1],dx[2]]
  ev=np.linalg.eigvalsh((M+M.conj().T)/2)
  print(r, np.sum(np.log(ev))/r**3, "min ev",ev.min(), "max", ev.max())
print("int log det C approx", np.mean(np.log(abs(d1[1:])**2/(s[1:]+4))))
