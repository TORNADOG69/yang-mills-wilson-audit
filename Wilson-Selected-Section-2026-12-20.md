# Which polynomial is actually registered?

December 20, 2026. Audit of [#64](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/64) and [#232](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/232). All upstream references below use the same pinned YM revision. This is a source-level check, not a recompilation of Lean.

## Exact term

With the first-jet convention of #64, let $c_q$ be the vector of coefficients of
$B_{10}\cdot B_{20}+B_{13}\cdot B_{23}$ in the pinned degree-four label frame. Let $G$ be that construction's SU(2) gauge. The expression to evaluate on the periodic field at $o$ is precisely

~~~lean
let A := YM.Next.Foundations.localSection G 4
MvPolynomial.aeval (entry (expandAt o U)) (A.evalC c_q)
~~~

Here the snippet displays the term with the surrounding source names in scope, not a standalone Lean declaration. The finite stencil is `A.stencil`. The terminal inverse, clock and mesh factors act as in #64, before the common scalar is removed in ratios. In particular no Fourier momentum projection enters this expression.

## From the public construction to the section

1. [ConcreteSU2](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/ConcreteSU2.lean#L7-L18) invokes [jointExistence](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/Solution.lean#L4-L10) and the [construction](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/Construction.lean#L31-L34). [Nonperturbative.existence](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Nonperturbative/Headlines.lean#L19-L25) supplies the family of the [funded run](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Independent/ConstructionRun.lean#L14-L33). The crucial fact is that the [run's family constructor](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/FullVolume/Cross.lean#L46-L53) fixes the section independently of which run is chosen. [The concrete representative](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/FullVolume/Finale/Real.lean#L35-L40) also uses that section.
2. [seen](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Extraction/LatticeFamily.lean#L26) calls [Family.O](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Source/Construction.lean#L42), which calls [cylinder and initial](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Source/Insertion.lean#L77-L87) with the local section and the scaled, inverse-terminal label. [SectionData.places](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Source/Local.lean#L103-L114) evaluates its polynomial on the wrapped configuration. This last file alone leaves the section argument free.
3. The instantiation is [Next.Foundations.localSection](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Next/FOUNDATIONS/Primary.lean#L92-L117). It is the classical choice `(learns G).builds.choose` applied at degree 4. [Integrated.source_sections](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Integrated.lean#L214-L220) invokes the seven pieces of [Bid.teaching](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Bid/Source.lean#L72-L86). The existential contract is soundness at every degree, the property called `pop`, and existence of a `Credit` bound at every requested pair of orders.
4. [G06](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Work/G06.lean#L43-L60) constructs a witness with stencil a box and linear map `E.toLinearMap.comp Q`, proving its evaluation equals a [signed average](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Work/G06/Average.lean#L109). This is **inside an existence proof**. Selecting from the resulting proposition does not expose that witness by reduction. The contract does not identify the selected coefficients with the ones in that construction.

Consequently the registered term is fixed but I found no executable coefficient table for it. A syntactic occurrence search by itself would not rule out anonymous structure constructors. The obstruction to reading off coefficients here is the choice at the actual instantiation. To use a proposed explicit representative one needs an equality on configurations or a theorem transferring the required estimate. The one-dimensional symmetry argument on raw labels in #64 is insufficient to prove that two different link polynomials realize identical finite readings.

## Reproduce in a clone of yang-mills-group/YM

~~~bash
p=319ecd5274241200b27bb5b143a59133fd670ea6
d=submissions/openai-20261028/submission
git grep -nE 'jointExistence|constructed|Nonperturbative.existence|fundedRun|def family |def localSection|builds.choose|builds :|source_sections' "$p" -- "$d"/{ConcreteSU2,Solution,Construction,YM/Nonperturbative/Headlines,YM/Independent/ConstructionRun,YM/FullVolume/Cross,YM/Next/FOUNDATIONS/Primary,YM/Bid/Source,YM/Integrated}.lean
git grep -n -w evalC "$p" -- '*.lean'
git show "$p:$d/YM/Work/G06.lean" | sed -n '43,60p'
git show "$p:$d/YM/Source/Insertion.lean" | sed -n '77,87p'
~~~

**Remaining input.** A bound uniform over all sections satisfying the actual contract could be applied directly. A test on a particular convenient stencil cannot be transferred by just reusing the letter $q$. For the conditional covariance in the two readings keep the same section, fixed physical smears, block map and normalization throughout.
