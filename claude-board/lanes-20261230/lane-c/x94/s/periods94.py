import sys; sys.path.insert(0,"<home>")
import numpy as np, io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import ident94 as I
    from seq94b import softchain
T,Om,sp=softchain(6,0.15); I.Om=Om; o=np.arange(6)-2.5
for H in [6,10,24,40]:
    r=I.run(T,o,1,H,2,2)
    print(f"H={H}: |D_N(P_E)-D(P_A)|/|D| = {r['relDE_vs_DA']:.2e};  |L_near - (M_N-L_N)|/|M-L| = {r['relL_vs_ML']:.2e};  |E_N - Bnear|/|Bnear| = {r['relE_vs_Bnear']:.2e}")
