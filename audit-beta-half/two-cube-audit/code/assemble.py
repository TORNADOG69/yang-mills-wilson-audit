# Independent (non-interval, 50-digit) re-assembly of Dot's bound using census.py pins.
import mpmath as mp, sys, json
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from census import run, r
mp.mp.dps = 50

def z2(beta):
    return mp.nsum(lambda n: r(beta, int(n))**4, [0, 80])

def bound(beta):
    beta = mp.mpf(beta)
    pairs, pin = run(beta)
    c0 = lambda b: 2*mp.besseli(1, b)/b
    D2 = (c0(2*beta)/c0(beta)**2)**4 * z2(2*beta)/z2(beta)**2
    hs = [p*D2 for p in pin]
    r1 = r(beta, 1)
    A = r1**4*(D2-1)
    G2 = 1 + 2*min(A, mp.sqrt(hs[0])) + sum(hs)
    # check r_n <= r1^n
    ok = all(r(beta, n) <= r1**n for n in range(1, 40))
    ratio_ok = all(mp.besseli(k+1, beta)/mp.besseli(k, beta) <= r1 for k in range(1, 40))
    return dict(beta=str(beta), z2=mp.nstr(z2(beta), 15), D2=mp.nstr(D2, 15), pins=[mp.nstr(p, 12) for p in pin],
                hs=[mp.nstr(h, 12) for h in hs], r1=mp.nstr(r1, 15), A=mp.nstr(A, 12), G2=mp.nstr(G2, 15),
                Z3=mp.nstr(z2(beta)**2*G2, 15), rn_le_r1n=ok, adjacent_ratio_le_r1=ratio_ok,
                # What the bound would be if the isolated n=1 cycle mean improvement were dropped is in census variant
                )

if __name__ == "__main__":
    for b in ['1', '1.2', '1.24']:
        print(json.dumps(bound(b)))
