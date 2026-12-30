# F39. Whole-wall test of the mixing condition: design
Lane F, Dec 30 2026. Design written before the main runs, but AFTER a small pilot at beta 2.3 (f39/pilot.txt), so the rules are not blind to that beta. Labels V, N, C, OPEN as before. Not a gap proof.

## 1. What is compared
V = box of side L (interior vertices), shell frozen.
- Exterior A: constant abelian flux in the 01 plane, U_1(x) = exp(i sigma_3 theta x_0/2), all other links 1.
- Exterior B: the same with planes 01 and 23 exchanged. (Flux +F against -F would be useless in SU(2): the two are gauge equivalent by i sigma_2.)
Both have the same action density theta^2/8 per site in the 01 (or 23) plaquettes. With F = theta/a^2 fixed in physical units they are good on every scale s where (F s^2)^2/8 <= G_s.

## 2. Measured quantity
f = average over plaquettes at depth z (distance to the shell) of (1/2 tr U_23 - 1/2 tr U_01). By the exchange symmetry E_B f = -E_A f exactly.
 **D(z) = E_A f / (1 - cos(theta/2))**, equal to 1 for the classical field.
Also: the same average over a central cube of side h = L/3, with mean m and variance sigma^2.

## 3. Relation to (M_phys), and from which side (V)
For any coupling modulo gauge of the two laws, P(they differ in a block) >= TV of the two block laws, and TV >= m^2/(m^2 + sigma^2).
(Proof: 2m = int f (p - q) <= (int f^2 |p - q|)^(1/2) (int |p - q|)^(1/2) <= (2(sigma^2 + m^2))^(1/2) (2 TV)^(1/2).)
So with A = all of dV, the sum of k(Y) over dV is at least the sum over blocks of m^2/(m^2 + sigma^2). **This is a LOWER bound on what (M_phys) wants small. It can refute, never confirm.**
Weakness: the bound uses unsmoothed plaquettes, whose noise grows like a^(-4). At fixed physical size it goes to 0 with the spacing even for Maxwell. So the bound itself is only useful at fixed beta with growing side; at fixed physical size the comparison is made with D(z), which has no such factor but is not itself a bound on TV.

## 4. Control
Free Maxwell: the constant flux solves the field equation, so the law with exterior A is a shift of the zero-flux law and D(z) = 1 at every depth and side (V). Compact U(1) in its massless phase (beta 1.2 and 2.0): D(z) should stay near a constant below or at 1 as the side grows, and the central TV bound should tend to 1. **If U(1) does not trigger the kill rule, the test is void.**

## 5. Rules, fixed now
Scale setting (rough, G): a = .21, .165, .12, .085 fm at beta 2.2, 2.3, 2.4, 2.5. theta = .4 (a/.165)^2.
- **K1 (fixed beta, growing side):** if at beta 2.3 or 2.4 D at the centre does not fall when the side goes from about 1 to about 1.6 fm (change less than 2 standard errors, with D above .2), SU(2) behaves like U(1) in this window: kill at that scale.
- **K2 (fixed physical side, about 1 fm):** compare D at physical depth .33 fm (linear interpolation in z). If it rises at each step of beta 2.2, 2.3, 2.4, 2.5 and by more than 3 standard errors in total, and also from 2.4 to 2.5 alone by more than 2, the range grows in physical units: (M_phys) in trouble.
- **Pass** = neither triggers. Meaning only: not killed by this pair of exteriors in this window.
- **Void** if U(1) does not trigger K1, or random and background starts disagree by more than 3 standard errors.
## 6. Runs (resumable: one line per job, f39/jobs-*.txt; one minute each on one core)
beta 2.3: sides 6, 8, 10, 12. beta 2.4: sides 8, 10, 13. beta 2.2: side 5. beta 2.5: side 12. U(1) beta 1.2 and 2.0: sides 6, 8, 10. Two seeds, one random start and one background start each.
**Amendment, before any main run:** theta = .8 (a/.165)^2 instead of .4, because the signal at beta 2.5 would otherwise drown in noise. Cells of side .5 fm then carry classical action (F s^2)^2/8 = 6.7, still below 10.77, so the exteriors are good on scales up to about .55 fm for any allowed G_s.

## 7. Status
**NO VERDICT.** All 32 main runs finished (f39/main.txt). The U(1) control at side 10 gives different answers from random and background starts (.96 against .08 at beta 2.0), so by section 5 the test is void as run.
