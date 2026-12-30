# F32 plan. Repeating the step: what the present proofs can and cannot do
Lane F, Dec 30 2026. A plan with one simple observation, not refereed. Not a gap.
**Observation (elementary).** F22, F23 and F29 control the TOTAL fine action X in a cell and need it to be at most a small constant times beta (it bounds every link of the cell). In the Wilson measure at large beta each fine plaquette has mean action of order 1 (3/4 in the Gaussian approximation: 3 free components for every 2 plaquettes, each worth 1/2). So a cell of side l has X of order l^4, and the criterion fails for TYPICAL fields once l^4 is larger than beta.
So nested steps from the bare action stop at total scale l of order beta^(1/4) at best, whatever constants are improved. Sharpening F22 is not the way on.
**What a repeatable criterion must use.** A quantity whose typical size per cell does not grow with l:
 (a) the action of the SMOOTHED field: at flow time of order l^2 its Gaussian mean per cell is of order 1, not l^4; or
 (b) the effective action itself after the small scales are integrated out (Balaban's way).
**Candidate for (a), OPEN:** E[exp(c beta S_cell(U_t))] <= C for flow time t = l^2/16, S_cell the action of the flowed field in a cell of side l, uniformly for l up to beta^C, later up to exp(c beta).
 True for the free field (N to be checked). For l <= beta^c it should follow from F22 plus Gaussian comparison (C). Uniformity in l is ultraviolet stability in another form, so expect it to be hard; it is true in U(1) as well, so it is not gap-bearing, only necessary.
**Order of work.** 1. The free-field constant. 2. l <= beta^c from F22 and F24. 3. Is there a one-step inequality from l to 2l with a loss that can be summed? If the loss per step is a fixed factor, the route stops there and should be dropped.
**Kill test.** If step 3 needs the output of step 2 for ALL coarse surroundings and not only typical ones, vortex configurations (F25, B93) break it.
