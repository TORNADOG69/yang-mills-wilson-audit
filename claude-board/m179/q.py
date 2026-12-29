import math
for N in (2,3):
    p=16*math.pi**2
    b0=11*N/3/p; b1=34*N*N/3/p**2; b2=(-366.2*N**3+1433.8*N-2143/N)/p**3
    q=(b1**2-b0*b2)/(2*b0**3); beta_over_g2=2*N
    c=1/(2*b0*beta_over_g2); k=b1/(2*b0**2)
    print(N,"q=%.4f r=2N q=%.4f c=%.5f k=%.5f pi/2c=%.5f"%(q,2*N*q,c,k,math.pi/2/c))
# horn half-width at Re beta = x, A=0 and A=0.4
import cmath
c=3*math.pi**2/11;k=51/121
for A in (0,0.334,0.5):
  for x in (3,6,20,100):
    lo,hi=0,2
    for _ in range(60):
        y=(lo+hi)/2; b=complex(x,y); v=k*cmath.phase(b)-c*y-A*y/abs(b)**2
        (lo,hi)=(y,hi) if abs(v)<math.pi/2 else (lo,y)
    # mass phase with r=0.333
    b=complex(x,lo); M=b**k*cmath.exp(-c*b)*(1+0.333/b)
    print("A=%.3f x=%g half-width=%.5f  arg M at edge=%.5f (pi/2=%.5f)"%(A,x,lo,abs(cmath.phase(M)),math.pi/2))
