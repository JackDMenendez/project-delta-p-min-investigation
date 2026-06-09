# dcl-core Coordination (`prob_floor` Parameter)

**Status:** DRAFT
**Purpose:** Specify the `prob_floor` parameter addition on
`dcl_core.core` that this investigation requires; document the
coordination workflow between this hub, `dcl-core`, and downstream
consumers.
**Cited by:** `paper/sections/paper_iii_stance.tex`
\S `subsec:coordination_order`; CLAUDE.md's "Cross-repo coordination"
section.

---

## Setup

This investigation's Phase 2 numerical probe requires
`dcl_core.core` (the continuous-amplitude engine) to expose a
`prob_floor` parameter.  Without it, cells (1,*) of the 4-cell grid
cannot be measured.  This note specifies the parameter's API and
the release that ships it.

## API specification

The `prob_floor` parameter is added to the amplitude-update
primitives in `dcl_core.core`.  Suggested signature:

```python
class CausalSession:
    def __init__(
        self,
        lattice: OctahedralLattice,
        *,
        prob_floor: float | None = None,
        ...
    ):
        """
        prob_floor: float | None
            Minimum per-site probability (= |amplitude|^2).  When a
            tick produces a per-site probability below prob_floor,
            the amplitude is renormalised so |amplitude|^2 ==
            prob_floor exactly, with phase preserved.  After the
            per-site floor is applied, the joint state is
            renormalised so sum(probabilities) == 1 (preserving the
            A=1 unity constraint).
            None (default): no clamp; current behaviour preserved.
        """
```

Properties:

1. **Backwards compatible.**  `prob_floor=None` (default) preserves
   the current behaviour exactly.  Existing experiments that don't
   pass the parameter see no change.
2. **Per-site, not per-pair / per-edge.**  The floor applies to the
   probability at each lattice node.  More elaborate flooring
   schemes (per-edge, per-plaquette) are out of scope for v0.2.0.
3. **Phase-preserving.**  The amplitude $\psi$ is renormalised in
   magnitude (`|psi|^2 = prob_floor`) but its phase is unchanged.
4. **Unity-preserving.**  After the per-site floor, the joint state
   is renormalised so $\sum p_i = 1$ exactly.  The unity-preservation
   step prevents `prob_floor` from breaking the $\mathcal{A} = 1$
   axiom.

## Release plan: dcl-core v0.2.1

**CORRECTION (2026-06-09).**  `dcl-core v0.2.0` shipped on 2026-06-07
WITHOUT `prob_floor` -- it carried the cross-validation layer and the
core3d two-frame naming retrofit instead.  `prob_floor` ships in
**`dcl-core v0.2.1`**, released as a PATCH (it is purely opt-in and
backward-compatible -- `prob_floor=None` is bit-for-bit the v0.2.0
engine -- so it does not warrant the MINOR this note originally
assumed).  Pin against `@v0.2.1`.

Deliverables in v0.2.1:

- `prob_floor` parameter on `dcl_core.core.CausalSession`.
- Unit tests in `tests/` verifying:
  - `prob_floor=None` produces exactly the same results as
    pre-v0.2.0 (regression test).
  - `prob_floor=ε` clamps small amplitudes correctly.
  - The joint-state $\sum p_i = 1$ unity constraint holds after
    each tick at all `prob_floor` values.
  - Phase is preserved.
- A `tests/test_prob_floor_a1_consistency.py` file specifically
  exercising the A=1 unity constraint under non-zero `prob_floor`.
- Updated `docs/` reference for the parameter.

Optional but recommended:

- An `experiments/exp_NN_prob_floor_diag.py` diagnostic in
  `dcl-core`'s own experiments tree that exercises the parameter
  in isolation.

## Coordination workflow

The cross-repo workflow is documented at the framework level in
`project-cross-repo-release-coordination` (planned memory entry).
The specific sequence for this investigation:

1. **This investigation (now):** scaffold + audit table seeded;
   experiment stubs printing STUB until the parameter ships.
   *(Current state at v0.1.)*
2. **`dcl-core` work:** implement the parameter per the API
   above; pass unit tests; tag v0.2.1; Zenodo-deposit; cross-list
   to the series community.  *(Done 2026-06-09: parameter + tests
   landed; tag/deposit pending.)*
3. **This investigation:** bump `virtual-env-requirements.txt` pin
   from `dcl_core @main` to `dcl_core @v0.2.1`.  Reactivate the
   experiment scripts (replace STUB bodies with real
   implementations).  Run Phase 2.
4. **Paper III:** bump `dcl_core` pin from v0.1.x to v0.2.1.
   Refresh paper-text per
   [[paper_iii_blocking_relationship]] outcome mapping.
5. **(Conditional)** Other consumers (`dcl-mathematics`,
   `dcl-discrete-probability`) bump if/when their work depends on
   the parameter.

## Risks and mitigations

- **Risk: `prob_floor` interacts badly with `TickScheduler`.**
  The tick rule schedules per-pair updates; the floor is per-site.
  If the floor is applied between pair updates, the partial state
  may not satisfy unity until all pairs in a tick are done.
  *Mitigation:* apply the floor at end-of-tick (after all pair
  updates), not mid-tick.  Verify in unit tests.
- **Risk: floor causes amplitude collapse to a fixed point.**
  If many sites hit the floor simultaneously, the unity-renormalise
  step may push all amplitudes to similar values, killing the
  dynamics.  *Mitigation:* sweep `prob_floor` from $10^{-10}$ in
  Phase 2 to catch the onset of this regime; the audit row
  "Consistency with Paper I PASS rows under non-zero δp_min"
  (Phase 1) captures this signal.
- **Risk: cross-engine equivalence fails empirically.**  Cells
  (1,2) and (2,2) at matched $\delta p_\min$ may disagree because
  the per-site floor in `core` is not physically equivalent to the
  token-truncation floor in `core3d`.  *Mitigation:* design
  acknowledges this possibility; see [[cross_engine_equivalence]].
  Not a risk to mitigate -- a finding to report.

## Open questions

1. Should `prob_floor` be a scalar or a per-site array?  Working
   assumption: scalar (uniform floor across the lattice).
   Non-uniform floors are a future extension.
2. Should there be a *complementary* `prob_ceiling = 1 - prob_floor`
   on the high side?  The naive floor breaks symmetry between
   "small" and "large" probabilities.  Working assumption: no --
   the symmetric ceiling is restored by the unity renormalisation
   step, which forces $\sum p_i = 1$ regardless.  Verify in unit
   tests.
3. Should we expose `prob_floor` on `dcl_core.core3d` too?  `core3d`
   has the floor intrinsically (via $N$), but an additional
   "soft floor" on top might be useful for matching experiments.
   Working assumption: no -- keep `core3d`'s knob as $N$ alone.

## Pointers

- Related notes: [[four_cell_grid_methodology]],
  [[paper_iii_blocking_relationship]],
  [[cross_engine_equivalence]].
- Related paper sections:
  \S\ref{subsec:engine_core},
  \S\ref{subsec:coordination_order}.
- Related repos: `external/dcl-core` (the upstream coordination
  point); `external/dcl-paper-03-tidal-ionization` (the downstream
  consumer waiting on this).
