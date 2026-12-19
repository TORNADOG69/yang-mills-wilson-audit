import mpmath as mp, math
def aj(beta, jmax=40):
    I1 = mp.besseli(1, beta)
    return {n: mp.besseli(n + 1, beta) / I1 for n in range(1, jmax + 1)}
def weights(beta):
    a = aj(beta); u = a[1]
    Whp = sum(mp.mpf(n + 1)**(mp.mpf(7) / 3) * a[n] for n in a if n % 2 == 1 and n >= 3)
    Wi = sum(mp.mpf(n + 1)**(mp.mpf(7) / 3) * a[n] for n in a if n % 2 == 0)
    return u, Whp, Wi, a
def zmap(beta, x, Delta):
    u, Whp, Wi, _ = weights(beta); xs = x * math.exp(-Delta); z = {}
    for ty, xx in (('t', x), ('s', xs)):
        z[(ty, 'h')] = 2 * xx; z[(ty, 'hp')] = float(Whp / u) * xx; z[(ty, 'i')] = float(Wi / u) * xx
    return z
