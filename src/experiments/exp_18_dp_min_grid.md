# exp_18_dp_min_grid

**Status:** STUB (v0.1)
**Audit rows:**
- `4-cell grid on g_crit (Phase 2)`
- `4-cell grid on T_escape(g) (Phase 2)`
in `paper/sections/audit_table.tex`.
**Tests:** Paper III's central numerical prediction directly under
non-zero $\delta p_\min$.

---

## What it measures

For each cell of the 4-cell grid, runs Paper III's tidal-ionization
g-scan (`exp_18`).  Output: $g_\text{crit}(\delta p_\min)$ and
$T_\text{escape}(g, \delta p_\min)$ across the sweep.  This
experiment is the most direct test of impact channels #2-4: how
Paper III's central prediction responds to $\delta p_\min$.

## Inputs

- **Engine selection.**  Same 4-cell grid as `exp_09_dp_min_floor`
  and `exp_12_dp_min_sweep`.
- **$\delta p_\min$ sweep.**  Log-spaced from $10^{-10}$ to $1/4$,
  approximately one decade per step.
- **g range.**  Inherited from Paper III: $g \in [0, g_\text{max}]$
  with $g_\text{max} \approx 2 g_\text{crit}$ to capture the
  monotone decrease and the sharp drop near $g_\text{crit}$.
- **Lattice / simulation parameters.**  Inherited from Paper III's
  `exp_18`; no per-experiment tuning at v0.1.

## Outputs

- `data/exp_18_dp_min_grid.log` -- stdout capture with PASS marker.
- `data/exp_18_dp_min_grid_g_crit.npy` -- structured array:
  `(cell, dp_min, g_crit)`.
- `data/exp_18_dp_min_grid_T_escape.npy` -- structured array:
  `(cell, dp_min, g, T_escape)`.

## Success criteria

Three orthogonal signals:

1. **$g_\text{crit}(\delta p_\min)$ trend in cell (1,2).**
   Monotone shift -> Outcome~B or C (\S\ref{subsec:four_outcomes}
   of `paper/sections/paper_iii_stance.tex`); flat -> Outcome~A.
2. **Cross-engine agreement at matched $\delta p_\min$.**  Cell
   (1,2)'s $g_\text{crit}(\epsilon)$ should match cell (2,2)'s
   $g_\text{crit}(N=1/\epsilon)$ if the cross-engine equivalence
   holds.  Disagreement falsifies
   Definition~\ref{def:cross_engine_equivalence}.
3. **Engine continuity.**  Cell (2,1)'s $g_\text{crit}$ at large $N$
   should approach cell (1,1)'s $g_\text{crit}$ at
   $\text{prob\_floor}=\text{None}$.  Disagreement signals a
   `core3d` engine artefact independent of $\delta p_\min$.

## Phase 4 stance mapping

The data from this experiment maps directly into the Outcome A-D
decision in `paper/sections/paper_iii_stance.tex`:

- Signal 1 flat across all cells -> **Outcome A** (Paper III ships
  unchanged with a footnote).
- Signal 1 monotone, $g_\text{crit}$ shifts by a multiplicative
  factor only -> **Outcome B** (Paper III sharpened).
- Signal 1 shifts $g_\text{crit}$ *and* a separate change in
  $T_\text{escape}(g)$ shape -> **Outcome C** (atomic-ISCO
  redefinition).
- Signal 1 *plus* a discrete jump at some specific $\delta p_\min$
  value pointing to a natural framework constraint ->
  **Outcome D** (parameter-free sharper prediction; pin via
  discrete-probability paper).

## Pending

Not runnable at v0.1; same blocker as the other two experiments.
This is the largest run (~12-20 hours total wall-clock); plan
accordingly.

## Cross-references

- Paper III `exp_18` (upstream-of-record):
  `external/dcl-paper-03-tidal-ionization/src/experiments/exp_18_tidal_ionization.py`.
- Companion notes:
  [`../../notes/four_cell_grid_methodology.md`](../../notes/four_cell_grid_methodology.md),
  [`../../notes/paper_iii_blocking_relationship.md`](../../notes/paper_iii_blocking_relationship.md),
  [`../../notes/dp_min_impact_channels.md`](../../notes/dp_min_impact_channels.md).
- Paper III's $M_\text{min}(d)$ formula
  (Eq.~\ref{eq:roche_limit} of `sections/introduction.tex`) is the
  direct downstream consumer of this experiment's findings.
