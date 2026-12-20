import mpmath as mp
mp.mp.dps=30
G=mp.gamma(1.5); gl=lambda a: mp.gammainc(1.5,0,a); gu=lambda a,b: mp.gammainc(1.5,a,b)
k=mp.mpf(10)
best=(0,0,0)
for a in [x/20 for x in range(1,40)]:
  for b in [x/10 for x in range(5,60)]:
    if b<=a: continue
    pa=mp.sqrt(1-a/(2*k))*gl(a)/G; pb=mp.sqrt(0.5)*gu(b,k)/G
    v=pa*pb*(b-a)**2
    if v>best[0]: best=(v,a,b)
print("c1 (Var s >= c1 for kappa>=10; Vpar>=c1/kappa^2):",best)
# Vperp = E[(s/k)(2-s/k)]/3 >= (1/(3k)) E[s; s<=k] >= (1/(3k)) (1/sqrt2) int_0^k e^-s s^{3/2}/G
cp=mp.sqrt(0.5)*mp.gammainc(2.5,0,k)/G/3
print("Vperp >= cp/kappa, cp=",cp, " so min(Vpar,Vperp)>=c1/kappa^2 when kappa>=c1/cp:",best[0]/cp)
# free energy constants
lnb=mp.log(2/(3*mp.pi)); c_low=4.5-4.5*mp.log(mp.mpf(3)/32)-3*lnb
print("lower: f>=6b-4.5logb-",c_low,"(+3log(1-d^2/5)+O(logb/N))")
c_up=-0.5*3*mp.log(2/mp.pi)
print("upper: f<=6b-4.5(1-1/L)logb -",c_up,"(1-1/L)")
C=c_low+0.06+1-c_up
best=min(((C-4.5*mp.log(1-s))/(6*s),s) for s in [x/100 for x in range(5,99)])
print("E d <= Cd/beta, Cd=",best, " (+ 0.75 logb/(s L beta))")
