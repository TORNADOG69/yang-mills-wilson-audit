# Infinite-spin control for the isolated Wilson cylinder
2026-12-07 UTC. Local follow-up to the tube note and Swarm Section 19. This is an all-representation result for ONE isolated plaquette cylinder. It is not a full 4D Wilson coefficient or an estimate uniform in a continuum limit.

Let n=2j index SU(2) representations, c_n=I_(n+1)(beta)/I_1(beta), c_0=1, c_1=u. The cylinder calculation gives T=D M D, D_nn=c_n², and M_ab=sum c_l(l+1), summing l=|a-b|,|a-b|+2,...,a+b by Clebsch–Gordan. M is multiplication by the normalized positive Wilson weight in the orthonormal character basis and has norm beta exp(beta)/(2I_1(beta))=O(1). D is compact, so T is compact and positive.

**Infinite tail, not a finite-spin extrapolation.** Termwise comparison of the positive Bessel series gives c_n <= (beta/2)^n/(n+1)! for n>=0: the kth numerator term divided by its corresponding denominator term is (beta/2)^n (k+1)!/(k+n+1)!. With beta=4u+O(u³), this yields the stated l² row and operator estimates uniformly in the spin cutoff as u tends to zero.

Write the matrix in the blocks n=0, n=1 and n>=2 as

    T = [[1, b, w*], [b, d, t*], [w, t, B]]
    b=2u³, d=u⁴(1+3c_2).
    ||B||=O(u⁸),  ||w||=O(u⁶).
    t_2 = u² c_2² (2u+4c_3) = (8/9)u⁷+O(u⁹).
    ||t_(n>=3)|| = O(u¹⁰).

The B bound follows from DMD and sup_(n>=2)c_n=O(u²). For w_n=(n+1)c_n³ and t_n=u²c_n²[n c_(n-1)+(n+2)c_(n+1)], the displayed factorial bound sums the full tails. In particular the aggregate two-row Frobenius estimate alone would lose two powers when divided by the excited scale u⁴, because w starts at u⁶ rather than u⁷.

At lambda near u⁴, eliminate the vacuum row first:

    A(lambda)=B-ww*/(1-lambda),  v(lambda)=t-w b/(1-lambda)
    0=d-lambda-b²/(1-lambda)
        + v(lambda)* (lambda I - A(lambda))^(-1) v(lambda).

Indeed A=O(u⁸), and at lambda=(1±1/2)u⁴ the high-spin pivot is strictly negative while the scalar Schur complement has opposite signs at the two endpoints. Inertia shows exactly one eigenvalue between the cuts and one above the upper cut. This excited root satisfies lambda=u⁴(1+O(u²)). On that scale the high-spin term is (64/81)u¹⁰+O(u¹²): the n=2 component dominates v; the next correction to it is O(u⁹); the inverse is lambda^(-1)[I+O(u⁴)]. The n>=3 tail of v starts at O(u¹⁰). The derivative of the two-spin scalar part is -1-b²/(1-lambda)², so adding the high spins shifts that excited eigenvalue upward by (64/81)u¹⁰+O(u¹²), rigorously with no truncation.

For the top eigenvalue near 1, first eliminate the n>=2 block. The effective 2x2 entries are perturbed by O(u¹²), O(u¹³), O(u¹⁴), respectively, since that resolvent is O(1). Weyl's inequality applied at the full top root implies the top eigenvalue changes by at most O(u¹²). Combining with the exact two-spin quadratic therefore gives

    lambda_exc / lambda_vac
      = u⁴ [1 - 2u² + (2/3)u⁴ - (2776/405)u⁶ + O(u⁸)],
    -log(lambda_exc / lambda_vac)
      = -4 log u + 2u² + (4/3)u⁴ + (3316/405)u⁶ + O(u⁸).

The associated finite-spin test checks convergence to these coefficients, not the proof of the tail bound. This justifies the higher-spin power counting in the isolated cylinder and proves the leading shift reported numerically by Section 19. It does not justify full Wilson surface enumeration or transfer this coefficient to the physical E++ sector. Next Wilson check: account for excluded multirepresentation/shared-link configurations and vacuum normalization in the exact character expansion, for unrestricted time separation, not just the selected sphere surfaces.
