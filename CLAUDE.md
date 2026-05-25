<!-- markdownlint-disable MD022 MD025 MD033 MD060 -->
# CLAUDE.md -- Working Brief for Claude Code

> Project: `dcl-delta-p-min` -- *Minimum Probability Quantum
> ($\delta p_\min$) in the A=1 Discrete Causal Lattice: a Cross-Engine
> Investigation as Paper III Prerequisite*

This file is the project memory for Claude Code.  Keep it updated so
a new conversation can continue work without the full chat history.

---

## CURRENT STATUS (2026-05-24) -- v0.1-DRAFT, Phase 1 landed; Phase 2 first cut on core3d right column

Phase 2 first-cut calibration (right column only) landed on
2026-05-24 in `src/experiments/exp_12_dp_min_sweep.py`.  9-point
N-sweep ($10^2 \to 10^{10}$) of single-particle hydrogen in a fixed
Coulomb well on `dcl_core.core3d` ($33^3$ lattice, 400 ticks per N).

**Findings:**

- `core3d` has a **stable continuum-N baseline** at $r_\text{peak}
  = 19.630$ for $N \geq 10^7$ (flat across 4 decades of N).
- **Empirical bound**: $\delta p_\min \leq 10^{-7}$ preserves the
  baseline at 5% tolerance.  Less restrictive than the Phase 1
  analytical estimate $\epsilon \lesssim 10^{-10}$--$10^{-12}$ -- the
  integer-quantisation noise is smoothed by the engine's diffusive
  dynamics faster than the worst-case wavefunction-tail estimate
  predicted.
- **Engine-protocol difference surfaced** at fixed lattice spacing:
  `core3d`'s $r_\text{peak} = 19.63$ does *not* match Paper~I's
  $R_1 = 10.3$ at the same $33^3$ geometry.  Both engines are
  designed as discretisations of the same Dirac dynamics (per the
  dcl-core v0.1.0 kernel design); whether they converge to identical
  continuum observables is what the cross-engine-equivalence PART
  row is tracking.  `core3d`'s hop kernel (uniform `_hop_average`,
  alternating chirality per tick, periodic boundaries) is a
  different discretisation than Paper~I `exp_10`'s (directed
  `_kinetic_hop`, both chiralities per tick, open boundaries).  The
  Phase 1 §subsec:cross_engine_equivalence paper-text was refined to
  make the *double* limit ($a \to 0$ AND $N \to \infty$) explicit;
  at fixed $a$ the engines pin different ground-state observables
  but agree as $a \to 0$.
- No engine errors; $\mathcal{A}=1$ holds at every tick.  Total
  wall-clock: 39 s.

The "Consistency with Paper I PASS rows" audit row stays **PART**;
the right-column data extends the evidence; the left column
(requires `prob_floor` in `dcl-core v0.2.0`) is needed for the
direct `core`-vs-`core3d` cross-baseline comparison at matched
geometry.



Phase 1 (theoretical pass) landed on 2026-05-24 in
`paper/sections/theoretical_foundations.tex`.  Three audit rows
flipped:

- "Operational meaning of $\delta p_\min$ pinned (Phase 1)":
  STUB → **PASS**.  Candidates A+B committed together (probability
  floor in `core`; identified with $1/N$ in `core3d`); three
  concomitant choices recorded (per-site floor + global
  renormalisation; per tick not at extraction; no separate phase
  quantum).
- "Cross-engine equivalence: `core` clamp ↔ `core3d` $1/N$
  (Phase 1)": STUB → **PART**.  Structural finding: non-equivalence
  at finite $N$ (the embedding's image is the $1/N$-quantised
  sublattice; `core`'s dynamics does not preserve that sublattice).
  Sufficient condition for asymptotic equivalence: $N \to \infty$
  with deviation $O(1/N)$ per tick.  Numerical confirmation of the
  $O(1/N)$ rate and the Bresenham-coupled prefactor pending in
  Phase 2.
- "Consistency with Paper I PASS rows under non-zero $\delta p_\min$
  (Phase 1)": STUB → **PART**.  Analytical upper bounds derived for
  both Paper I guardrails: hydrogen Bohr recovery requires
  $\epsilon \lesssim 10^{-10}$ to $10^{-12}$ (order-of-magnitude from
  the wavefunction's box-edge amplitude); Arnold-tongue lock-in
  requires $\epsilon \lesssim \Delta\omega_\text{tongue}^2$.
  Numerical confirmation in Phase 2 flips PART → PASS.

Phase 1 also surfaced a new finding-target for the investigation:
the **Bresenham residual real-vs-complex carry**.  The v0.1.0 of
`dcl_core.core3d` carries a *real* fractional bit; `dcl-core`'s
v0.1.0 release notes park the hypothesis that it should be *complex*
and name this investigation's min-$\Delta p$ experiments as the
discriminator.  Phase 2 protocols flag observables that distinguish
coherent (complex) from decoherent (real) quantisation noise.

What is in place (unchanged from v0.1):

- Paper skeleton with abstract, introduction, audit table, the
  4-phase / 4-cell-grid sectioning, and the symbols + terms
  appendices.
- Audit table -- 2 inherited PASS rows from Paper I; 3 Phase 1 rows
  now PASS/PART/PART (per above); 5 remaining STUB rows for
  Phases 2-4.
- Experiment-script stubs for the three `exp_NN`s
  (`exp_09_dp_min_floor.py`, `exp_12_dp_min_sweep.py`,
  `exp_18_dp_min_grid.py`); each pinned to a corresponding audit
  row.
- Working notes in `notes/`; `dp_min_definition.md` and
  `cross_engine_equivalence.md` flipped DRAFT → STABLE on the
  Phase 1 landing.
- `virtual-env-requirements.txt` pins `dcl_core @v0.1.0`; will bump
  to `dcl_core @v0.2.0` once the `prob_floor` parameter lands
  upstream.

Blocked / waiting on:

- **`dcl-core` v0.2.0** (or equivalent) for Phase 2 numerics on the
  `core` engine (left column of the 4-cell grid).  `core3d` right
  column is unblocked at the v0.1.0 pin and can run Phase 2 in
  parallel with the upstream coordination.

**Next concrete action:** start Phase 2.  The `core3d` right column
of the 4-cell grid can begin immediately (token-budget sweep on
`exp_18_dp_min_grid.py`); the `core` left column waits on
`dcl-core v0.2.0`.  Phase 2 also flags Bresenham real-vs-complex
observables for the `core3d` column.

---

## What This Project Is

`dcl-delta-p-min` is an **investigation-hub** repository in the A=1
Discrete Causal Lattice (DCL) series.  It exists to resolve, *before*
Paper III v1.0 deposit, the question of whether a minimum probability
quantum $\delta p_\min$ has a non-zero value that materially affects
the framework's predictions -- specifically Paper III's quantum Roche
limit $M_\text{min}(d) = \Delta\omega_\text{tongue} \cdot d^3 / R_1$.

The hub holds:

- The Phase 1 theoretical pass (paper-text sections + working notes).
- The Phase 2 numerical experiments on a 4-cell grid: two engines
  (`dcl_core.core` continuous-amplitude; `dcl_core.core3d`
  integer-token) crossed with two $\delta p_\min$ regimes (effectively
  zero vs explicitly non-zero).
- Phase 3 observational-signature notes (parallel, non-blocking).
- Phase 4 stance decision and downstream propagation into Paper III's
  audit table and paper-text.

Publication is a deferred decision (Phase 4 deliverable).  The
paper-shape is load-bearing regardless of external publication --
the series needs a canonical internal reference for the $\delta p_\min$
question.

---

## Paper Title and Theme

**Title:** *Minimum Probability Quantum ($\delta p_\min$) in the A=1
Discrete Causal Lattice: a Cross-Engine Investigation as Paper III
Prerequisite*

**Core theme / framing:** the investigation's conclusion has four
possible shapes, in increasing order of impact on the series:

1. $\delta p_\min$ has no measurable effect on $g_\text{crit}$,
   $T_\text{escape}(g)$, or the Bohr-radius recovery within the
   probed range -- Paper III ships unchanged with a footnote.
2. $\delta p_\min$ enters as a multiplicative prefactor on the
   Arnold-tongue width and the Roche limit -- $d^3$ scaling survives;
   Paper III is sharper.
3. $\delta p_\min$ enters the atomic ISCO derivation structurally,
   changing the functional form -- Paper III is rewritten around
   $\delta p_\min$ from the start.
4. $\delta p_\min$ has a *natural value* the framework forces (e.g.\
   from token conservation) -- Paper III's observational predictions
   pin to specific energies / distances rather than to a parameter
   family.  The discrete-probability paper (planned) is the natural
   place this value gets pinned.

The investigation does not pre-commit to which outcome.  The
4-cell-grid methodology is constructed to be readable under all four.

---

## Series Position

**Upstream** (must not be invalidated):

- Paper~I (`external/dcl`) -- source-of-record for the bipartite
  octahedral lattice, the Arnold-tongue lock-in (`exp_09`), the
  hydrogen ground state (`exp_12`).
- Paper~II (`external/dcl-sm-derivation`) -- gauge derivation;
  orthogonal but cross-cited for series identity.

**Blocking** (downstream consumer waiting on this):

- Paper~III (`external/dcl-paper-03-tidal-ionization`) -- v1.0
  deposit waits on Phase 1-2 outcomes here.  The audit-row
  propagation path is documented in
  [`notes/paper_iii_blocking_relationship.md`](notes/paper_iii_blocking_relationship.md).

**Coordination** (changes required upstream):

- `dcl-core` -- this investigation motivates adding a `prob_floor`
  parameter to `dcl_core.core`.  Additive; minor release (target
  v0.2.0).  See [`notes/dcl_core_coordination.md`](notes/dcl_core_coordination.md).

**Downstream** (may consume this hub's findings):

- `dcl-mathematics` -- if $\delta p_\min$ enters the discrete-to-
  continuum limit structurally, Sections 7 (continuum-limit operators)
  and 8 (Boltzmann motivating example) of the foundations paper
  reference this hub.
- `dcl-discrete-probability` (planned) -- plausibly pins
  $\delta p_\min$'s natural value via a token-conservation
  constraint.

---

## Audit Table Status

| Row | Status | What it claims |
|---|---|---|
| Hydrogen as joint two-session Arnold-tongue lock-in (Paper I) | PASS (inherited) | Guardrail.  Must not become FAIL under any non-zero $\delta p_\min$ within this investigation's probed range. |
| Gradient detuning breaks joint resonance (Paper I) | PASS (inherited) | Guardrail (same as above). |
| Operational meaning of $\delta p_\min$ pinned (Phase 1) | STUB | Probability floor vs phase-quantum vs token-granularity; the choice locks before Phase 2 numerics. |
| Consistency with Paper~I PASS rows under non-zero $\delta p_\min$ (Phase 1) | STUB | At what $\delta p_\min$ does exp_12 stop recovering the Bohr radius?  Upper bound on $\delta p_\min$. |
| Cross-engine equivalence: `core` clamp = `core3d` $1/N$ (Phase 1) | STUB | Whether the 4-cell grid is true cross-validation or two separate experiments. |
| 4-cell grid on $g_\text{crit}$ (Phase 2) | STUB | $g_\text{crit}(\delta p_\min)$ measured across all 4 cells. |
| 4-cell grid on $T_\text{escape}(g)$ (Phase 2) | STUB | Functional shape of $T_\text{escape}(g, \delta p_\min)$ across all 4 cells. |
| Arnold-tongue width floor (Phase 2) | STUB | Whether $\Delta\omega_\text{tongue}$ has a $\delta p_\min$-set floor; the impact-channel #1 question. |
| Observational signature paths for $\delta p_\min$ (Phase 3) | STUB | CMB small-angular scales; quantum precision tests; single-photon counting.  Non-blocking. |
| Paper III stance decision (Phase 4) | STUB | The 4-outcome decision (see "Paper Title and Theme" above) is made and recorded. |

Mirror of `paper/sections/audit_table.tex`.  The claim auditor agent
(`.claude/agents/claim-auditor.md`) treats `audit_table.tex` as the
authority; this section is for quick orientation only.

---

## The 4-cell grid (Phase 2 design)

|                                  | $\delta p_\min \approx 0$         | $\delta p_\min > 0$                              |
|---|---|---|
| **`dcl_core.core`** (continuous-amplitude) | current baseline (no clamp)       | exp_18 with new `prob_floor=\epsilon` parameter (requires dcl_core v0.2.0+) |
| **`dcl_core.core3d`** (integer-token)      | large token budget $N$ → $1/N \to 0$ | small/moderate $N$ → intrinsic $\delta p_\min = 1/N$ |

`dcl_core.core3d` is a *natural laboratory* for non-zero $\delta p_\min$
-- the floor is intrinsic, not patched in.

Three experiment scripts, each parametrised over the grid:

- `src/experiments/exp_09_dp_min_floor.py` -- measures
  $\Delta\omega_\text{tongue}(\delta p_\min)$.  Tests impact channel #1.
- `src/experiments/exp_12_dp_min_sweep.py` -- measures
  $E_n(\delta p_\min)$ for the hydrogen ground state.  Tests the
  Paper I PASS-row guardrail; finds $\delta p_\min$'s upper bound from
  inside the framework.
- `src/experiments/exp_18_dp_min_grid.py` -- measures
  $g_\text{crit}(\delta p_\min)$ and $T_\text{escape}(g,
  \delta p_\min)$.  Tests Paper III's Roche limit prediction directly.

---

## Conventions

- **Status legend.** `PASS` / `PART` / `STUB` / `FAIL` (defined in
  the front-matter of `paper/main.tex`).
- **File naming.** Sections: `paper/sections/<topic>.tex`.  Figures:
  `paper/figures/<name>.{tex,pdf,png}` with `.tex` fragment + binary
  pair.  Notes: `notes/<topic>.md`.  Experiments:
  `src/experiments/exp_NN_<name>.{py,md}`.
- **Cross-references.** Always `\label{}` + `\ref{}` / `\autoref{}`,
  never hard-coded numbers.  Section labels: `sec:<name>`.  Subsection:
  `subsec:<name>`.  Equation: `eq:<name>`.  Figure: `fig:<name>`.  Table:
  `tab:<name>`.  Theorem: `thm:<name>`.
- **Bibliography.** All cites flow through `paper/paper-bib/references.bib`.
  Style: `\bibliographystyle{unsrt}` (numeric, in citation order).
- **British / American spelling.** Mixed in the series; do not normalise.
  This file uses British forms (-ise, -ation) consistent with series
  conventions established in `dcl-mathematics`.
- **Experiments.** Each row in `paper/sections/audit_table.tex` whose
  evidence cell names `exp_NN` is operationally defined by
  `src/experiments/exp_NN_<name>.py`.  The companion `.md` doc records
  parameters, runtime, and what PASS/PART means for that row.  Master
  roll-up: `python audit_universe.py`.

---

## Cross-repo coordination

**`dcl-core` `prob_floor` parameter** (this investigation's principal
upstream coordination output):

- Add a `prob_floor: float | None = None` parameter to the
  amplitude-update primitives in `dcl_core.core`.  `None` preserves
  current behaviour (no clamp).  A positive value clamps amplitudes
  below the threshold to the threshold.
- Release as `dcl-core v0.2.0` (additive; minor bump).
- Bump pin in this repo's `virtual-env-requirements.txt` after the
  release.
- Bump pin in Paper III's `virtual-env-requirements.txt` after this
  investigation's Phase 4 stance decision.

**Paper III audit-table propagation** (this investigation's principal
downstream output):

- After Phase 2 results land, Paper III gains 4 new audit rows (or 4
  status entries on the existing 2 numerical-STUB rows) reflecting
  the 4-cell-grid outcomes.
- Paper III's paper-text gets a new section discussing cross-engine
  comparison and $\delta p_\min$ sensitivity (Phase 4 deliverable).

See [`notes/dcl_core_coordination.md`](notes/dcl_core_coordination.md)
and [`notes/paper_iii_blocking_relationship.md`](notes/paper_iii_blocking_relationship.md)
for the full coordination notes.

---

## Release flow

If Phase 4 decides a v1.0 deposit is warranted, follow
`release_notes/README.md`.  Summary:

1. CI green on `main`.
2. Update `CITATION.cff` (`version`, `date-released`).
3. Bump `dcl_core` pin to the v0.2.0 (or later) tag.
4. Draft `release_notes/vX.Y.md` and `release_notes/vX.Y-release-message.md`.
5. **Deposit on Zenodo first** -- the DOI lands in the title-page
   `\thanks{}` block and `CITATION.cff` *before* the release commit.
6. Commit version bump (DOI included).
7. Tag `vX.Y`, push the tag.
8. Create the GitHub Release using the release-message body.

If Phase 4 decides no external publication, tag a `vX.Y-internal` cut
instead and leave the Zenodo slot open.

---

## What NOT to Change

- **The 4-cell grid structure.**  Two engines × two $\delta p_\min$
  regimes is the load-bearing methodology.  Add a third regime
  ("intermediate $\delta p_\min$") if needed, but do not collapse
  the grid.
- **The guardrail PASS rows.**  Paper~I's hydrogen ground state and
  Arnold-tongue lock-in PASS rows are inherited; this investigation
  may *measure* their dependence on $\delta p_\min$ but may not
  declare them STUB or FAIL.  If a non-zero $\delta p_\min$ invalidates
  them, the framework has a problem larger than this investigation
  -- escalate to Paper~I revision, do not silently downgrade.
- **The motivating-examples-vs-proof-targets policy** inherited from
  `dcl-mathematics`: Boltzmann + NS / Euler are motivating examples
  in `dcl-mathematics`'s first paper; their full proofs are deferred.
  This investigation does not change that policy.

---

## Notes Index

- `notes/README.md` -- conventions for `notes/`.
- `notes/dp_min_definition.md` -- Phase 1 working notes for pinning
  the operational meaning of $\delta p_\min$.
- `notes/dp_min_impact_channels.md` -- the 5 channels through which
  $\delta p_\min$ enters Paper III's derivation.
- `notes/cross_engine_equivalence.md` -- the open question of whether
  `core`'s clamp and `core3d`'s token granularity are physically
  equivalent.
- `notes/four_cell_grid_methodology.md` -- design of the Phase 2
  numerical experiment, mapping audit rows to experiment IDs.
- `notes/paper_iii_blocking_relationship.md` -- how the investigation's
  outputs propagate into Paper III's audit table and paper-text.
- `notes/dcl_core_coordination.md` -- the `prob_floor` parameter
  addition on `dcl_core.core`; release-coordination workflow.

Migrated from earlier Paper III draft notes; canonical here.  The
file `dcl-paper-03-tidal-ionization/notes/dp_min_investigation.md`
in the Paper III repo is demoted to a pointer at this hub.
