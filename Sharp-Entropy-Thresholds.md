# Sharp relative-entropy budgets for the local Wilson staple error

2026-12-06 08:37 UTC pass. This is about arbitrary tilts of the original periodic Wilson law, not about vectors known to obey a physical-energy cutoff. The result complements the unpushed two-slab transfer audit 083fe58; it does not assume its conditional 4D defect-energy claim.

Fix the original 4D SU(2) Wilson law P on the eligible tori and let R be the absolute anchored six-staple error from Fixed-Link-Staple-Errors.md. For every fixed upper budget H0, all sufficiently large beta, and every 0 <= h <= H0, the following sharp worst-case estimates hold (implicit constants uniform in beta, h and eligible volume):

    sup_{KL(Q||P) <= h} E_Q[min(1,R)]  ≍ beta^(-1) + h beta^(-1/2)
    sup_{KL(Q||P) <= h} E_Q[R]         ≍ beta^(-1) + h.

The witnesses are gauge-invariant two-level densities depending only on the single local statistic R. In particular, KL -> 0 is insufficient even to recover the clipped O(beta^-1) rate. A route relying solely on relative entropy must prove a local entropy budget O(beta^-1/2) for the clipped observable, and O(beta^-1) for the unclipped error. A local entropy budget means the marginal on R suffices by data processing.

## Proof: upper bounds

Use the uniform moment E_P exp(lambda sqrt(beta R)) <= C from Fixed-Link-Staple-Errors.md. The pointwise elementary bound there and bounded D also give R <= K beta for a constant K when beta >= 1. Put X = sqrt(beta R). Then E_P[X² exp(lambda X/2)] <= C' by bounding the polynomial times exp(-lambda X/2). Pick eta > 0 with eta <= lambda/2 and eta sqrt(K) <= lambda/2.

* For Y = min(1,R), sqrt(beta)Y <= X. Hence E_P exp(eta sqrt(beta)Y) - 1 <= eta sqrt(beta) E_P[Y exp(eta sqrt(beta)Y)] <= eta C'/sqrt(beta), by exp(t)-1 <= t exp(t) and Y <= R = X²/beta.
* For Y = R, R <= sqrt(K)X. Similarly E_P exp(eta R) - 1 <= eta C'/beta.

Apply E_Q[Y] <= (KL(Q||P) + log E_P exp(sY))/s with s = eta sqrt(beta), respectively s = eta. The small logarithmic terms are essential; just using a bounded moment would lose the equilibrium beta^-1 scale in the clipped bound.

## Proof: lower bounds

At Q=P both observable means are >= c/beta from the typical-scale part of Sharp-Staple-Tails.md: R >= c*/beta with uniformly positive probability.

For the clipped term, use A = {R >= delta} at any fixed 0 < delta < 1. Then p=P(A) >= exp(-C sqrt(beta)) from the uniform Wilson one-link conditional lower bound and p <= exp(-c sqrt(beta)) for large beta (enlarge constants). For the unclipped term, choose A={R >= delta_* beta} with a sufficiently small fixed delta_*>0. Take s in (0,pi/4) fixed in the angular-annulus construction from Sharp-Staple-Tails.md: u >= beta(1-cos s), so R >= u²/(4k³ beta) >= delta_* beta; this event has conditional probability >= exp(-C beta), uniformly in the exterior. The exponential-moment bound gives p <= exp(-c beta) for large beta.

Write d=sqrt(beta) or d=beta respectively. When h/d is at most a constant times 1/beta (clipped), or h at most a constant times 1/beta (unclipped), equilibrium already gives the required order. Otherwise take q=h/(2Cd), increasing C if needed. Then q>=p and q<1 for sufficiently large beta, uniformly over h in this range. The tilt

    w = (q/p) 1_A + ((1-q)/(1-p)) 1_{A^c}

has KL = q log(q/p) + (1-q) log((1-q)/(1-p)) <= q log(1/p) <= h/2. The means are at least delta*q and delta_* beta*q, respectively. These bounds and the equilibrium case give both lower estimates (max of two terms is at least half their sum).

## Same law: endpoint squared-log sharpness even with vanishing entropy

On the fixed-delta event take q=(log beta)/beta, not a fixed-budget tilt. Then TV(Q,P) <= q, KL=O((log beta)/sqrt(beta)) -> 0, and for each fixed 0 < alpha < 2,

    E_P[w (log_+ w)^alpha] = q (log(q/p))^alpha -> 0,

whereas beta E_Q[min(1,R)] >= delta log beta -> infinity. The alpha=2 quantity is itself order log beta. Thus the log-squared power cannot be decreased for arbitrary gauge-invariant local tilts, even ones converging in relative entropy. Conversely, setting x=lambda sqrt(beta R) and splitting on log_+ w >= x/2 gives

    w x² <= 4 w(log_+ w)² + (16/e²) e^x.

So bounded log-squared cost does suffice for the *unclipped* O(beta^-1) bound. No abstract surrogate measure is needed for the necessity.

## Next transfer step

Don't read this as a physical low-energy counterexample: the tilt w(R) on the two-slab path may not be implementable by a cutoff endpoint vector. For the exact normalized two-slab bridge, one can dominate a signed endpoint product by its absolute value. The unnormalized midpoint marginal weight is
E_P[|f(U_-m) f(U_m)| | R], with mass <= ||f||². Establishing bounded unnormalized log-squared cost for this weight is a distinct positive-time goal; using an ordinary entropy bound only would need the sharp rate above after accounting for normalization. Continue prioritizing a local energy form or local midpoint bound without assuming the desired uniform 4D gap. For a quadratic-form upper bound beta M_R <= C1 I + C2(ell H)^2, positivity of the kernel (not operator PSD) is enough: after sandwiching by exp(-sH), ||beta B_R|| <= C1 + C2 ell²/(e²s²).
