import numpy as np,sys
sys.path.insert(0,'lane-d/d42'); from rd import loadb
R='lane-d/d42-raw'
for fn in sys.argv[1:]:
    pc,jc,C,E,mF,vF,nb=loadb(f'{R}/{fn}')
    n=int(fn.split('_')[1][1:])
    nl=len(pc)//4; lc=pc[::4]; C=C.reshape(nl,4,-1,3); E=E.reshape(nl,4,-1,3); mF=mF.reshape(nl,4)
    ax=(lc==-1)
    dist=np.sqrt(np.where(ax[:,None,:],0,((jc[None,:,:]-lc[:,None,:])/2.0)**2).sum(2))
    M2im=(C[:,1:]**2).sum((1,3))-(E[:,1:]**2).sum((1,3))
    own_near=np.zeros_like(dist,bool); own_far=np.zeros_like(dist,bool)
    for L in range(nl):
        mu=int(np.where(ax[L])[0][0])
        for j in range(len(jc)):
            c=jc[j]
            if c[mu]%2==1 and all(c[m]==lc[L][m] for m in range(4) if m!=mu):
                if c[mu]==1: own_near[L,j]=True
                elif c[mu]==2*n+1: own_far[L,j]=True
    con=dist<1
    other=con&~own_near&~own_far
    f=lambda m: np.sqrt(max(0,M2im[m].mean()))
    print(fn,"contact pairs",con.sum(),"own near",own_near.sum(),"own far",own_far.sum())
    print("  rms Im grad: all contact %.4f | own-near %.4f | own-far %.4f | other contact %.4f"%(f(con),f(own_near),f(own_far),f(other)))
    # explicit term magnitude: for own near link (left mult at start): d E[F_b]/d eps_a = E[(tau_a P)_b]; with E[P]=(p0,p): (tau_a P)_b = p0 delta_ab + eps_abc p_c
    print("  mean Re E[line] %.4f  (explicit d/deps of own near link has Im-block norm ~ sqrt(3)*|E Re| = %.4f)"%(mF[:,0].mean(), np.sqrt(3)*np.abs(mF[:,0]).mean()))
    # Cov block for own far: is it ~ -E[P] delta?
    idx=np.argwhere(own_far)[:3]
    for L,j in idx: print("   own-far Cov Im block diag", np.round([C[L,b,j,b-1] for b in (1,2,3)],4), "E Re line", round(mF[L,0],4))
    idx=np.argwhere(own_near)[:3]
    for L,j in idx: print("   own-near Cov Im block diag", np.round([C[L,b,j,b-1] for b in (1,2,3)],4))
