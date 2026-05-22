# Four-Cell Grid Methodology

**Status:** DRAFT
**Purpose:** Document the Phase 2 experimental design -- two engines
crossed with two $\delta p_\min$ regimes -- and the audit-row to
experiment-script mapping.
**Cited by:** `paper/sections/numerical_methodology.tex`; experiment
companion docs.

---

## Setup

Phase 2 is the numerical probe phase of the investigation.  The
design is a 4-cell grid:

|                                  | $\delta p_\min \approx 0$ (baseline) | $\delta p_\min > 0$            |
|---|---|---|
| **`dcl_core.core`** (continuous-amplitude) | cell (1,1)               | cell (1,2)                     |
| **`dcl_core.core3d`** (integer-token)      | cell (2,1)               | cell (2,2)                     |

Each cell receives the full sweep of three experiments
([[exp_09_dp_min_floor]], [[exp_12_dp_min_sweep]],
[[exp_18_dp_min_grid]]).  Total: $4 \times 3 = 12$ data records.

## Why a grid, not a single sweep

A single 1D sweep of $\delta p_\min$ on a single engine confounds
three signals:

1. The *physical* effect of $\delta p_\min$ on the framework.
2. The *engine-architecture* contribution (clamp vs token granularity).
3. Numerical-implementation artefacts (floating-point precision,
   Bresenham residual, etc.).

A 4-cell grid separates them:

- Cells (1,1) and (2,1) at $\delta p_\min \to 0$ test
  engine-architecture (signal 2) in isolation -- if they disagree
  even at the continuous limit, the engines are not measuring the
  same physics.
- Cells (1,2) and (2,2) at matched $\delta p_\min$ test the
  cross-engine equivalence (signal 1 vs signal 2 separation) --
  see [[cross_engine_equivalence]].
- Diagonals (1,1) vs (2,2) and (1,2) vs (2,1) measure the
  $\delta p_\min$ effect through different engine paths.

If the grid is internally consistent, signal 1 (the physical
$\delta p_\min$ effect) is extractable.  If it isn't, the
inconsistency is itself the headline result.

## $\delta p_\min$ sweep design

Log-spaced from $10^{-10}$ to $1/4$, approximately one decade per
step.  The endpoints are motivated:

- **$10^{-10}$**: deep into the floating-point representable range.
  Effectively continuous; cell (1,2) at this value should agree with
  cell (1,1).
- **$1/4$**: speculative natural value (token-conservation
  argument; see `notes/dcl_core_coordination.md`).  Cell (1,2) /
  (2,2) at this value tests whether the framework's predictions are
  robust at the most aggressive plausible floor.

Intermediate points: $10^{-9}, 10^{-8}, \ldots, 10^{-2}, 10^{-1}$,
plus targeted samples near suspected transition points (TBD from
Phase 2 first-pass output).

For `core3d`, the corresponding token budgets are $N = 1/\delta p_\min$:
$N \in \{10^{10}, \ldots, 4\}$.  Below $N = 10$ the engine's
own conservation guarantees may become marginal -- worth running but
treating as exploratory rather than load-bearing.

## Audit-row → experiment mapping

| Audit row | Experiment | What flips it from STUB |
|---|---|---|
| Operational meaning of $\delta p_\min$ pinned (Phase 1) | (none; theoretical) | Phase 1 paper-text commitment |
| Consistency with Paper I PASS rows | `exp_12_dp_min_sweep` | Bohr-radius recovery sweep produces a clean upper bound |
| Cross-engine equivalence | (Phase 1 theoretical + `exp_18_dp_min_grid` empirical) | Theorem or counter-example; or cells (1,2)/(2,2) agreement |
| 4-cell grid on $g_\text{crit}$ | `exp_18_dp_min_grid` | Grid sweep produces $g_\text{crit}(\delta p_\min)$ |
| 4-cell grid on $T_\text{escape}(g)$ | `exp_18_dp_min_grid` | Same experiment, $T_\text{escape}$ output |
| Arnold-tongue width floor | `exp_09_dp_min_floor` | Sweep produces $\Delta\omega_\text{tongue}(\delta p_\min)$ |
| Observational signature paths | (Phase 3 notes; non-blocking) | Phase 3 candidate list narrows to 1-2 leads |
| Paper III stance decision | (synthesis from above) | Phase 1-2 audit rows resolved enough to pick A/B/C/D |

## Success / failure read-out

The Phase 4 stance decision reads off the grid:

- **Outcome A** (Paper III unchanged): all 4 cells' $g_\text{crit}$,
  $\Delta\omega_\text{tongue}$, and $E_n$ are flat in $\delta p_\min$
  across the sweep.  The framework is $\delta p_\min$-insensitive.
- **Outcome B** (multiplicative prefactor): cell (1,2)'s
  $g_\text{crit}$ and $\Delta\omega_\text{tongue}$ shift
  monotonically; cell (2,2) agrees; shape (the $d^3$ dependence)
  is preserved.
- **Outcome C** (structural change): cell (1,2) and (2,2) shift
  with *different functional form* -- not a multiplicative
  prefactor.  The Roche limit formula is rewritten.
- **Outcome D** (natural value pinned): a specific $\delta p_\min$
  value emerges where $g_\text{crit}$ or
  $\Delta\omega_\text{tongue}$ shows a discrete transition.  This
  value becomes the framework's natural $\delta p_\min$, and Paper
  III's predictions sharpen accordingly.

## Open questions

1. Should we add a 5th column (or row) for an intermediate
   $\delta p_\min$ regime?  The current binary $\approx 0$ vs $> 0$
   may miss a transitional regime.  Working assumption: no -- the
   log-spaced sweep within each "$> 0$" cell covers the transitional
   regime if it exists.
2. Are the three experiments enough?  Specifically: do we need an
   `exp_NN_dp_min_phase` to test for Candidate C
   ([[dp_min_definition]] § Phase-quantum floor) separately?
   Working assumption: no, but flag for Phase 1 review.
3. How do we handle the case where one cell takes 10x longer than
   another?  `core3d` at small $N$ may be much faster than `core` at
   small $\epsilon$.  Working assumption: report runtime per cell;
   don't force equal compute budgets.

## Pointers

- Related notes: [[dp_min_definition]],
  [[cross_engine_equivalence]],
  [[dp_min_impact_channels]],
  [[dcl_core_coordination]],
  [[paper_iii_blocking_relationship]].
- Related paper sections:
  \S\ref{sec:numerical_methodology},
  \S\ref{sec:results_4cell_grid}.
- Related experiments: all three under
  `src/experiments/exp_NN_dp_min_*`.
