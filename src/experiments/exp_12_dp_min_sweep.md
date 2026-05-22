# exp_12_dp_min_sweep

**Status:** STUB (v0.1)
**Audit row:** `Consistency with Paper I PASS rows under non-zero
δp_min (Phase 1)` in `paper/sections/audit_table.tex`.
**Tests:** the guardrail -- at what $\delta p_\min$ does Paper I's
hydrogen-ground-state PASS row stop being recoverable?

---

## What it measures

For each cell of the 4-cell grid, runs Paper I's
hydrogen-ground-state protocol (cf.\ `exp_12` in
`external/dcl/src/experiments/`) and records the ground-state
energy $E_n(\delta p_\min)$ across a sweep.  The largest $\delta p_\min$
at which the recovered $E_n$ stays within Paper I's tolerance (four
significant figures) is the framework-internal upper bound on
$\delta p_\min$.

## Inputs

- **Engine selection.**  Same as `exp_09_dp_min_floor` (4 grid cells).
- **$\delta p_\min$ sweep.**  Log-spaced from $10^{-10}$ to $1/4$.
- **Tolerance.**  Paper I's four-significant-figure agreement with
  the Bohr-formula value.  See `external/dcl/CITATION.cff` for the
  precision claim.

## Outputs

- `data/exp_12_dp_min_sweep.log` -- stdout capture with PASS marker.
- `data/exp_12_dp_min_sweep.npy` -- structured array of
  $(E_n, r_\text{Bohr})(\text{cell}, \delta p_\min)$.

## Success criteria

This audit row tests a *guardrail*.  The semantics are inverted from
a standard experiment:

- **PASS** if an upper bound on $\delta p_\min$ is found within the
  sweep -- i.e.\ at some $\delta p_\min^\text{max} < 1/4$, $E_n$
  deviates from Paper I's value by more than the tolerance.  PASS
  means *the guardrail is informative* and pins a value the rest of
  the investigation must respect.
- **PART** if no upper bound is found within the sweep -- $E_n$
  remains within tolerance even at $\delta p_\min = 1/4$.  Then the
  framework places no internal upper bound on $\delta p_\min$ from
  the hydrogen ground state; another guardrail must do it (Phase 3
  observational, possibly).
- **FAIL** if $E_n$ disagrees with Paper I's value *at
  $\delta p_\min \to 0$* in any cell -- the engine itself fails to
  reproduce Paper I.  This is the dangerous outcome: it signals a
  potential bug in the engine (or a deeper inconsistency between
  Paper I's framework and one of the new engines).  Escalated, not
  absorbed.

## Cross-engine equivalence check

If cells (1,1) and (2,1) (both at $\delta p_\min \to 0$) disagree by
more than the Paper I tolerance, that disagreement is itself a result
-- the two engines do not agree on Paper I's PASS row in the
continuous limit.  This is logged but does not flip the audit row to
FAIL; instead, it sharpens the cross-engine-equivalence question for
`notes/cross_engine_equivalence.md`.

## Pending

Not runnable at v0.1; same blocker as `exp_09_dp_min_floor`
(dcl-core v0.2.0 with `prob_floor` on `dcl_core.core`).

## Cross-references

- Paper I `exp_12` (upstream-of-record):
  `external/dcl/src/experiments/exp_12_*.py`.
- Companion notes:
  [`../../notes/four_cell_grid_methodology.md`](../../notes/four_cell_grid_methodology.md),
  [`../../notes/cross_engine_equivalence.md`](../../notes/cross_engine_equivalence.md).
- Paper III's $M_\text{min}(d)$ derivation uses Paper I's $R_1$
  (Bohr radius) as input -- if $R_1$ shifts under $\delta p_\min$,
  $M_\text{min}(d)$ inherits the shift.  See impact channel #1 in
  [`../../notes/dp_min_impact_channels.md`](../../notes/dp_min_impact_channels.md).
