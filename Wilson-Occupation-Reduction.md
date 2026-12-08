# A conditional occupation-time reduction for the Wilson two-slab insertion

2026-12-06 12:37 UTC. This is a sufficient-condition reduction, not a proof that the Wilson dynamics obey the condition. It handles the original finite-volume transfer matrix and does not claim the continuum gap.

## Endpoint envelope for the true bridge

Let P be the one-step ground-state transform of the physical Wilson transfer at spacing a, on the time-slice space with ground-state stationary law pi. It is Markov, positive semidefinite and self-adjoint in L²(pi); write P=exp(-aH). Use the stationary two-sided path measure, with the gauge-invariant insertion R supported on the two slabs between -1 and +1. Scope: the Wilson conditional law of the interior given the two boundary slices is the one appearing in the transfer insertion (untransformed ground-state factors cancel under this conditioning). No assertion that a finite periodic time trace has the same expectations as this stationary path is required below.

Let M be the two-slab operator with nonnegative symmetric kernel given by inserting R; no operator PSD assumption on M. Define its row continuum envelope V(x) = beta E[R | U_-1=x] under the stationary two-slab law. Reversibility with a reflection-even R makes the other endpoint row the same; otherwise average the two endpoint rows. Then for every complex f,

    |<f,beta M f>| <= E[beta R |f(U_-1) f(U_+1)|]
                   <= <f,V f>.

This uses only 2|uv|<=|u|²+|v|². No thermal bound is transferred from periodic finite time, and in this stationary setting V<=C beta² follows pointwise from the deterministic R<=C beta. If the periodic moment bound is transferred by first taking a suitable time-to-infinity argument, it bounds pi(V), not the operator below.

## A uniform Markov-step criterion, with no fractional Markov assumption

For fixed physical inverse time lambda>0, put

    K(a,lambda) = ess sup_x a sum_{j>=0} e^(-lambda a j) (P^j V)(x).

Then

    |<f,beta M f>| <= K(a,lambda) <f,(lambda+H)f>.

Proof: the positive-kernel operator G_a=a sum exp(-lambda a j) P^j is positive as a quadratic form as well. The kernel of sqrt(V) G_a sqrt(V) is symmetric. Weighted Schur with weight sqrt(V) on {V>0}, and zero off that support, gives its norm at most K; equivalently integrate 2|g(x)g(y)| weighted by V(x),V(y) on this support. The j=0 term is a diagonal measure, handled by the same Schur bound (no density needed). Spectral calculus gives (lambda+H)^(-1)<=G_a pointwise in h since 1-e^(-a(lambda+h))<=a(lambda+h). Thus ||sqrt(V)(lambda+H)^(-1)sqrt(V)||<=K. Taking the adjoint-product norm and substituting (lambda+H)^(1/2)f proves the result for form-domain vectors. This uses Markovness only at integer steps; no claim that arbitrary fractional powers of P preserve positivity.

For B=P^n M P^n and s=na>0,

    ||beta B|| <= K(a,lambda) (lambda + 1/(2 e s)),

because h exp(-2 s h)<=1/(2es) and the norm of a bounded self-adjoint operator is the absolute quadratic-form supremum. On cutoff vectors one may instead test the insertion directly at the corresponding bound K(a,lambda)(lambda+Lambda), with separate inverse-buffer factors if transferring the estimate to a reweighted endpoint representation.

## What this changes about the next Wilson estimate

Only a conditional expectation of an observable supported on two slabs has to relax, not all local or global endpoint densities. A tiny initial physical-time window can be charged pessimistically: the contribution of j<J to K is at most C a J beta². If a beta² tends to zero, even J of order (a beta²)^(-1) can be discarded at constant cost. At the other end, a sufficient late-time target is sup_x a sum_{j>=J} exp(-lambda a j) E_x[V(U_j)]<=C; a cutoff-uniform integrated relaxation bound is enough, even if pointwise smoothing diverges as t goes to zero. The asymptotic relation a beta² ->0 is a separate assumption about the continuum trajectory, not a proven fact here. The criterion is stronger than a sharp cutoff-state bound and may fail; failure would not disprove the mass gap.

This is a discrete Kato/Schur sufficient condition specialized to the local bridge; compare the general use of Dirichlet form trace inequalities and capacity in [Fukushima–Uemura](https://www.sciencedirect.com/science/article/pii/S0021782403000345). The finite-state script tests the two resolvents, non-PSD insertions, and both weighted inequalities; it is not evidence of Wilson uniformity.
