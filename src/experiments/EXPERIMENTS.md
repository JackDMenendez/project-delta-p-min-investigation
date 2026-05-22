# Experiment Index

| ID | Status | What it claims | Audit row | Companion doc |
|---|---|---|---|---|
| `exp_09_dp_min_floor` | STUB | Arnold-tongue width as a function of δp_min (impact channel #1) | `Arnold-tongue width floor (Phase 2)` (Table~\ref{tab:audit}) | [exp_09_dp_min_floor.md](exp_09_dp_min_floor.md) |
| `exp_12_dp_min_sweep` | STUB | Hydrogen Bohr-radius recovery vs δp_min; framework-internal upper bound | `Consistency with Paper~I PASS rows under non-zero δp_min (Phase 1)` (Table~\ref{tab:audit}) | [exp_12_dp_min_sweep.md](exp_12_dp_min_sweep.md) |
| `exp_18_dp_min_grid` | STUB | g_crit(δp_min) and T_escape(g, δp_min) across the 4-cell grid; Paper III's central numerical test | `4-cell grid on g_crit (Phase 2)` + `4-cell grid on T_escape(g) (Phase 2)` (Table~\ref{tab:audit}) | [exp_18_dp_min_grid.md](exp_18_dp_min_grid.md) |

All three are STUB at v0.1.  The dependency that prevents Phase 2 from
starting on the `core` engine is the `prob_floor` parameter, which
ships in the planned `dcl-core v0.2.0` release.  The `core3d` cells
of the grid can begin earlier (token granularity is intrinsic to
`core3d`), but the cross-engine comparison requires both sides.

## Status legend

- `STUB` -- audit row added, experiment script in place but not yet
  producing a clean signal.  At v0.1 this includes "not yet runnable"
  (dcl-core dependency pending).
- `PART` -- experiment runs and demonstrates the mechanism but the
  quantitative match is incomplete; specific gap noted in the
  companion doc.
- `PASS` -- experiment confirms the audit row to stated precision.
- `FAIL` -- experiment disconfirms the audit row.  Keep the row;
  failure is evidence too.  Note: a `FAIL` on a *guardrail* row
  (inherited from Paper I -- the hydrogen ground state, the
  Arnold-tongue lock-in) is escalated to Paper I revision, not
  silently downgraded here.

Status here should equal status in `audit_table.tex`.  If they
disagree, the audit table is the authority and this file is wrong.
The `audit_universe.py` master roll-up uses `audit_table.tex` as its
authority and parses each experiment's most recent `data/*.log` for
the actual cached PASS/FAIL marker -- see `../../audit_universe.md`
for the full model.

## Coordination

These experiments do not stand alone.  The `prob_floor` parameter
addition on `dcl_core.core` (planned dcl-core v0.2.0) is the upstream
coordination output; see `../../notes/dcl_core_coordination.md`.
Paper III's audit-table propagation is the downstream output; see
`../../notes/paper_iii_blocking_relationship.md`.
