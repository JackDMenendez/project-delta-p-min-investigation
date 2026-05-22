# Paper III Blocking Relationship

**Status:** DRAFT
**Purpose:** Document how this investigation's outputs propagate
into Paper III's audit table and paper-text; specify the
coordination order between this hub, `dcl-core`, and Paper III.
**Cited by:** `paper/sections/paper_iii_stance.tex`;
`external/dcl-paper-03-tidal-ionization/notes/dp_min_investigation.md`
(the pointer in the Paper III repo back to this hub).

---

## Setup

Paper III v1.0 deposit is *blocked* by this investigation.  Once
Phase 1-2 outcomes are in, Paper III either:

- Ships unchanged with a footnote (Outcome A);
- Ships with refined audit rows + new paper-text section
  (Outcomes B, C, or D);
- Has its central derivation rewritten (Outcome C only).

This note maps Phase 1-2 outcomes into specific Paper III edits.

## Outcome → Paper III changes

### Outcome A: δp_min has no measurable effect

**Audit-table changes (Paper III):**
- Existing STUB rows for `exp_18` numerical confirmation flip to PASS
  with evidence from cell (1,1) of this investigation's grid.
- New row (optional): "δp_min-insensitivity of the quantum Roche
  limit" -- PASS by reference to this investigation's
  [`exp_18_dp_min_grid`](../src/experiments/exp_18_dp_min_grid.md).

**Paper-text changes:**
- Footnote in introduction citing this investigation as
  "δp_min continuum-limit assumption verified empirically".
- One-sentence acknowledgement in the conclusion.

**dcl-core coordination:**
- `prob_floor` parameter still ships in dcl-core v0.2.0 (the
  parameter is generally useful even if Paper III doesn't depend on
  it).
- Paper III bumps `dcl_core` pin to v0.2.0 (or pins to v0.1.x if
  the precise version doesn't matter).

### Outcome B: δp_min enters as a multiplicative prefactor

**Audit-table changes (Paper III):**
- Existing STUB rows for `exp_18` expand into 4 cell-specific
  rows: PASS for each cell of the grid plus a synthesis row
  "δp_min prefactor pinned at $C \cdot \delta p_\min$".
- New row: "Quantum Roche limit $M_\text{min}(d) = C \cdot
  \delta p_\min \cdot d^3 / R_1$" -- PASS with `C` value reported.

**Paper-text changes:**
- New subsection: "δp_min sensitivity of the quantum Roche limit"
  reporting the multiplicative prefactor.
- Eq.~(\ref{eq:roche_limit}) in Paper III revised to include the
  prefactor.
- Observational predictions (21cm HI, Fe Kα) recomputed with the
  prefactor.

**dcl-core coordination:**
- Same as Outcome A.
- Paper III explicitly pins `dcl_core @v0.2.0` (or later) -- the
  `prob_floor` parameter is now load-bearing for the result.

### Outcome C: δp_min enters structurally

**Audit-table changes (Paper III):**
- Existing atomic-ISCO row (currently STUB) gets a *new functional
  form*; status STUB until the new derivation is written.
- New row: "Atomic-ISCO under non-zero δp_min" with the rewritten
  expression.
- Existing $M_\text{min}(d)$ row may be reworded substantially.

**Paper-text changes:**
- Section 3 (atomic-ISCO derivation) rewritten from the start with
  δp_min as a parameter.
- Sections 4-5 (observational predictions) may shift shape, not
  just magnitude -- 21cm HI inner-edge morphology may have a
  different angular structure; Fe Kα profiles may shift to
  different energies.
- Likely requires v0.2 deposit (intermediate between v0.1 and v1.0)
  as a checkpoint before v1.0 lands.

**dcl-core coordination:**
- Same as Outcome A.
- Paper III pins `dcl_core @v0.2.0` and may need additional
  primitives if the new derivation requires them.

### Outcome D: δp_min has a natural value the framework forces

**Audit-table changes (Paper III):**
- Same shape as Outcome B, plus:
- New row: "δp_min natural value pinned at $\delta p_\min = \text{value}$
  from token-conservation" -- PASS-by-reference to the planned
  discrete-probability paper.
- Observational-prediction rows become *parameter-free* PASS rows
  with specific energy/distance values reported.

**Paper-text changes:**
- Same as Outcome B, with the specific δp_min value substituted in.
- Citation to the planned discrete-probability paper as the source
  for the natural value.

**dcl-core coordination:**
- Same as Outcome B.
- Triggers the discrete-probability paper's pinning work: that
  paper's central showcase becomes "we derive δp_min = $X$ from
  token conservation, and this fixes Paper III's quantum Roche
  limit to within $Y$ percent".

## Coordination order

Once Phase 1-2 of this investigation closes, the release order is
fixed:

1. **This investigation:** Phase 1 + Phase 2 results written into
   `paper/sections/results_4cell_grid.tex`; audit table flipped.
2. **`dcl-core`:** cut v0.2.0 (or equivalent) with `prob_floor`
   parameter on `dcl_core.core`.  Zenodo deposit; cross-list to
   series community.  See
   [`dcl_core_coordination`](dcl_core_coordination.md) for the
   parameter details.
3. **This investigation:** bump `dcl_core` pin from `@main` to
   `@v0.2.0`.  If Phase 4 decides external deposit, do the full
   release flow per `release_notes/README.md`.
4. **Paper III:** bump `dcl_core` pin from its v0.1.x to `@v0.2.0`;
   update audit table per the outcome above; revise paper-text;
   deposit v1.0.
5. (Conditional, Outcome D) **`dcl-discrete-probability`** (planned
   repo): pick up the "what value of δp_min?" question; derive
   the natural value; release.  Paper III's pin is bumped *again*
   after this paper lands -- or v1.1 of Paper III incorporates the
   pinned value as a parameter-free refinement of v1.0.
6. (Conditional, Outcome C or D) **`dcl-mathematics`**: Section 7
   (continuum-limit operators) and Section 8 (Boltzmann motivating
   example) acknowledge δp_min as a parameter of the limit
   machinery.  This is a longer-horizon attachment, not a v1.0
   blocker for any paper.

This order is fixed: `dcl-core` releases before any consumer
bumps its pin.

## Open questions

1. Should this investigation's repo be released to Zenodo at v1.0,
   or only as an internal-reference tag?  Decision rolls into the
   Phase 4 stance decision.  Working assumption: release if Outcome
   B or D fires (the findings have downstream consumers who would
   benefit from a citable artefact); internal tag otherwise.
2. If Outcome C fires, does Paper III need an interim v0.2 deposit
   before v1.0?  Working assumption: yes, to checkpoint the new
   atomic-ISCO derivation before observational predictions land.
3. How fast can `dcl-core` v0.2.0 be cut?  The parameter addition
   is small; Zenodo deposit + the cross-repo bump-and-rebuild
   workflow is the rate-limiter.  Working assumption: 1-2 weeks
   from "we want this" to "Paper III's pin is bumped".

## Pointers

- Related notes: [[dcl_core_coordination]],
  [[four_cell_grid_methodology]],
  [[dp_min_impact_channels]].
- Related paper sections: \S\ref{sec:paper_iii_stance},
  \S\ref{subsec:coordination_order}.
- Related repos: `external/dcl-paper-03-tidal-ionization` (the
  blocked consumer); `external/dcl-core` (the upstream
  coordination point).
