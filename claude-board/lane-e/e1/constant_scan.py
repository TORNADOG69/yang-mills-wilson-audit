import numpy as np
def pts(r,h,n=3000):
    a=np.tanh(np.pi*r/4/h); b=a*a; be=b/(1-b)**2; q=.25
    s0=(q-be)/(q+be); c0=np.sqrt(max(1-s0**2,0))
    y=(np.arange(n)+.5)/n*30
    ch=np.cosh(y); k=(ch*(be+q)+(be-q))/2
    om=(np.sqrt(1+4*k)-1)/(2*k); z=np.sqrt(np.maximum(1-om,0))
    return 2*h/np.pi*np.log((1+z)**2/om), c0/(ch-s0)/np.pi*(30/n)
best=(0,)
for h in np.linspace(.1,.5,41):
    for r in np.linspace(.02,.6,59):
        x,d=pts(r,h); w=d.sum(); A=2*np.sqrt(max(.25-h*h,0))
        lo,hi=0,.6
        for _ in range(30):
            M=(lo+hi)/2
            if A*M*(1-w)+(d*np.maximum(x,M)).sum()>M*(1+1e-9): lo=M
            else: hi=M
        if lo>best[0]: best=(lo,h,r,w)
print(best)
