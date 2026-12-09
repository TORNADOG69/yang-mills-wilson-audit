"""Numerical controls for the finite-box Hamiltonian-scaling note.

python check_hamiltonian_rotor_20261210.py
The interacting diagnostic activates one spatial face. The uniform-action
theorem and its full-band projections are justified analytically in the note.
"""
from fractions import Fraction
from itertools import combinations, product

import numpy as np
from scipy.linalg import eigh, expm
from scipy.special import ive


def check_free_band():
    # Enumerate faces as unoriented edge sets with positive-direction edge IDs.
    length = 5

    def step(x, axis):
        return tuple((v + (k == axis)) % length for k, v in enumerate(x))

    faces = {
        frozenset(((x, i), (x, j), (step(x, i), j), (step(x, j), i)))
        for x in product(range(length), repeat=3)
        for i, j in combinations(range(3), 2)
    }
    edge = ((0, 0, 0), 0)
    incident = sum(edge in face for face in faces)
    assert len(faces) == 375 and incident == 4
    assert all((p ^ q) not in faces for p, q in combinations(faces, 2))
    # Each s_p has squared Haar norm 1/4, D V=6V, D_e=3/2 when e in p.
    coefficient = incident * Fraction(1, 4) * Fraction(3, 2) / 6**2
    assert coefficient == Fraction(1, 24)
    print(f"Free physical band: {len(faces)} face states, {incident} through e,"
          f" quadratic vacuum coefficient {coefficient}.")


def one_face(beta, tau, max_label):
    # Physical characters of the face holonomy form an orthonormal basis
    # in this invariant subspace. Each occupied edge carries the same spin.
    m = np.arange(max_label + 1)
    local = m * (m + 2) / 2
    face = np.diag(np.full(max_label, 0.5), 1)
    face += face.T.copy()
    energy, states = eigh(np.diag(4 * local) - tau * face)
    bessel = ive(m + 1, beta)
    q = bessel / bessel[0]
    d = m / beta + ive(m + 2, beta) / bessel - q[1]
    half = expm(tau * face / (2 * beta))
    slab = (half * q**4) @ half
    # Exactly one temporal factor changes, with the spatial multiplier fixed.
    slope = (half * (q**4 * d)) @ half
    eigenvalues, transfer_states = eigh(slab)
    order = np.argsort(eigenvalues)[::-1][:3]
    lambdas = eigenvalues[order]
    transfer_states = transfer_states[:, order]
    # Excitation threshold E=20 selects the two nonvacuum levels in this
    # diagnostic (checked below on the whole finite matrix).
    threshold = 20
    assert np.sum(energy - energy[0] <= threshold) == 3
    assert np.sum(eigenvalues >= lambdas[0] * np.exp(-threshold / beta)) == 3
    rotor_gap = energy[1:3] - energy[0]
    transfer_gap = -beta * np.log(lambdas[1:] / lambdas[0])
    rotor_c = states[:, 0] @ (local * states[:, 0])
    slope_c = transfer_states[:, 0] @ slope @ transfer_states[:, 0] / lambdas[0]
    rotor_basis = states[:, 1:3]
    transfer_basis = transfer_states[:, 1:3]
    rotor_response = rotor_basis.T @ ((local - rotor_c)[:, None] * rotor_basis)
    transfer_response = beta**2 * (
        transfer_basis.T @ slope @ transfer_basis / lambdas[0]
        - slope_c * np.diag(lambdas[1:] / lambdas[0])
    )
    rotor_ratio = max(abs(eigh(rotor_response, np.diag(rotor_gap), eigvals_only=True)))
    slab_ratio = max(abs(eigh(transfer_response, np.diag(transfer_gap), eigvals_only=True)))
    # Compare ambient operators; internal eigenvector signs cancel.
    error = np.linalg.norm(transfer_basis @ transfer_response @ transfer_basis.T
                           - rotor_basis @ rotor_response @ rotor_basis.T, 2)
    return np.array([rotor_c, beta**2 * slope_c, rotor_ratio, slab_ratio, error])


if __name__ == "__main__":
    check_free_band()
    for beta in (64, 256, 1024, 4096):
        data = [one_face(beta, 2, cutoff) for cutoff in (8, 12, 18)]
        assert np.allclose(data, data[-1], atol=2e-7, rtol=1e-7)
        c, cb, ratio, rb, error = data[-1]
        print(f"beta={beta:4d}  rotor/transfer vacuum={c:.7f}/{cb:.7f}  "
              f"rotor/transfer quotient={ratio:.7f}/{rb:.7f}  "
              f"compression error={error:.6f}")
    assert abs(c - cb) < 0.0002 and abs(ratio - rb) < 0.002 and error < 0.05
