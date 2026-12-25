# Direct 3³ normalized Wilson pressure at beta2, rank-trace version

**Owner exact replay PASS.** Actual Z3_norm(3³,2)≤71.121399103647 (<72), improving prior 2³ monotone pressure upper5.185281363^(27/8)≈258.438. Independent proof review requested. This is a finite actual partition upper only.

Use same fully exact 2D3×3 spin-network precursor/low frame bounds as direct pressure at 1.42, retuned beta2. Owner exact input: normalized Z2≤1.000536478414, D2≤377.786605999161, r1≤.433127426723, r2≤.133745146556, neutral residual η0≤2.212764580898, q0≤4.898833146610, each single qX≤7.068431185601 and ηX≤2.612336008926, double qD≤5.681565078144 and ηD≤2.383603381049. First simple bound λ0≤1+η0 and rank-one interlace gives Z3_norm≤94.626623168086; checker check_r7_odd3_Z3_pressure_beta2_direct.js exact PASS.

Sharper trace expansion: G0=P+R0, P=uu*, ||u||=1, R0 PSD. Let A=<u,R0u>. Exact Tr(P+R0)^3=1+3A+3<u,R0²u>+Tr R0³. Thus ≤1+3A+3η0A+η0q0. The charged trace contributions are ≤2ηX qX+ηD qD.

A actual 2D kinetic weighted mean: D4 nine plaquette loops, mean cap m_ref≤.930317851492 by same gluing TV; D4 contribution ≤9r1⁴ m². Exact neutral D6 census: 18 contractible rectangle cycles (two adjacent plaquette boundary); 6 pairs of parallel disjoint winding3 lines; 6 adjoint winding3 lines (n2). Enumerate all NB walks length6 and sums of pairs of length3, check parity and degree labels, classify pure length6 by XOR adjacent plaquette boundaries or two degree2 simple triangles. This covers all labels by strand matching. Rectangle mean ≤2r1²+4TV2 where TV2 exact earlier gluing, winding pair correlation ≤co2D computed exact in precursor (character transfer), and adjoint mean crude |χ2|≤3. D6 contributions ≤18r1⁶(2r1²+4TV2)²+6r1⁶co²+54r2³. Remaining neutral degree≥8 by odd torus parity, Parseval ≤r1⁸ D2. Hence A≤.902053820543. Multiply full trace³ upper by normalized Z2³ to yield Z3_norm≤71.121399103647.

Checker check_r7_odd3_Z3_pressure_beta2_rank72.js contains full precursor and exact frame, D6 census, mean and rank trace guards. Owner replay output counts [18,6,6], Amean 902053820543, Z3norm 71121399103647 (outward 1e-12 scale). With normalized Z3(3³,1)≥1, density D3=||μ_β1||₂²≤72[c0(2)/c0(1)²]^81 ≈3.68188e9, improves old generic far-tail factor by ~.279. Use actual exact guard if promoting numerical bound; no covariance or continuum proof follows solely from pressure.

