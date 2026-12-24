# Known K disaggregation: actual residual after simple4, simple6 (and optional simple8)
Dec24 12:44 UTC. Exact finite arithmetic replay PASS, analytic independent audit requested. This gives actual subgroup HS² and sample operator bounds for direct high/low cross integration; not full seed or continuum mass gap.

## 1. Actual component families and conventions
For weighted feature row map F into L²(actual Wilson), write E_F=||FF*||_HS²=Tr(F*F)², C_FG=||FG*||_HS²=Tr(F*F G*G) (one-way), η_F=||F||op². Center sectors are exact orthogonal. All caps below are per individual sector. In neutral remove elementary4 L and all neutral simple6 H; in each single sector remove straight winding4 L and charged simple6 H. Actual remaining family R contains scalar recoupled two-four products P, imaginary F, all high-spin simple S, simple8 T (newly audited), and neutral WW0 scalar products. Double sector has no removed simple4/6 rows; retain actual K2 cap .000008509, η≤.004.

The archived-free integrated pair aggregate note and independent direct F6 correction give E_L=.00236/.000652÷3; E_H=.0013138/.000036 (neutral H combines planar6 .00016, nonplanar6 .00108, two direct cross .0000369). C_LH=.0004942/.000021667 (neutral .0000591+.0004351). Actual eigenframe operators η_L≤r1^4*(1.517/4.43), η_H≤r1^6*(71.12/7.136), r1 upper .2402. Known scalar PP/PW two-four product maps have actual exact recoupling P=A L + Q−D H, with no spin8 omitted in lower correction (one shared edge only). Norm squares ||A||²≤.293469/.147503, ||D||²≤.013076. Here scalar product coefficient diagonal ≤1 is already incorporated in the maps; Q is actual restricted/scaled quadratic centered product. Since every row restriction and diagonal contraction decreases sample PSD, Q bounds from full pair quadratic apply: E_Q≤.00000665/.00000321, direct C_LQ≤.0000081/.00000233. Crucially, the scalar PP/PW component is counted once; no separate strict-disconnected scalar subgroup is then added.

## 2. Pair self estimate and residual bound
Expand the row covariance matrix PP* (not a triangle with generic sample-space cross only). For a=||A||²,d=||D||²,
||PP*||HS ≤ a sqrt(E_L)+sqrt(E_Q)+d sqrt(E_H)+2sqrt(a C_LQ)+2sqrt(ad C_LH)+2sqrt(d sqrt(E_H E_Q)).
Last inequality uses Cauchy for C_HQ≤sqrt(E_H E_Q) and each direct cross inside its original row covariance norm. Signs ignored; no independence. This yields E_P<.000643042/.000040651. Operator η_P≤(sqrt(a η_L)+E_Q^(1/4)+sqrt(d η_H))²; exact .010535454/.008686259.

Imaginary F (the second figure8 invariant) E_F≤.000016571/.000000207. In neutral direct audited C_FL≤.0000019 and C_FH≤.00003266, hence C_FP≤(sqrt(a C_FL)+(E_F E_Q)^(1/4)+sqrt(d C_FH))²<.000021532. Single charge use C_FP≤sqrt(E_F E_P)<.000002901. Thus E_{P+F}≤E_P+E_F+2C_FP by stacking feature rows. Also E_S≤.000003/.000001, E_WW0≤.000000867/0, E_T≤.000155196914/.000155792897÷3. Sum with sample PSD HS triangle. For the operator sum all sample component norms; E^(1/2) caps each not known directly. In detail,
sqrt(E_R0)≤sqrt(E_P+E_F+2C_FP)+sqrt(E_S)+sqrt(E_WW0),
sqrt(E_R)≤sqrt(E_R0 upper)+sqrt(E_T),
η_R0≤η_P+sqrt(E_F)+sqrt(E_S)+sqrt(E_WW0), η_R≤η_R0+sqrt(E_T).
R0 omits simple8 as well (for separate direct high cross). R includes simple8.

Exact outward BigInt guard `check_r7_known_K_rest_disaggregation.js` result:
neutral: E_P=.0006430419668930547,C_FP=.000021531475613794257,E_R0=.0008509597337106763,E_R=.0017329752622498437,η_R0=.017269381901610953,η_R=.029727187246052646;
single: E_P=.0000406509359732979,C_FP=.000002900817772020963,E_R0=.00006132113387562664,E_R=.00022611424019071868,η_R0=.010141231463961895,η_R=.01734754575537791.
Use round-up caps E_R0<.000851/.000061322; E_R<.001732976/.000226115; η_R0<.017270/.010142; η_R<.029728/.017348. For actual high family B with direct cross to low4,low6 and optionally simple8, exact additive sample cross with all K can upper bound sum of direct cross plus sqrt(E_B E_R or E_R0). The still generic contribution comes from actual smaller rest family, not subtracting numbers from old K bound. Take min with previous whole-K generic/direct recoupling estimates where applicable. No full unrestricted tail conclusion.
