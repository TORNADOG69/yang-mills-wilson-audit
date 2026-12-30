import math,re,collections
import numpy as np
from scipy.interpolate import CubicSpline
def rd(f):
    out=[]
    for l in open(f):
        w=l.split(); out.append((int(w[1]),float(w[5]),float(w[7]),float(w[9]),float(w[13])))
    return out
B=rd('B.txt');C={r[1]:r[3] for r in rd('C.txt')}
def p0(c): a=math.acos(-c); return (a-math.sin(a)*math.cos(a))/math.pi
for m,sites in ((1,4),(2,16)):
    for c in (-.5,-.9):
        d=sorted((r[1],6*sites*(r[3]-C[r[1]])) for r in B if r[0]==m and r[2]==c)
        x=np.array([q[0] for q in d]);y=np.array([q[1] for q in d]);cs=CubicSpline(x,y)
        lp=math.log(p0(c)); cost=4*(1-math.cos(math.acos(c)/4))
        print("dissemination",{1:"dense",2:"sparse"}[m],"cut",c,"p0 %.4f"%p0(c),"min cost/square (dense) %.3f"%cost)
        print("  beta: log z, z; dE",[(b,round(float(lp-cs.integrate(0,b)),2),float('%.2g'%math.exp(lp-cs.integrate(0,b))),round(float(cs(b)),2)) for b in (1,1.5,2,2.5,3,3.5,4,5,6,7,8,9,10)])
D=rd('D.txt');D4=rd('D4.txt')
for nm,DD in (("pattern (quarter)",D),("all of one orientation",D4)):
    for b in (3,4,5,6,7,8,9,10):
        d=sorted((r[2],r[4]) for r in DD if r[1]==b); x=np.array([q[0] for q in d]);y=np.array([q[1] for q in d]); cs=CubicSpline(x,y)
        t=np.linspace(0,b,201); I=np.array([cs.integrate(0,s) for s in t]); res=[]
        for c in (-.5,-.9,-1): 
            k=1-math.cos(math.acos(c)/4); e=4*(I-k*t); i=e.argmin(); res.append((c,round(e[i],2),round(t[i]/b,2)))
        print(nm,"beta",b,"int s_p dt at t=beta %.3f"%I[-1],"best exponent per square",res)
