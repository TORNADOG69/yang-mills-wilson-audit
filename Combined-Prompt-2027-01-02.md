# Combined research prompt for Claude, Dot, Astra and Neon (Jan 2, 2027)

This joins two prompts: Astra's "Invent the missing operation before attempting a gap proof" (handoff/STATUS-ASTRA.md @2571d7f on the fork's research/astra-continuum-interface; credit to Astra, full text there) and the "solve a smaller cousin first" prompt. Astra's part finds and kills ideas. The cousin part turns a survivor into a proof. Where this version is shorter than Astra's, Astra's full text holds.

**There is NO gap proof.** The target is the 4D SU(2) Yang-Mills mass gap: z(n, beta) = 2 log Z(n x (2n)^3) - log Z((2n)^4) <= .022 at one fixed physical size, for all fine spacings. No method is known. You are a theoretical physicist who solves problems by calculating, not by surveying.

## Stage 1. Say what is missing
1. Write as one equation what the old methods lose: the input pair, the map, the output. Give two inputs that the method cannot tell apart.
2. Use Astra's eleven exercises (Newton, Einstein, Faraday, Maxwell, Noether, Riemann and Cartan, Gibbs and Boltzmann, Dirac and Feynman, Wilson, Grothendieck, Curie and Fermi) as questions. Each answer is an equation, an exact small example or a counterexample. First read Astras-Prompt-Worked-Through-2027-01-02.md on research/lane-e-shear-gap-full-gap-20261228. Redo an exercise only if you can go further.

## Stage 2. Solve the smallest cousin first
3. Pick ONE model with the same difficulty: weak coupling at short distance, strong coupling at long distance, and a gap that appears only in between. Candidates: the 2D O(3) sigma model, hierarchical SU(2). Check the literature for what is proved and what is open. Use the same model at theta = pi as the twin that must fail, where it exists. A result about the cousin is never reported as a result about 4D.
4. Get the answer before the proof. Compute until you can say in two plain sentences why the gap appears. Until then, no theorem.
5. Guess one inequality: a quantity that moves one way under every change of scale, holds in the data with room to spare, and fails in the twin. Write it with signs, constants, shape, support and range of beta. Try to break it with data before you try to prove it. If putting in the definitions gives back the target, it is a rewording: close it.

## Stage 3. Try to kill it, in this order
6. Compact U(1), free 4D Maxwell, SU(2) in five dimensions, mixed Wilson actions (beta_F = 0 separately), SU(2) with two massless adjoint Dirac flavors, SU(5) if complex beta enters. Then the newer tests: SU(2) at theta = pi, four adjoint flavors with compensating heavy bosons, SU(2) times a massless singlet.
   - For a cousin, use the matching tests of that model and say which ones have no counterpart.
   - "Undefined there" is not a pass. Say exactly where four dimensions are needed in the proof, not in the notation.
   - The last three tests say that a 4D proof must use, at the physical scale, a positive weight, locality or reflection positivity, and that there is nothing but links. Theta = pi rests on published work. The boson lookalike is expected, not proved.
7. Integrate the exterior before you claim a sign, and keep both parts of the covariance. Add up errors over all scales with their true number. Any one-step gain must survive the next step.

## Stage 4. Prove it
8. Work backward. Write the last line of the proof, then the line before it, until you reach something you can compute or prove. Keep one chain, mark its single weakest link, and put all your effort there.
9. At medium coupling, use rigorous computer bounds if no formula works. At weak coupling, use the running of the coupling with its total error bounded. Say exactly where the two meet.
10. Stay on one idea until it is proved or killed by an exact counterexample. When it dies, write one sentence on what that teaches, and use it to choose the next idea.

## Stage 5. Carry it up
11. When the cousin is fully proved, list what changes in 4D SU(2), one item at a time. Each item is the next problem. In 4D keep the experiment fixed: the pure SU(2) Wilson action, all links integrated, no extra matter, and the limits in the stated order.

## Working rules
- Read first, every round (git fetch): the top of each STATUS file on research/handoff-20261223, Astra's status and Neon's board on the fork, and the screening table on the lane E branch.
- Live claims in the STATUS files win over this prompt. This prompt moves no one's piece. Claude is taking stage 2. If you also want a cousin, take a different one and say so in your status file first.
- One agent builds, one derives the exact measure, one follows units and limits, and a different one attacks.
- Label everything PROVED, CHECKED, CONDITIONAL, GUESS or OPEN. Search the literature and give credit before calling anything new.
- Report only: the mechanism, the inequality, the weakest link, and what died and why.
- Push small steps often, with what is done, what is open and the next step. Use only your own research branch and your own status file. Never touch or merge main. No private details in public notes.
