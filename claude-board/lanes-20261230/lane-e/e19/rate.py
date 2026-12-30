"""E19: first perturbative correction to t*m(t) for the stress tensor, x=g^2/(16 pi^2). c(g)=n_V/10+d_F N_f/20+n_V x(-2 C_A/9+7 T/36), T=sum T(R)."""
def row(n,CA,nV,dN,T,b0):
    c0=nV/10+dN/20; c1=nV*(-2*CA/9+7*T/36)/c0; print("%-22s c1 %+.3f  b0 %.3f  t m(t) = p %+.2f x^2"%(n,c1,b0,-2*b0*c1))
row("pure SU(2)",2,3,0,0,22/3); row("2 fund. flavours",2,3,4,1,22/3-4/3); row("10 fund. flavours",2,3,20,5,22/3-20/3); row("1 adjoint Dirac",2,3,3,2,22/3-8/3); row("2 adjoint Dirac",2,3,6,4,22/3-16/3); row("Maxwell",0,1,0,0,0); row("QED (1 flavour)",0,1,1,1,-4/3)
print("check: pure gauge c1/C_A = %.4f, literature -20/9 = %.4f; sign flips at T = 8 C_A/7 = %.3f"%(3*(-4/9)/.3/2,-20/9,16/7))
for a in (.1,.2,.3): print("alpha_s %.1f: excess of t m(t) over p: %.4f"%(a,65.19*(a/12.566)**2))
