from fractions import Fraction as F
import random

def mul(a, b):
    p = {}
    for (i, j), u in a.items():
        for (k, l), v in b.items():
            if i+j+k+l <= 4:
                ij = (i+k, j+l)
                p[ij] = p.get(ij, 0) + u*v
    return p

def plus(a, b, scale=1):
    return {k: a.get(k, 0)+scale*b.get(k, 0) for k in a.keys() | b.keys()}

def action_22(frames):
    z = {}
    for p, a, b, c, t in frames:
        x = {(2,0):F(a,2), (0,2):F(b,2), (1,1):F(c), (2,2):F(t,4)}
        minus_one_part = plus(plus({},x,-1),mul(x,x),F(1,2))
        z = plus(z,minus_one_part,p)
    return 4*plus(plus({},z,-1),mul(z,z),F(1,2)).get((2,2),0)

def predict(frames):
    mean = lambda f: sum(p*f(a,b,c,t) for p,a,b,c,t in frames)
    return (mean(lambda a,b,c,t:t) - mean(lambda a,b,c,t:a*b)
            + mean(lambda a,b,c,t:a)*mean(lambda a,b,c,t:b)
            - 2*(mean(lambda a,b,c,t:c*c)-mean(lambda a,b,c,t:c)**2))

rng = random.Random(186187)
for _ in range(384):
    w = [rng.randint(1,9) for i in range(rng.randint(2,9))]
    f = [(F(q,sum(w)),*(rng.randint(-12,12) for j in range(4))) for q in w]
    assert action_22(f) == predict(f)
# A translation-symmetric toy with anisotropy exchanged under a frame reflection.
for a in range(1,17):
    global_frames = [(F(1,2),s*a,s*a,0,0) for s in (-1,1)]
    independent_frames = [(F(1,4),s*a,t*a,0,0)
                          for s in (-1,1) for t in (-1,1)]
    assert action_22(global_frames) == -a*a
    assert action_22(independent_frames) == 0
print("PASS: 384 rational fourth derivative checks and 32 frame-dependence controls")
