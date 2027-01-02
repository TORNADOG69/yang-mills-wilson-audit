import collections,math
d={}
for l in open('out.txt'):
    a=l.split()
    if len(a)==6: d[(int(a[0]),int(a[1]),round(float(a[2]),2),int(a[3]))]=(float(a[4]),float(a[5]))
def integ(f,b0=.7):
    # trapezoid from b0 (integrand 0 there, strong coupling) ; returns {beta:(val,err)}
    out={};v=0;e2=0;bs=sorted(f);pb=b0;pf=(0,0);r=None
    for i,b in enumerate(bs):
        y,e=f[b]
        if i and abs(b-pb-.1)>1e-6: break
        v+=(b-pb)*(y+pf[0])/2; 
        out[b]=(v,math.sqrt(e2+(0.05*e)**2)); e2+=(.1*e)**2; pb,pf=b,(y,e)
    return out
def z(n):
    f={}
    for (T,S,b,t) in list(d):
        if (T,S,t)==(n,2*n,0) and (2*n,2*n,b,0) in d:
            p,q=d[(T,S,b,0)],d[(2*n,2*n,b,0)]; f[b]=(2*p[0]-q[0],math.hypot(2*p[1],q[1]))
    return f
def A(s):
    f={}
    for (T,S,b,t) in list(d):
        if (T,S,t)==(s,s,1) and (s,s,b,0) in d:
            p,q=d[(s,s,b,1)],d[(s,s,b,0)]; f[b]=(q[0]-p[0],math.hypot(p[1],q[1]))
    return f
if __name__=="__main__":
    Z={n:integ(z(n),{2:.7,3:1.3,4:1.8}[n]) for n in (2,3,4) if z(n)}
    AA={s:integ(A(s)) for s in (2,3,4) if A(s)}
    print("beta   "+"  ".join(f"z({n}) +-      " for n in Z)+"  ".join(f"A({s}) +-     " for s in AA))
    for b in sorted(set().union(*[set(x) for x in list(Z.values())+list(AA.values())])):
        print(f"{b:.1f}  "+"  ".join((f"{Z[n][b][0]:6.3f} {Z[n][b][1]:.3f}" if b in Z[n] else " "*12) for n in Z)+"  | "+"  ".join((f"{AA[s][b][0]:6.3f} {AA[s][b][1]:.3f}" if b in AA[s] else " "*12) for s in AA))
