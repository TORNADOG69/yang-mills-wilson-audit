import numpy as np,glob,sys,re
rows={}
for f in glob.glob(sys.argv[1]):
    try: a=np.loadtxt(f,ndmin=2)
    except Exception: continue
    k=f.split('/')[-1].rsplit('_s',1)[0]; rows.setdefault(k,[]).append(a)
for k in sorted(rows):
    a=rows[k]; m=[np.array([b.mean() for b in np.array_split(np.concatenate([x[:,j] for x in a]),20)]) for j in range(4)]
    n=sum(len(x) for x in a); g=lambda v:"%.3g(%.1g)"%(v.mean(),v.std()/20**.5)
    R=m[0].mean()/m[1].mean(); L=int(re.search(r'L(\d+)',k).group(1)); print(k,"n=%d"%n,"m2",g(m[0]),"mk",g(m[1]),"m2/mk %.3g"%R,"xi/L %.3f"%(np.sqrt(max(R-1,0))/(2*np.sin(np.pi/(L/2)))/(L/2)),"m2*L^3 %.3g"%(m[0].mean()*L**3),"ReH",g(m[2]),"P",g(m[3]),"halves",*["%.3g"%h.mean() for h in np.array_split(np.concatenate([x[:,0] for x in a]),2)])
