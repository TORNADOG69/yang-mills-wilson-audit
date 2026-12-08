import mpmath as mp

mp.mp.dps = 65
target_shift = mp.mpf(64) / 81
target_ratio = -mp.mpf(2776) / 405
target_mass = mp.mpf(3316) / 405
for b in ('0.08', '0.04','0.02'):
    beta = mp.mpf(b)
    ratio = mp.besseli(1,beta)
    a = [mp.besseli(n+1,beta)/ratio for n in range(15)]
    assert all(a[n] <= (beta/2)**n/mp.factorial(n+1) for n in range(1,15))
    def eig(N):
        m = mp.matrix([[a[i]**2*a[j]**2*sum((k+1)*a[k] for k in range(abs(i-j),i+j+1,2)) for j in range(N)] for i in range(N)])
        return list(mp.eigsy(m,eigvals_only=True))
    u = a[1]
    v2,v3,v8 = [eig(n) for n in (2,3,8)]
    rad = v8[-2] / v8[-1]
    shift = (v8[-2]-v2[-2])/u**10
    r6 = (rad/u**4-1+2*u**2-mp.mpf(2)*u**4/3)/u**6
    m6 = (-mp.log(rad/u**4)-2*u**2-mp.mpf(4)*u**4/3)/u**6
    beyond_spin_1 = (v8[-2]-v3[-2])/u**10
    assert abs(shift-target_shift) < 50*u**2
    assert abs(r6-target_ratio) < 50*u**2
    assert abs(m6-target_mass) < 50*u**2
    assert abs(beyond_spin_1) < 200*u**4
    print(*[mp.nstr(y,12) for y in (beta,shift,r6,m6,beyond_spin_1)])
