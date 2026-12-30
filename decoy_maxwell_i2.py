"""Free Maxwell, same sources as the SU(2) runs: a = A(2)^2/(A(0)A(4)), forecast loss |P_D z|^2/A(0) for the box w=1, s=3."""
import sys; ns=sys.argv[1]; sys.argv=["x",ns]; sys.path.insert(0,".")
from maxwell_forecast_ratio_20261230 import *
a=F(1)**2/(F(0)*F(2)); l=PE(0,1,3)[0]/F(0); print("smearing",ns,"a=%.4f loss=%.4f a+kappa=%.4f A2/A4=%.2f"%(a,l,a+1-l,F(1)/F(2)))
