import numpy as np, glob, re
res={}
for fn in sorted(glob.glob('/home/claude/laned/d27/f_L*_b*_h*.txt')):
    Lc,b,h=re.findall(r'f_L(\d+)_b([\d.]+)_h(\d)',fn)[0]; Lc=int(Lc)
    R=[]
    for l in open(fn):
        if not l.startswith('M'): continue
        a=l.split('|'); h1=list(map(float,a[0].split()[1:])); rest=a[1].split(); 
        i=rest.index('D'); G=list(map(float,rest[:i])); D=list(map(float,rest[i+1:i+5])); X=float(rest[i+6])
        R.append(h1+G+D+[X])
    R=np.array(R)
    if len(R)<50: continue
    R=R[len(R)//5:]; N=Lc**4; n=len(R)
    m=R.mean(0); nb=10; bl=np.array_split(R,nb); e=np.array([x.mean(0) for x in bl]).std(0)/np.sqrt(nb-1)
    P,cP,mag=m[0],m[1],m[2]; Mk=m[3:19]; G=m[19:19+Lc//2]
    res[(Lc,float(b),int(h))]=(P,cP,Mk[0]/N,Mk[15]/N,e[3+15]/N,G,e[19:19+Lc//2])
for b in (2.5,4.0,5.0,6.0,10.0):
    for Lc in (4,6,8):
        for h in (0,1):
            if (Lc,b,h) in res:
                P,cP,m0,ms,mse,G,Ge=res[(Lc,b,h)]
                print(f"beta {b:4} Lc {Lc} {'hot ' if h else 'cold'}: P {P:.4f} cornerP {cP:.4f} ferro m^2 {m0:.4f} staggered m^2 {ms:.4f}({mse:.4f})  G(r)= "+" ".join(f"{g:+.4f}({ge:.4f})" for g,ge in zip(G,Ge)))
