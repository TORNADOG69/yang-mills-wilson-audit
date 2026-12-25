# Dec25 odd 3-cube precursor propagation into degree-eight and ten marks
Owner exact replays of the previously independently reviewed proof checkers with the new independently reviewed 2D precursor inputs supplied by the director. These numerical refinements are candidates pending independent assembly review. Do not infer an isotropic seed or continuum mass gap.

New inputs: per-charge H2=(.000278278017,.001376839315,.001376839315,.000061894045), η=(.013689061034,.027346008487,.027346008487,.007867276805), total H2=.003093850692, h3=.000079598422, δ=.006558800002. Actual plaquette mean upper .493794; unchanged lower 2r1≥.48038 gives center shift α≤.013414. Centered sup ≤2.493794. Reference rectangle mean shift .0276 passes the existing same-grid guard. Relative charged all-Q norm uses max .027346008487, never neutral η.

Apply this literal constant replacement to the following prior exact standalone scripts:
```js
const patch=function patch(s){return s.replaceAll('P(".498")','P(".493794")').replaceAll('P(".01762")','P(".013414")').replaceAll('P("2.498")','P("2.493794")').replaceAll('P(".008162")','P(".006558800002")').replaceAll('P(".016061497274")','P(".013689061034")').replaceAll('P(".000289")','P(".000079598422")').replaceAll('".001490844824"','".000278278017"').replaceAll('".004812773381"','".001376839315"').replaceAll('".000061894880"','".000061894045"').replaceAll('".027418381829"','".027346008487"').replaceAll('".007867329879"','".007867276805"').replaceAll('P(".0201")','P(".006558800002")').replaceAll('P(".035")','P(".0276")');};
```

1. Scalar second JS in `2026-12-25-r7-odd3-D8-44-relative-sector-self-refinement.md`: E < .000003547812; ER < .000000302736; C4 < .000043256478; η < .000799872; C6 planar .000002807520, N .000007828606, winding .000011446144, adj .000000003637. Existing moment guards pass.
2. Angular first JS in same note: E_I < .000010451552; C4 < .000002820789.
3. Repaired angular D6 JS in `2026-12-25-r7-odd3-D8-angular-D6-low-vacuum-projection.md`: C6 planar .000002688145, N .000018130351, winding .000005459157, adj .000000010662. Retain repaired weighted-tail formula.
4. `2026-12-25-r7-odd3-D8-neutral-35-all-D6-and-simple8-cross.md` combined exact JS: E .000001505655, η .000436294, mean .000003393262, C6 winding .000001283992, planar .000001258140, N .000001718946, adj .000000037400; Csimple8 .000002198143. Some input constants in this script are already tighter and not all are matched by the literal patch.
5. `2026-12-25-r7-odd3-D10-neutral-46-scalar-C4.md` exact scalar script: same proof, new C4/46 < .000011718019 (P .000002526254, N .000009191765), A46 < .000335529552. These particular values were replayed in the combined scalar C6 script, which additionally separates all-Q sectors (see prior scalar 44 note for precise code).

