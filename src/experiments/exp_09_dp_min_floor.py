"""
exp_09_dp_min_floor.py
STUB at v0.1.  Will activate once dcl-core has the prob_floor parameter
on dcl_core.core (planned dcl-core v0.2.0).

Re-runs Paper I's Arnold-tongue width measurement (exp_09) across the
4-cell grid, sweeping delta-p-min.  Measures
    Delta_omega_tongue(delta_p_min)
to test impact channel #1: whether the Arnold-tongue width has a
delta-p-min-set floor.

Audit row (paper/sections/audit_table.tex):
    "Arnold-tongue width floor (Phase 2)"
Companion doc:
    src/experiments/exp_09_dp_min_floor.md
Series cross-reference:
    Paper I exp_09 (upstream-of-record), in external/dcl/.
"""

from __future__ import annotations

import sys

# At v0.1 this experiment is STUB.  RUNTIME_BUDGET_SECONDS is None
# because the full grid sweep is multi-hour; audit_universe.py
# --run-quick will skip this.
RUNTIME_BUDGET_SECONDS = None

EXP_ID = "exp_09_dp_min_floor"


def main() -> int:
    """Print STUB marker; explain what's missing.

    Once dcl-core v0.2.0 lands (with prob_floor on dcl_core.core),
    replace this body with:
      - import dcl_core.core and dcl_core.core3d
      - loop over the 4 grid cells: (core, eps=0), (core, eps>0),
        (core3d, large N), (core3d, small N)
      - in each cell: sweep delta-p-min; for each value, run the
        Arnold-tongue protocol (cf. Paper I's exp_09); record
        Delta_omega_tongue
      - save data/exp_09_dp_min_floor_grid.npy with the
        4-cell sweep results
      - decide PASS/PART/FAIL based on whether
        Delta_omega_tongue depends monotonically on delta-p-min
        (PASS for impact channel #1 firing; PART if shape is
        ambiguous; FAIL if the relationship is flat).
    """
    print(f"{EXP_ID} STUB")
    print()
    print("  Pending upstream:")
    print("    - dcl-core v0.2.0 with prob_floor parameter on dcl_core.core")
    print("      (target release; current dcl_core @main does not have it)")
    print()
    print("  Tests:")
    print("    - Impact channel #1: does Delta_omega_tongue have a")
    print("      delta-p-min-set floor?")
    print()
    print("  Grid cells once unblocked:")
    print("    (1,1) core, prob_floor=None")
    print("    (1,2) core, prob_floor=eps, eps in [1e-10, 1/4]")
    print("    (2,1) core3d, large N (N >= 1e6)")
    print("    (2,2) core3d, small/moderate N (N in [4, 1e4])")
    print()
    print("  See companion doc src/experiments/exp_09_dp_min_floor.md")
    print("  and notes/four_cell_grid_methodology.md for the full design.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
