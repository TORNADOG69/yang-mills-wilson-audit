import numpy as np
for N in [64,128,200]:
  k=2*np.pi*(np.arange(N)+0.5)/N
  c=2-2*np.cos(k)
  S=c[:,None,None]+c[None,:,None]+c[None,None,:]
  print(N, -np.mean(np.log(S+4)), np.mean(np.log(c)))
