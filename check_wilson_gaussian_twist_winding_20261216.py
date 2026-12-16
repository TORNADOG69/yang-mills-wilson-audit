"""Check the winding filter on h=1+Q_n[0,0], a proxy, not the 45x45 fiber."""
import itertools
import numpy as np
pi = np.pi
trans = np.array(list(itertools.product((0., pi), repeat=3)))
def make_f(L):
    a = np.arange(-(L//2), L-L//2)
    offsets = 2*pi*np.array(list(itertools.product(a, repeat=4)))
    principal = np.argmin(np.sum(offsets**2,axis=1))
    keep = np.arange(len(offsets)) != principal
    def f(x):
        k = np.column_stack([np.repeat(x, len(trans)), np.tile(trans, (len(x),1))])
        k = (k + pi) % (2*pi) - pi
        p = k[:,None,:]+offsets[None,:,:]
        g = (np.sinc(p/(2*pi))/np.sinc(p/(2*pi*L)))**2
        w = g.prod(axis=-1)[...,None]*g
        t= np.sum((2*L*np.sin(p/(2*L)))**2,axis=-1)
        R=np.sum(w[:,keep]/t[:,keep,None],axis=1)
        w0=w[:,principal]; t0=t[:,principal]
        U=w0+t0[:,None]*R
        d=4*np.sin(k/2)**2
        H=1/g[:,principal].prod(axis=-1)-np.sum(d*R/(w0*U),axis=1)
        Q00=t0/U[:,0]-d[:,0]/(U[:,0]**2*H)
        return np.log1p(Q00).reshape(len(x),len(trans)).mean(axis=1)
    return f

errors=np.zeros(3); total=0
for L in (1,2,4):
    f=make_f(L)
    N=256
    coeff=np.fft.fft(f(2*pi*np.arange(N)/N))/N
    u=np.rint(np.fft.fftfreq(N)*N).astype(int)
    for M in (2,3,5,8):
        keep=(u%M==0)
        r=u[keep]//M; c=coeff[keep]
        for theta in (0.11,0.99,2.36,pi):
            e=np.exp(1j*r*theta)
            fx=lambda angle: np.mean(f((2*pi*np.arange(M)+angle)/M))
            mid=fx(theta)
            h=0.0005
            vals=[mid,(fx(theta+h)-fx(theta-h))/(2*h),(fx(theta+h)+fx(theta-h)-2*mid)/h**2]
            pred=[np.sum(c*e*(1j*r)**j).real for j in range(3)]
            errors=np.maximum(errors,np.abs(np.array(vals)-pred))
            total+=1
print(total,'twisted checks; max value/first derivative/second derivative errors',errors)
assert np.all(errors < [1e-11, 1e-6, 5e-7])
