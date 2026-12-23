# Faster adjacent-pair bound and disjoint pair Λ product

## 1. Adjacent pair: exact leaf-tracefree reduction
Let e=uv,f=uw two inserted adjoint corners sharing u. Old graph is an unrestricted fundamental multigraph with degrees d0=2m,d1=2n,d2=2p at u,v,w. Use normalized S³ moments and chi3=4(q_u·q_v)^2−1. At leaf v expand (2n+2)-moment of q_v. For each old matching P on its 2n fundamental stubs, the new two stubs pair to each other (one term) or attach to selected old pair (2 orientations). After the character subtraction, the same-cable term minus old moment equals −2n/(2n+4) times old matching. Allocate this −1/4 to each of n selected old pairs. Thus exact leaf insertion replaces the selected old pair delta_{ab}, within old sphere denominator, by
  [8/(2n+4)] (q_u^a q_u^b−delta_{ab}/4).
Same for w. No approximation; this is a trace-free rank2 insertion at the shared node. Expand leaf pair choices uniformly; restore the two marked pairs for old norm.

Now hold all matchings outside u fixed, including choices of marked pairs at v,w. Cut the two marked pair connections and all u pairings. Background is a perfect matching on group degrees (d0,2,2), plus unaffected closed loops. Class by cross counts (a,b,c); for any d0≥4 there are only SIX such classes. Restore marked pair by δ (contract its two stubs) or insert both marked indices as additional u stubs. Let W00,W10,W01,W11 denote the weighted circuit counts after summing u pairings in these four cases. Conditional u two-tracefree numerator relative to W00 is
 K = [16 W11−4(d0+6)(W10+W01)+(d0+4)(d0+6) W00] / [16(d0+4)(d0+6)W00].
The denominator has successive two additional sphere-pair factors. Class enumeration up to d0=10 gives max K=9/16 for all d0=2,4,6,8,10; d0=0 max3/16 (two leaf contraction reduces to single adjoint edge/3). This alone gives robust Λ ≤ [3n/(n+2)] [3p/(p+2)] for d0>0, assuming n,p positive, but stronger exact averaging below.

To compute actual universal bound conditional on all outside u,v,w matchings, first class original background pairing by cross counts among (d0,d1,d2). For each leaf matching (ordinary old degree), select one pair in each. Union all original background paths and all unselected leaf pairings. Each resulting component is a closed loop or a path joining one of the free u+marked leaf stubs. Determine reduced cross-count class and number closed components C. Add 4^C W00 to DEN and 4^C times the integer numerator in K to NUM. All operations treat stubs distinctly. Restoring marked pairs gives DEN=n*p times the original old circuit sum; this factor corrects uniform selected-pair averaging. Hence pair ratio for original outside class equals
  n p NUM / [(n+2)(p+2)(d0+4)(d0+6) DEN].
Taking maximum over original background classes bounds actual J(H+A_e+A_f)/J_H. This replaces brute enlarged-degree matching explosion with a six-class marked-u lookup and old leaf pair enumeration.

Exact maxima for the 18 tested degrees (sorted leaf degrees), all corrected class minima0:
(2,2,4) 1; (2,4,4) 5/4; (2,4,6) 5/4; (2,6,6) 7/5; (2,6,8) 7/5;
(4,2,2) 1; (4,2,4) 3/2; (4,2,6) 3/2; (4,4,4) 7/4; (4,4,6) 15/8; (4,4,8) 15/8; (4,6,6) 31/15; (4,6,8) 21/10;
(6,2,4) 3/2; (6,4,4) 9/4; (6,4,6) 7/3; (6,6,6) 45/17; (6,6,8) 94/35.
Original three slow-checker maxima reproduced exactly by this different algorithm. All ratios concern actual signed-adjoint product relative to unrestricted old multigraph norm; no positivity assumption on conditional tensor before trace-free projection.

## 2. Disjoint pair: exact product of scalar surgery bounds
Let e=uv,f=xy disjoint adjoint corners, old degrees at their four endpoints 2m_u,2m_v,2m_x,2m_y all in {2,4,6}. For each old pairing, select one pair at each endpoint. Prior direct surgery gives ratio as positive-weighted expectation of (T_e−1/4)(T_f−1/4) loop ratio multiplied by prefactors a_e a_f, a_e=4m_u m_v/[(m_u+2)(m_v+2)], similarly f. Here T_i is mean of the two cross-reconnections of its two selected pairs, and subtraction I/4 exact from chi3=chi2²−1. Disjointness ensures the four old selected pairs distinct and all denominators factorize.

Condition all old matchings except those at u,x, selecting fixed old marked pairs at v,y, then cut all u,x matchings and the two marked leaf pairings. Outside matching on group degrees (2m_u,2m_x,2,2), plus unaffected closed circuits. Class by six cross counts among four groups with remaining within-group self-pairs. For each outside class sum old u,x matchings and selected pair choices, evaluating all 3×3 reconnections (original with coefficient −1; each crossed with +2; divide product16). Exact checker check_r7_disjoint_adjoint_pair_cut_classes.js performs this finite computation with distinct stubs:
 (2,2)17 classes; (2,4)23; (2,6)24; (4,4)38; (4,6)44; (6,6)59.
Conditional maximum of the weighted loop ratio is 9(m_u+2)(m_x+2)/(16 m_u m_x). Integer numerator uses coefficients −1,+2 and denominator selected-pair weighted original times16; cross multiplication verifies every class and each maximum attained. Multiplying a_e a_f cancels the two free-node factors, giving ratio ≤ [3m_v/(m_v+2)][3m_y/(m_y+2)]. Choose free endpoints u,x to be the larger half-degree of each pair. Thus exact
 Λ_{e,f} ≤ L(m_u,m_v) L(m_x,m_y),
 L(m,n)=3 min(m,n)/(2+min(m,n)).
This is stronger than the earlier one-adjoint subset bound for a joint insertion. It applies only where all old endpoint degrees 2,4,6 (or zero yields vanished insertion at a leaf); extrapolation beyond d=6 is not asserted by this finite checker.

## 3. Apply beyond k5
These joint pair maxima give extra inequalities in the nonnegative subset norm LP: sum_{B⊂T,B⊃I} R_B ≤ Λ_I sum_{B⊂T,B∩I=∅} R_B. Use eligible adjacent pair, eligible disjoint pair and union averages separately; minimum with single-adjoint cyclic bound. Full k6 numerical diagnostic in progress; no exact six-corner theorem claimed here. The goal remains fixed labeled support envelope, not yet entropy or continuum proof.