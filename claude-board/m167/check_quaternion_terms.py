# M167: Re(q1 q2 q3 q4) for quaternions q_i = sum_a x_{i,a} e_a is a sum of exactly 64 monomials x_{1a}x_{2b}x_{3c}x_{4d} with coefficients +-1.
import itertools
# quaternion basis multiplication: e0=1, e1=i, e2=j, e3=k ; table gives (sign, index)
tab={}
for a in range(4):
    for b in range(4):
        if a==0: tab[a,b]=(1,b)
        elif b==0: tab[a,b]=(1,a)
        elif a==b: tab[a,b]=(-1,0)
        else:
            c=6-a-b; s=1 if (a,b) in [(1,2),(2,3),(3,1)] else -1; tab[a,b]=(s,c)
terms={}
for idx in itertools.product(range(4),repeat=4):
    s,c=1,0
    for t in idx:
        s2,c=tab[c,t]; s*=s2
    if c==0: terms[idx]=s
print("monomials in Re(q1q2q3q4):",len(terms)," coefficients in {+1,-1}:",set(terms.values()))
# each choice of three indices fixes the fourth
from collections import Counter
print("max monomials per choice of the first three indices:",max(Counter(k[:3] for k in terms).values()))
