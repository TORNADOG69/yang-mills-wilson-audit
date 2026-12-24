import numpy as np, sys, importlib.util
sys.argv=[sys.argv[0],sys.argv[1],'0']
spec=importlib.util.spec_from_file_location('eqc','eq_constant.py')
src=open('eq_constant.py').read().split('w0=spectrum')[0]
ns={}; exec(src,ns)
K=ns['K']; spectrum=ns['spectrum']
w0=spectrum([[0,0,0]]*3); kappa=(2*K*np.sin(np.pi/K))**2/w0[w0>1e-9].min()
Eq=lambda w: 0.5*np.sqrt(np.clip(kappa*w,0,None)).sum(); E0=Eq(w0)
pts=[(np.pi,0,0),(np.pi,np.pi,0),(np.pi,np.pi,np.pi),(2,2,2),(np.pi/2,np.pi/2,np.pi/2),(1,1,1),(np.pi,np.pi/2,0)]
print(f"K={K}: abelian Cartan points c = (c1,c2,c3) along color e3; barrier lower bound sum|c| + W(c), with W = E_q(c) - E_q(0)")
for c in pts:
    w=spectrum([[0,0,c[0]],[0,0,c[1]],[0,0,c[2]]]); W=Eq(w)-E0
    print(f"  c={tuple(round(x,3) for x in c)}: W = {W:+.4f}, sum|c| = {sum(c):.4f}, sum|c|+W = {sum(c)+W:+.4f}, W/|c|^2 = {W/np.dot(c,c):+.4f}",flush=True)
