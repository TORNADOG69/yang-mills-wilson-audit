# Restricted Wilson thin-slab estimates and limits

Draft research in 4D SU(2) Wilson lattice gauge theory. This is **not a proof of the continuum Yang–Mills mass gap**.

- [Boundary covariance in a clean thin slab](Wilson-Clean-Thin-Slab-Covariance.md) and [interface response](Wilson-Thin-Slab-Interface-Response.md): fixed ends and fixed convex caps, with explicit finite-depth conditions and an inverse-depth influence bound. [Nonuniform layers](Wilson-Thin-Slab-Nonuniform-Layers.md) extends the comparison to depth-dependent curvature deficits.
- [Failure of pointwise convexity in deep clean slabs](Wilson-Clean-Slab-Negative-Curvature.md): an actual Wilson horizontal variation. [The registered shear](Wilson-Negative-Direction-Registered-Shear.md) can couple locally to such a variation; this is not a result about typical configurations or the limiting energy spectrum.
- [Why all-clean cuts cannot be retained](Wilson-Signed-Global-Clean-Cut-Obstruction.md): in the normalized two-cut amplitude, restricting the entire cut to shrinking plaquette caps loses the signal.

The missing step is a bound on signed correlations across many slabs with fluctuating interfaces and defects. The numerical and exact arithmetic checks do not imply that bound.

Reproduce the checked examples with `python check_wilson_clean_slab.py` (requires NumPy and SciPy). The included JSONL records the original output.
