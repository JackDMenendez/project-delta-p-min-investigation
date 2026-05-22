"""
exp_12_dp_min_sweep.py
STUB at v0.1.  Will activate once dcl-core has the prob_floor parameter
on dcl_core.core (planned dcl-core v0.2.0).

Re-runs Paper I's hydrogen-ground-state recovery (exp_12) across the
4-cell grid, sweeping delta-p-min.  Finds the largest delta-p-min at
which the Bohr radius is still recoverable within Paper I's tolerance
-- a *framework-internal upper bound* on delta-p-min.

Audit row (paper/sections/audit_table.tex):
    "Consistency with Paper I PASS rows under non-zero delta-p-min (Phase 1)"
Companion doc:
    src/experiments/exp_12_dp_min_sweep.md
Series cross-reference:
    Paper I exp_12 (upstream-of-record; the guardrail PASS row),
    in external/dcl/.
"""

from __future__ import annotations

import sys

# At v0.1 this experiment is STUB.  RUNTIME_BUDGET_SECONDS is None
# because the full grid sweep is multi-hour.
RUNTIME_BUDGET_SECONDS = None

EXP_ID = "exp_12_dp_min_sweep"


def main() -> int:
    """Print STUB marker; explain what's missing.

    Once dcl-core v0.2.0 lands, replace this body with:
      - import dcl_core.core and dcl_core.core3d
      - loop over the 4 grid cells
      - in each cell: sweep delta-p-min; for each value, run the
        Paper I hydrogen-ground-state protocol; measure the
        ground-state energy E_n and the Bohr-radius equivalent
      - find the largest delta-p-min at which |E_n - E_n_Paper_I|
        remains below Paper I's tolerance (four sig figs)
      - save data/exp_12_dp_min_sweep_grid.npy with the
        4-cell results
      - decide PASS/PART/FAIL.  Two distinct signals:
          1) Does an upper bound exist within the swept range?
             (PASS / PART)
          2) Does the upper bound agree across all 4 cells?
             (cross-engine equivalence check)
    """
    print(f"{EXP_ID} STUB")
    print()
    print("  Pending upstream:")
    print("    - dcl-core v0.2.0 with prob_floor parameter on dcl_core.core")
    print()
    print("  Tests:")
    print("    - Guardrail: at what delta-p-min does Paper I's exp_12")
    print("      stop recovering the Bohr radius?  Upper bound on")
    print("      delta-p-min from inside the framework.")
    print()
    print("  Grid cells once unblocked:")
    print("    (1,1) core, prob_floor=None")
    print("    (1,2) core, prob_floor=eps, eps in [1e-10, 1/4]")
    print("    (2,1) core3d, large N")
    print("    (2,2) core3d, small/moderate N")
    print()
    print("  Note: a FAIL on the guardrail row at any delta-p-min within")
    print("  the swept range is *escalated*, not silently downgraded.")
    print("  See CLAUDE.md 'What NOT to Change' for the guardrail policy.")
    print()
    print("  See companion doc src/experiments/exp_12_dp_min_sweep.md")
    return 0


if __name__ == "__main__":
    sys.exit(main())
