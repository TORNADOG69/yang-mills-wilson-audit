# M204: leftover rate from Lane F's undressed tame bound (F9 eq. 3). mu_max = max_x (x - S_tame(x)).
import math
u=0.24019
qmc={0.34:.00787,0.35:.00963,0.36:.01186,0.37:.01476}   # F9 Monte Carlo (N, not certified)
def S(x,up,q):
    r=2**(1/3)*(u/up)*(math.exp(x)/(1-3*q))**2
    if r>1: return float('inf')
    return 48*u**6*math.exp(12*x)+3*(q-4*up**6*(1-3*q)**12)*r**10
best=None
for up,q in qmc.items():
    for i in range(1,800):
        x=i*1e-4; s=S(x,up,q); m=x-s
        if best is None or m>best[0]: best=(m,x,up,q,s)
print("F9 Monte Carlo q: mu_max=%.5f at x=%.4f u%s=%.2f q=%.5f (S=%.5f)"%(best[0],best[1],"'",best[2],best[3],best[4]))
# with q at the certification target q(.35)=.0105
for q in (.0100,.0105,.0110):
    b=max(((x*1e-4-S(x*1e-4,.35,q)),x*1e-4) for x in range(1,800)); print("u'=.35, q=%.4f: mu_max=%.5f at x=%.4f"%(q,b[0],b[1]))
# spin-1 sheets: M196 corrected ~1e-4 per link at x=0, times ~e^{12x}
b=best; s1=1e-4*math.exp(12*b[1]); print("spin-1 sheet cost ~%.5f at x=%.4f -> mu ~ %.5f"%(s1,b[1],b[0]-s1))
# heuristic true sum (F9 sec 4: rest ~ .0015 at small x; scale like links ~ e^{16x})
h=max(((x*1e-4-(48*u**6*math.exp(12*x*1e-4)+.0015*math.exp(16*x*1e-4)+1e-4*math.exp(12*x*1e-4))),x*1e-4) for x in range(1,1500))
print("heuristic true sum (G): mu_max=%.4f at x=%.4f"%h)
