# Operational Definition of δp_min

**Status:** STABLE (Phase 1 commitment landed 2026-05-24 in
`paper/sections/theoretical_foundations.tex` §subsec:dp_min_definition;
audit row "Operational meaning of δp_min pinned (Phase 1)" flipped
STUB → PASS).
**Purpose:** Pin $\delta p_\min$'s precise operational meaning so
Phase 2 numerics has a fixed target.  Without this lock, the 4-cell
grid measures different things in different cells.
**Cited by:** `paper/sections/theoretical_foundations.tex` §
`subsec:dp_min_definition`.

---

## Setup

$\delta p_\min$ -- "minimum quantum of probability" -- is shorthand
for a candidate framework-level constraint on how small probabilities
can be in the A=1 Discrete Causal Lattice.  Multiple operational
readings are plausible.  Phase 1 picks one as primary; the others
are either equivalent or distinguishable in Phase 2 numerics.

## Argument

Four candidate readings:

1. **Candidate A: probability floor on continuous amplitudes.**
   In `dcl_core.core`, a minimum value $\epsilon > 0$ such that any
   computed probability $p < \epsilon$ is clamped to $\epsilon$.
   Implementation: new `prob_floor=ε` parameter on the
   amplitude-update primitives.  Effect: amplitude renormalised to
   $|\psi|^2 = \epsilon$, phase preserved.

2. **Candidate B: token-budget granularity.**
   In `dcl_core.core3d`, the integer token budget $N$ fixes
   $\delta p_\min = 1/N$.  No new parameter -- the property is
   intrinsic to the engine architecture.

3. **Candidate C: phase-quantum floor.**
   A minimum phase increment $\delta\phi$ per tick, with
   $\delta p_\min$ derived as e.g.\ $|1 - \cos \delta\phi|$.  Tied to
   the joint-tick rule's discretisation of phase rather than
   probability directly.

4. **Candidate D: momentum-quantum floor.**
   A minimum momentum-amplitude change per tick, derived from
   $\delta p_\min$ via the framework's $|amplitude|^2 = $ probability
   identification.

## The choice (proposed -- Phase 1 work confirms or revises)

**Primary reading: A and B together.**  $\delta p_\min$ is the
probability floor on continuous amplitudes (Candidate A) in the
`core` engine, identified with $1/N$ (Candidate B) in the `core3d`
engine.  The 4-cell grid is constructed to test whether this
identification is physically correct -- the cross-engine equivalence
question, [[cross_engine_equivalence]].

**Why A+B and not C or D:**
- C and D are derivative -- they reduce to A under the
  $|amplitude|^2 = $ probability identification.  Studying A directly
  is cleaner.
- A and B are the natural fits for the existing engines.  Implementing
  C or D would require engine refactoring beyond this investigation's
  scope.
- If A and B turn out to be *not* physically equivalent (cross-engine
  failure), C or D may become the unifying explanation -- worth
  holding open as a Phase 4 framing option.

## Open questions

1. Is the floor *symmetric* (clamp both very small and $\approx 1-\epsilon$
   states) or *one-sided* (clamp only the small side)?  Standard
   probability normalisation requires the unit-sum constraint $\sum p_i
   = 1$; a one-sided floor risks breaking unity.  Working assumption:
   floor is applied per-site to $|psi|^2$, then the joint state is
   renormalised to preserve $\sum p = 1$.  Verify in Phase 1.
2. Is the floor applied *per tick* (every amplitude update) or *only
   at observable extraction*?  Per-tick is the conservative reading;
   only-at-extraction is closer to a "measurement quantum" reading.
   Working assumption: per tick, since the joint-tick rule treats
   every tick as observable in principle.
3. What about phase-quantum (Candidate C) -- is there a *separate*
   $\delta\phi_\min$ alongside $\delta p_\min$?  If so, the
   investigation may need a second parameter.  Working assumption: no,
   $\delta\phi$ continuous, only probability quantised.

## Consistency checks

The chosen reading must be consistent with:

- **Paper I's $\mathcal{A} = 1$ unity axiom.**  $\sum p_i = 1$
  exactly, every tick.  The floor-plus-renormalisation rule satisfies
  this; an unrenormalised floor does not.  Verified in Phase 1
  theoretical pass.
- **Paper I's locality axiom.**  Information propagates only between
  adjacent nodes.  The floor is per-site -- no cross-site
  interaction.  Trivially consistent.
- **Paper I's phase axiom.**  Each particle carries an internal
  $U(1)$ clock.  Floor preserves phase.  Consistent.
- **Paper I's PASS audit rows.**  At $\delta p_\min = 0$, all PASS
  rows must remain PASS.  This is the [[exp_12_dp_min_sweep]] check.

## Pointers

- Related notes: [[dp_min_impact_channels]],
  [[cross_engine_equivalence]], [[four_cell_grid_methodology]].
- Related paper sections:
  \S\ref{subsec:dp_min_definition}, \S\ref{subsec:cross_engine_equivalence}.
- Related repos: `external/dcl` (Paper I, for the $\mathcal{A}=1$
  axioms); `external/dcl-core` (the engines).
