import random, math
bad=0
for _ in range(20000):
    k=random.randint(1,30); lam=[1.0]+[random.random()**random.uniform(.2,5) for _ in range(k)]
    lam=[l*random.uniform(.5,3) for l in [1.0]]+lam[1:]; l0=max(lam)
    n=random.randint(1,20)
    G=lambda m: math.log(sum((l/l0)**m for l in lam))
    lz=lambda m: math.log(sum(l**m for l in lam))
    D=2*lz(n)-lz(2*n)
    if not (G(n)-1e-12<=D<=2*G(n)+1e-12): bad+=1
print("violations",bad)
