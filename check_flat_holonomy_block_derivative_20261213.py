#!/usr/bin/env python3
"""Finite-difference check of the factor-two SU(2) flat-holonomy obstruction."""
from itertools import product
import numpy as np

I = np.array([1., 0, 0, 0])
J = np.array([0., 0, 1, 0])


def mul(a, b):
    return np.r_[a[0]*b[0]-a[1:]@b[1:],
                 a[0]*b[1:] + b[0]*a[1:] + np.cross(a[1:], b[1:])]


def inv(a):
    return a * [1, -1, -1, -1]


def step(x, mu, count=1):
    y = list(x)
    y[mu] += count
    return tuple(y)


def exp_axis(phi, index):
    result = np.cos(phi)*I
    result[index] = np.sin(phi)
    return result


def plaquette(z, n, theta, t):
    a = exp_axis(theta, 1)
    def link(x, mu):
        if mu == 0:
            return a
        if mu == 1:
            return exp_axis(t*np.cos(2*np.pi*x[2]/n), 2)
        return I

    def path(x, dirs):
        p = I
        for d in dirs:
            p = mul(p, link(x, d))
            x = step(x, d)
        return p

    def coarse(x, mu):
        mean = np.zeros(4)
        y = step(x, mu, 2)
        for r in product(range(2), repeat=4):
            dirs = [d for d in range(4) if r[d]]
            xr = tuple(v+w for v, w in zip(x, r))
            mean += mul(mul(path(x, dirs), path(xr, [mu, mu])),
                        inv(path(y, dirs)))
        return mean / np.linalg.norm(mean)

    x = (0, 0, z, 0)
    p = mul(coarse(x, 0), coarse(step(x, 0, 2), 1))
    return mul(mul(p, inv(coarse(step(x, 1, 2), 0))), inv(coarse(x, 1)))


def check():
    dt = 1e-5
    for theta in [0.031, 0.17]:
        a = exp_axis(theta, 1)
        a2 = mul(a, a)
        for n in [8, 16, 32, 64]:
            obs = []
            q = 2*np.pi/n
            for z in range(0, n, 2):
                deriv = (plaquette(z, n, theta, dt)
                         - plaquette(z, n, theta, -dt))/(2*dt)
                b = (np.cos(q*z)+np.cos(q*(z+1)))*(J+mul(mul(a, J), inv(a)))/2
                exact = mul(mul(a2, b), inv(a2))-b
                assert np.max(np.abs(deriv-exact)) < 1e-9
                obs.append(deriv[1:]@deriv[1:])
            ratio = np.sqrt(np.mean(obs))/(np.sqrt(2)*np.sin(np.pi/n))
            target = 2*abs(np.sin(2*theta)*np.cos(theta))/np.tan(np.pi/n)
            assert np.isclose(ratio, target, rtol=1e-9)
            assert np.linalg.norm(plaquette(0, n, 0., dt)-I) < 1e-12
            print(f"N={n:2d} theta={theta:.3f} ratio={ratio:.8f}")
    print("Passed 120 centered-difference comparisons and 8 RMS ratios.")


if __name__ == "__main__":
    check()
