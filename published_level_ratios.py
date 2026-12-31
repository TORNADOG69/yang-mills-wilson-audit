# SU(2) Wilson action, numbers copied from hep-th/9812187 (Teper 1998), Table 10. Fits by weighted least squares.
import numpy as np
T=[(2.2,.467,.010,1.44,.08,2.76,.45),(2.3,.3687,.0022,1.216,.023,1.94,.08),(2.4,.2686,.0021,.959,.020,1.487,.033),(2.4,.2660,.0021,.936,.023,1.520,.030),
(2.5,.1834,.0026,.660,.022,1.028,.027),(2.5,.1881,.0028,.723,.023,1.051,.026),(2.5,.187,.012,.70,.04,.99,.04),(2.6,.1326,.0030,.51,.03,.73,.04),(2.7,.1005,.0020,.39,.03,.55,.03),(2.85,.0636,.0012,.229,.012,.353,.016)]
T=np.array(T);b,s,ds,m0,d0,m2,d2=T.T
rat=lambda a,da,c,dc:(a/c,a/c*np.hypot(da/a,dc/c))
def fit(x,y,dy,deg):
    X=np.vander(x,deg+1,increasing=True)/dy[:,None];C=np.linalg.inv(X.T@X);p=C@X.T@(y/dy);return p,np.sqrt(np.diag(C)),((X@p-y/dy)**2).sum(),len(y)-deg-1
for name,(y,dy) in {'m0/rs':rat(m0,d0,s,ds),'m2/rs':rat(m2,d2,s,ds),'m2/m0':rat(m2,d2,m0,d0)}.items():
    print(name,' '.join('%.2f:%.2f(%.2f)'%z for z in zip(b,y,dy)))
    for lab,sel in (('beta>=2.2',b>2.1),('beta>=2.3',b>2.25),('beta>=2.4',b>2.35)):
        out=[]
        for deg in (0,1):
            p,e,c,nd=fit((s**2)[sel],y[sel],dy[sel],deg);out.append(' + '.join('%.2f(%.2f)%s'%(p[i],e[i],'' if i==0 else ' a^2 sigma') for i in range(deg+1))+'  chi2/dof %.1f/%d'%(c,nd))
        print('   ',lab,'| const:',out[0],'| linear:',out[1])
lnL=lambda x:51/121*np.log(x)-3*np.pi**2/11*x
bb=[2.3,2.4,2.5,2.6,2.7,2.85];ss=[];es=[]
for x in bb: w=1/ds[b==x]**2;ss.append((w*s[b==x]).sum()/w.sum());es.append(w.sum()**-.5)
print('step factor of 1/(a sqrt sigma) against the two-loop formula: beta1->beta2, ln measured, error, ln two-loop, difference')
for i in range(5): print(bb[i],bb[i+1],'%.3f %.3f %.3f %.3f'%(np.log(ss[i]/ss[i+1]),np.hypot(es[i]/ss[i],es[i+1]/ss[i+1]),lnL(bb[i])-lnL(bb[i+1]),np.log(ss[i]/ss[i+1])-(lnL(bb[i])-lnL(bb[i+1]))))
print('total 2.3->2.85: %.3f vs %.3f'%(np.log(ss[0]/ss[-1]),lnL(2.3)-lnL(2.85)))
