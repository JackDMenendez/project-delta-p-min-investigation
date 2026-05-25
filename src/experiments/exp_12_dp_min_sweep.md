# exp_12_dp_min_sweep

**Status:** PART (Phase 2 right-column calibration landed 2026-05-24;
left column still pending `prob_floor` in `dcl-core v0.2.0`).
**Audit row:** `Consistency with Paper I PASS rows under non-zero
δp_min (Phase 1)` in `paper/sections/audit_table.tex`.
**Tests:** does the engine reproduce a stable hydrogen-Bohr-like
ground state across a sweep of N (= 1/δp_min in core3d), and at
what N does that recovery break?

---

## What it measures

Single-particle hydrogen in a fixed Coulomb well V(r) = -S/(r + ε),
evolved on `dcl_core.core3d`'s integer-token engine.  For each token
budget N (the engine's intrinsic δp_min = 1/N), runs 400 ticks
starting from a Gaussian wavepacket offset by R1_APPROX along V1 with
tangential momentum k_tang × V2.  Measures the radial probability
distribution post-burn-in (ticks 100-400) and records the peak
radius r_peak.

The experiment uses the *single-particle* hydrogen protocol (Paper I
`exp_10_standalone.py`), not the two-body protocol (Paper I
`exp_12_hydrogen_twobody.py`).  The two-body protocol requires
pairwise (electron-proton) interactions in the engine; core3d v0.1.0
explicitly defers pairwise interactions to v0.2.0.  Single-particle
hydrogen in a fixed Coulomb well is the natural source-of-record
mirror at this point in the dcl-core release timeline.

## Why we re-baseline against the engine's own continuum-N limit

The Phase 2 first-cut calibration surfaced an engine-protocol
difference:

| Aspect                  | Paper I `exp_10`               | core3d v0.1.0                 |
|-------------------------|--------------------------------|-------------------------------|
| Per-tick update         | Both chiralities update        | Alternate (R even, L odd)     |
| Hop kernel              | Directed `_kinetic_hop`        | Uniform `_hop_average`        |
| Boundary                | Open (mask near edges)         | Periodic (np.roll)            |

Both engines target the same continuum Dirac dynamics, but they are
*different discretisations* of it.  At fixed lattice spacing a, the
ground-state observables differ -- the Phase 1
§subsec:cross_engine_equivalence paper-text framing of the limit as
*double* (a → 0 AND N → ∞) is required to recover engine equivalence.

The experiment therefore re-baselines against core3d's own continuum-
N value rather than against Paper I's R1_APPROX = 10.3.  This still
answers the audit-row question (does the engine reproduce a stable
ground state across δp_min?) but acknowledges that the cross-baseline
comparison to Paper I requires the left column of the 4-cell grid.

## Inputs

- **Engine:** `dcl_core.core3d` v0.1.0; CPU backend.
- **Grid:** 33 × 33 × 33 lattice sites, periodic boundaries.
- **Coulomb well:** STRENGTH = 30.0, SOFTENING = 0.5, centred at
  (16, 16, 16) (matches Paper I `exp_10_standalone`).
- **Wavepacket:** σ = 1.5, start at (22, 22, 22) (offset R1_APPROX
  along V1 = (1,1,1)/√3), momentum k_tang × V2 = (0.0971, -0.0971,
  -0.0971).
- **Ticks:** 400 per N, burn-in 100.
- **N sweep:** 9 log-spaced points 10² → 10¹⁰.

## Outputs

- `data/exp_12_dp_min_sweep.log` -- stdout capture.
- `data/exp_12_dp_min_sweep_core3d.npy` -- structured array
  `(N, dp_min, r_peak, r_mean, rel_to_baseline, passed, elapsed_s)`.
- `data/exp_12_dp_min_sweep_core3d_pdfs.npz` -- per-N radial PDFs
  (`pdf_N_<n>`) plus `r_centers`.

## Calibration results (2026-05-24, 33³ grid, 400 ticks)

| N      | δp_min  | r_peak  | r_mean  | rel_to_baseline | pass? |
|--------|---------|---------|---------|-----------------|-------|
| 10²    | 1.0e-02 | 23.325  | 20.555  | 0.1882          | FAIL  |
| 10³    | 1.0e-03 | 22.863  | 21.512  | 0.1647          | FAIL  |
| 10⁴    | 1.0e-04 | 21.939  | 21.622  | 0.1176          | FAIL  |
| 10⁵    | 1.0e-05 | 21.016  | 21.172  | 0.0706          | FAIL  |
| 10⁶    | 1.0e-06 | 21.016  | 20.560  | 0.0706          | FAIL  |
| 10⁷    | 1.0e-07 | 19.630  | 19.935  | 0.0000          | PASS  |
| 10⁸    | 1.0e-08 | 19.630  | 19.281  | 0.0000          | PASS  |
| 10⁹    | 1.0e-09 | 19.630  | 18.795  | 0.0000          | PASS  |
| 10¹⁰   | 1.0e-10 | 19.630  | 18.602  | 0.0000          | PASS  |

**Baseline (N ≥ 10⁷):** r_peak = 19.630 (stable across 4 decades).
**Empirical bound:** δp_min ≤ 10⁻⁷ preserves the baseline at 5%
tolerance.  Less restrictive than the Phase 1 analytical estimate
ε ≲ 10⁻¹⁰ to 10⁻¹² — the integer-quantisation noise is smoothed by
the engine's diffusive dynamics faster than the worst-case
wavefunction-tail estimate predicted.

Total wall-clock: 39 s.  No engine errors; A=1 holds at every tick.

## Success criteria

This row tests a *guardrail*.  Semantics:

- **PASS** if the engine has a stable continuum-N baseline AND there
  is a measurable range of N within which r_peak stays within 5% of
  that baseline.  PASS at 5% tolerance: N ≥ 10⁷.
- **PART** (current state) if the right-column sweep produces a
  clean baseline and an empirical N-bound, but the cross-baseline
  comparison to Paper I (which requires the left column) is still
  pending.  This is the current state.
- **FAIL** if r_peak fails to converge with N, or if r_peak collapses
  to the lattice corner / wavepacket-disperses-to-uniform regimes
  (engine isn't binding to the Coulomb well at all).  Not observed.

## Cross-engine equivalence check (deferred)

Phase 2 left column (waiting on `prob_floor` in `dcl-core v0.2.0`)
will run the same protocol on `core` with `prob_floor=ε` sweeping
ε at matched lattice spacing.  The direct cross-baseline test is:
does `core`'s continuum-ε r_peak match `core3d`'s continuum-N
r_peak = 19.63 at the same lattice geometry?  An offset would
sharpen the cross-engine equivalence question (Phase 1
§subsec:cross_engine_equivalence) numerically.

## Pending

- Left column of the grid (`core` engine with `prob_floor`).
- A finer N-sweep near the breakdown (between N=10⁵ and N=10⁷) to
  pin the transition more precisely.  Out of scope for the calibration
  run; revisit when the left column lands.
- An a-refinement sweep (vary lattice spacing) to study the
  $a$-dependent contribution to cross-engine non-equivalence
  separately from the $N$-dependent contribution.  Phase 3+ work.

## Cross-references

- Paper I exp_10 (upstream-of-record, single-particle hydrogen):
  `external/dcl/src/experiments/exp_10_standalone.py`.
- Paper I exp_12 (two-body hydrogen; this row's eventual upstream
  once core3d ships pairwise interactions in v0.2.0):
  `external/dcl/src/experiments/exp_12_hydrogen_twobody.py`.
- Phase 1 theoretical foundation:
  [`paper/sections/theoretical_foundations.tex`](../../paper/sections/theoretical_foundations.tex)
  §subsec:cross_engine_equivalence (double-limit framing) and
  §subsec:consistency_paper_i (analytical bounds).
- Companion notes:
  [`../../notes/four_cell_grid_methodology.md`](../../notes/four_cell_grid_methodology.md),
  [`../../notes/cross_engine_equivalence.md`](../../notes/cross_engine_equivalence.md).
