# exp_09_dp_min_floor

**Status:** STUB (v0.1)
**Audit row:** `Arnold-tongue width floor (Phase 2)` in
`paper/sections/audit_table.tex`.
**Impact channel tested:** #1 -- whether the Arnold-tongue width
$\Delta\omega_\text{tongue}$ has a $\delta p_\min$-set floor.

---

## What it measures

For each cell of the 4-cell grid (two engines × two $\delta p_\min$
regimes), runs Paper I's Arnold-tongue protocol (cf.\ `exp_09` in
`external/dcl/src/experiments/`) and records the measured
$\Delta\omega_\text{tongue}$ as a function of $\delta p_\min$.

## Inputs

- **Engine selection.**  `dcl_core.core` (continuous-amplitude)
  for cells (1,*) and `dcl_core.core3d` (integer-token) for cells
  (2,*).
- **$\delta p_\min$ sweep.**  Log-spaced from $10^{-10}$ to $1/4$,
  approximately one decade per step.  For `core`, this maps to the
  `prob_floor` parameter (requires dcl-core v0.2.1+).  For `core3d`,
  this maps to the token budget $N = 1/\delta p_\min$.
- **Protocol parameters.**  Inherited from Paper I's `exp_09`:
  lattice size, observation duration, frequency-detuning range.  No
  per-experiment tuning at v0.1.

## Outputs

- `data/exp_09_dp_min_floor.log` -- stdout capture; final line
  carries the PASS/PART/FAIL marker for `audit_universe.py`.
- `data/exp_09_dp_min_floor.npy` -- structured array with one row per
  (cell, $\delta p_\min$) point: `cell`, `engine`, `dp_min`,
  `Delta_omega_tongue`, `runtime_s`.

## Success criteria

- **PASS** if $\Delta\omega_\text{tongue}(\delta p_\min)$ is
  monotonically non-decreasing across the sweep in at least 3 of the
  4 cells (and the disagreeing cell's deviation is below a stated
  tolerance).  Impact channel #1 fires; $\delta p_\min$ enters
  $M_\text{min}(d)$ as a prefactor.
- **PART** if the curve shows the right qualitative shape (some
  positive correlation) but quantitative agreement across cells is
  incomplete -- e.g. the $\delta p_\min$-zero limits of the two
  engines disagree.  Cross-engine equivalence question
  ([`../notes/cross_engine_equivalence.md`](../../notes/cross_engine_equivalence.md))
  becomes load-bearing for interpreting the partial result.
- **FAIL** if $\Delta\omega_\text{tongue}$ is flat in
  $\delta p_\min$ across all 4 cells (impact channel #1 does not
  fire); Paper III's $\Delta\omega_\text{tongue}$ is independent of
  the probability quantum.

## Pending

This experiment is not runnable at v0.1.  The `prob_floor` parameter
on `dcl_core.core` ships in dcl-core v0.2.1 (v0.2.0 shipped without
it); until this investigation pins `@v0.2.1`, cells (1,*) cannot be
measured.  Cells (2,*) on `core3d` can
in principle be measured now, but the cross-cell comparison requires
all four; running half the grid in isolation is not informative.

## Cross-references

- Paper I `exp_09` (upstream-of-record):
  `external/dcl/src/experiments/exp_09_*.py`.
- Companion notes:
  [`../../notes/four_cell_grid_methodology.md`](../../notes/four_cell_grid_methodology.md),
  [`../../notes/dp_min_impact_channels.md`](../../notes/dp_min_impact_channels.md).
- Paper III's $M_\text{min}(d)$ derivation (downstream consumer):
  `external/dcl-paper-03-tidal-ionization/notes/quantum_roche_limit.md`.
