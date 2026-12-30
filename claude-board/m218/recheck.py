# M218: recheck of Lane B's M183 from its raw runs: covariance with mean subtracted (jackknife), mean of the score, lag-1 autocorrelation.
import glob,numpy as np,re,sys
rows={}
for f in sorted(glob.glob(sys.argv[1]+'/b*_c*.out')):
    m=re.search(r'b([\d.]+)_W(\d+)_L(\d+)_c\d+\.out',f); k=(float(m.group(1)),int(m.group(2)),int(m.group(3)))
    rows.setdefault(k,[]).append(np.loadtxt(f,ndmin=2))
for k in sorted(rows):
    d=np.vstack(rows[k]); D1=d[:,1]-d[:,2]; D2=d[:,3]-d[:,4]; n=len(D1); x=D1*D2
    cov=x.mean()-D1.mean()*D2.mean()
    jk=np.array([x[np.arange(n)!=i].mean()-D1[np.arange(n)!=i].mean()*D2[np.arange(n)!=i].mean() for i in range(n)])
    e=np.sqrt((n-1)/n*((jk-jk.mean())**2).sum()); Dm=(D1+D2)/2
    print(k,"n=%d meanD=%.3f(%.3f) Var=%.4f(%.4f) lag1=%.2f  sum|u|^2=W^3/2=%d  beta*W^3 rel. to (2.3,4): %.2f"%(n,Dm.mean(),Dm.std(ddof=1)/np.sqrt(n),cov,e,np.corrcoef(Dm[:-1],Dm[1:])[0,1],k[1]**3//2,k[0]*k[1]**3/(2.3*64)))
