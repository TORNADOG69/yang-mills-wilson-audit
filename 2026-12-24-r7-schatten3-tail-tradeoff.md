# Third Schatten norm finite seed: weaker residual criterion
2026-12-24. **Conditional finite seed strengthening; exact scalar arithmetic replay PASS; review of input assembly requested.** No actual complete omitted-tail estimate.

The new mixed aspect chain (3,4,6,9,14,21,32,48,96) only needs h3 = Tr(T/λ0)^3−1 <3*.0047/4=.003525 in actual spatial 4³ Wilson at β=1. In the normalized rank-one sandwich G=aa*+C with top L>1.156195, rank-one minmax gives λ_{j+1}(G)≤λ_j(C) (eigenvalues descending), so h3≤Tr C³/L³. In sample-space representation, C is feature Gram; the nonzero spectrum equals that of the positive sample-space covariance frame sum S=Σ_s |v_s><v_s|. Partition K included, H omitted, S=S_K+S_H, and Schatten3 triangle ||S||_3≤||S_K||_3+||S_H||_3. Unlike HS² triangle, we can control third norm by op×HS², useful with many orthogonal high modes.

## Included operator estimate
Use previous audited actual β1 covariance constants, same included through-degree8 family. The old actual temporal score covariance op <1.042 holds in each of three choices of time; every elementary spatial plaquette belongs to two temporal frames. Hence sample-space leading neutral elementary operator norm η_L ≤(3/2)1.042 r1hi^4 <.005203. (Do not confuse leading absolute covariance frame with its total HS bound E_L.) Remaining neutral known pre-pair group O has E_O<.001443 and op η_O≤sqrt E_O<.037987. Complete unordered PP scalar product/recoupled theta frame P=A L + Q−D O, previously proved ||A||²≤.293469, ||D||²≤.013076, E_Q<.00000665. Thus operator norm of PP sample-space covariance bounded by the square of its feature-map norm:
 η_PP≤[sqrt(.293469 η_L)+sqrt(sqrt(.00000665))+sqrt(.013076 η_O)]²<.01258.
Treat each disjoint neutral remaining family once: φ1 figure-eight imaginary self <.000016571, WW0 neutral self <.000000867, simple8 neutral self <.000155196914. By PSD triangle add their HS norms to the above operator bound. It follows η_K,neutral<.074. Other sectors use already audited pre-simple8 caps E_K1<.000618167, E_K2<.000003189 per charge; simple8 additional self .000155792897/3 and .000003838606/3 per charge. Their operator upper by sample-space HS triangle is <.033 and <.004 respectively. No cross between distinct center charges. Therefore η_K<.074. Full included HS² E_K<.013463704 unchanged.

Hence ||S_K||_3^3=Tr S_K³≤η_K E_K<.074*.013463704; ||S_K||_3<.09988. To meet h3<.003525, suffice total Schatten3 ≤.17596 (cube exact below L³*.003525), permitting ||S_H||_3≤.07608. In particular:
 (a) E_H=||S_H||HS²≤.00578 is sufficient;
 (b) or η_H E_H≤.000440, even if E_H itself larger, using ||S_H||_3³≤η_H E_H;
 (c) can separately sum individual disjoint component Schatten3 upper or exploit center block separation for sharper total.
This supersedes residual .00359 generic HS criterion if assembly independently confirmed. Exact checker reproduces scalar inequalities. Scope: β1 fixed coupling positive transfer and previously verified actual 4³ covariance constants. No missing tail now assumed, no finite seed established, no continuum implication. Mixed source and AF crossover remain open.

## Direct trace-cube improvement (independent exact PASS)
Schatten triangle loses cross information. For PSD sample-space A=S_K, B=S_H (possibly noncommuting), cyclic trace combines exactly
 Tr(A+B)^3=Tr A³+Tr B³+3Tr A²B+3Tr AB².
Use Tr A³≤η_A E_A, Tr B³≤E_B^(3/2), Tr A² B≤||A²||HS ||B||HS≤η_A sqrt(E_A E_B), and Tr AB²≤η_A E_B. Therefore with independently audited η_A=.074,E_A=.013463704 and E_B≤.00730, the exact square upper sqrt(E_A E_B)<.009913882, sqrt E_B<.085440038 gives total <.0054415081774 < L³*.003525=.005448191723144357. **Entire residual self HS² ≤.00730 now suffices** (over 238× original .00003065 budget). If also η_B available, replace Tr B³ by η_B E_B, Tr A²B by min(η_B E_A,η_A sqrt(E_A E_B)), and Tr AB² by min(η_A E_B, η_B sqrt(E_A E_B)). This estimate works without any sign cancellation or commutativity of the frames. The actual omitted HS² still not certified.
Independent analytic and arithmetic review of full leading frame/operator assembly, same-row mixed path, and trace cube passed; no isotropic seed or continuum result. 
