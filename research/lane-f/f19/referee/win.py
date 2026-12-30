from chk import *
fn,D,L=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); ws=[int(x) for x in sys.argv[4].split(',')]; sl=[int(x) for x in sys.argv[5].split(',')]
G,T,B,e=read(fn,D,L); l=Lat(D-1,L)
free=np.tile([1.,0,0,0],(l.N*(D-1),1)); Hf=hess(l,free);Df=Dmat(l,free)
fr={w:lowT(Hf,Df,window(l,w))[0][0] for w in ws if w<L}
print(fn,"free Dirichlet lowest",{w:round(x,3) for w,x in fr.items()},flush=True)
for s in sl:
    H=hess(l,T[s]);Dm=Dmat(l,T[s]); o=[]
    for w in ws:
        if w<L: o.append("w%d %.4f"%(w,lowT(H,Dm,window(l,w))[0][0]))
    print("slice",s,"torus(code) %.4f"%e[s]," Dirichlet:",*o,flush=True)
