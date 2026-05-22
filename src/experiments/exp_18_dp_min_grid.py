"""
exp_18_dp_min_grid.py
STUB at v0.1.  Will activate once dcl-core has the prob_floor parameter
on dcl_core.core (planned dcl-core v0.2.0).

The 4-cell grid version of Paper III's central numerical experiment
(exp_18).  Measures g_crit(delta-p-min) and T_escape(g, delta-p-min)
across the grid.  This is the experiment that directly tests Paper
III's quantum Roche limit prediction under non-zero delta-p-min.

Audit rows (paper/sections/audit_table.tex):
    "4-cell grid on g_crit (Phase 2)"
    "4-cell grid on T_escape(g) (Phase 2)"
Companion doc:
    src/experiments/exp_18_dp_min_grid.md
Series cross-reference:
    Paper III exp_18 (upstream-of-record, in
    external/dcl-paper-03-tidal-ionization/src/experiments/).
"""

from __future__ import annotations

import sys

# At v0.1 this experiment is STUB.  RUNTIME_BUDGET_SECONDS is None
# because the full grid sweep takes ~4 * Paper III's exp_18 runtime,
# i.e. ~12-20 hours.
RUNTIME_BUDGET_SECONDS = None

EXP_ID = "exp_18_dp_min_grid"


def main() -> int:
    """Print STUB marker; explain what's missing.

    Once dcl-core v0.2.0 lands, replace this body with:
      - import dcl_core.core and dcl_core.core3d
      - loop over the 4 grid cells
      - in each cell: sweep delta-p-min; for each value, run the
        Paper III tidal-ionization protocol (g-scan); measure
        g_crit and T_escape(g)
      - save data/exp_18_dp_min_grid_*.npy with the full sweep
      - decide PASS/PART/FAIL based on:
          1) Does g_crit shift monotonically with delta-p-min in
             cell (1,2)?  (Direct test of impact channels #1 and #2.)
          2) Does cell (1,2)'s g_crit(eps) match cell (2,2)'s
             g_crit(N=1/eps) at matched delta-p-min?  (Cross-engine
             equivalence empirical test.)
          3) Does cell (2,1) approach cell (1,1) as N -> infinity?
             (Engine continuity check.)
      - report which Phase 4 outcome the data points to (A/B/C/D).
    """
    print(f"{EXP_ID} STUB")
    print()
    print("  Pending upstream:")
    print("    - dcl-core v0.2.0 with prob_floor parameter on dcl_core.core")
    print("    - Paper I's exp_18 source-of-record (junctioned at")
    print("      external/dcl-paper-03-tidal-ionization/src/experiments/)")
    print()
    print("  Tests:")
    print("    - g_crit(delta-p-min) across all 4 cells (Phase 2 deliverable)")
    print("    - T_escape(g, delta-p-min) across all 4 cells")
    print("    - Cross-engine equivalence (cells (1,2) vs (2,2) at matched")
    print("      delta-p-min)")
    print("    - Engine continuity (cell (2,1) -> cell (1,1) as N -> inf)")
    print()
    print("  Expected wall-clock once runnable: ~12-20 hours for the full grid")
    print("  (Paper III's exp_18 is ~3-5 hours per cell).")
    print()
    print("  See companion doc src/experiments/exp_18_dp_min_grid.md")
    print("  and notes/four_cell_grid_methodology.md for the full design.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
