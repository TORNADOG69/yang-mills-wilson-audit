"""Checks for Wilson-Gap-Free-No-Growth-Condition-DRAFT-2026-12-30.md: free-field angles; W=1 fails (slightly) for the one-plaquette SU(2) Hamiltonian at complex beta although its spectrum is fine."""
import numpy as np
for th in (.3,.8,1.2,1.5):
    M=.1*np.exp(-1j*th); k=np.linspace(0,np.pi,400); w=np.sqrt(M*M+4*np.sin(k/2)**2); print("theta",th,"arg omega in [%.4f, %.4f]"%(np.angle(w).min(),np.angle(w).max()))
n=40; j=np.arange(n)/2; A=np.diag(2*j*(j+1)); V=np.eye(n)-.5*(np.eye(n,k=1)+np.eye(n,k=-1))
for be in (2.,4.,8.):
    for y in (0,.3,.584):
        z=be+1j*y; H=(4/z)*A+z*V; e=np.linalg.eigvals(H); e=e[np.argsort(e.real)]; H0=H-e[0]*np.eye(n); print("beta",z,"Re gap %.3f"%(e[1]-e[0]).real,"lowest eigenvalue of Re(H-E0) with W=1: %.1e"%np.linalg.eigvalsh((H0+H0.conj().T)/2)[0])
