# Five Impact Channels: How δp_min Enters Paper III

**Status:** DRAFT
**Purpose:** Enumerate the five paths by which a non-zero
$\delta p_\min$ could enter Paper III's derivation.  Each channel is
the audit-row-shaped target of a specific Phase 2 experiment or
Phase 1 theoretical check.
**Cited by:** `paper/sections/introduction.tex` § `subsec:problem`;
the README.md "Why this repo exists" section.

---

## Channel 1: Arnold-tongue width floor

$\Delta\omega_\text{tongue}$ may be bounded below by something
proportional to $\delta p_\min$.

If so, $\delta p_\min$ appears as a multiplicative factor in Paper
III's quantum Roche limit:
$$M_\text{min}(d) = C \cdot \delta p_\min \cdot \frac{d^3}{R_1}$$
for some framework-determined $C$.

**Operationalised by:** [[exp_09_dp_min_floor]].
**Audit row:** `Arnold-tongue width floor (Phase 2)`.
**Likelihood:** moderate.  The Arnold-tongue width is a *resonance*
property -- it measures how detuning-tolerant the joint resonance
is.  Resonance widths in continuous quantum systems are not typically
floored by discretisation; resonance widths in *discrete* systems
often are.  The DCL is discrete in a non-obvious way (continuous
amplitudes on a discrete lattice), so the answer is empirical.

## Channel 2: exp_18 implementation behaviour

The simulation currently runs with floating-point amplitudes (no
explicit floor).  Enforcing $\delta p_\min$ may shift $g_\text{crit}$
and the $T_\text{escape}(g)$ curve simply because the simulation now
spends compute time in clamped-state regions.

This is a *numerical-implementation* channel rather than a
*structural* one: even if the underlying physics is
$\delta p_\min$-independent, the simulation's quantitative output may
not be.

**Operationalised by:** [[exp_18_dp_min_grid]].
**Audit row:** `4-cell grid on g_crit (Phase 2)`.
**Likelihood:** high.  Most simulations have at least some
floating-point-vs-clamp sensitivity at the few-percent level.  The
question is whether the sensitivity is small enough to absorb into
Paper III's stated precision or large enough to require a footnote
/ rewrite.

## Channel 3: Atomic ISCO redefinition

Paper III's atomic ISCO derivation gives
$$r_\text{atomic ISCO}(M) = \left(\frac{M R_1}{\Delta\omega_\text{tongue}}\right)^{1/3}$$
framed as the smallest orbit under tidal stress.

A $\delta p_\min$-aware criterion -- "the orbit fails when
per-direction probability drops below $\delta p_\min$" -- could give
a *different functional form*, not just a different prefactor.  If
so, Paper III's atomic-ISCO derivation is rewritten from the start.

**Operationalised by:** Phase 1 theoretical pass; possibly a new
note `notes/atomic_isco_redefinition.md` if Channel 3 fires.
**Audit row:** to be added in Phase 1 if Channel 3 is structurally
load-bearing.
**Likelihood:** low but high-impact.  Most resonance-failure
criteria reduce to the same functional form regardless of the
underlying probability-floor mechanism; but the
atomic-ISCO setting has multiple plausible criteria, and the choice
matters.

## Channel 4: Observational predictions sharpen

21cm HI inner edges and Fe Kα line profiles depend on the Roche
limit's numerical value.  If $\delta p_\min$ has a specific value
(pinned by some framework constraint), Paper III's predictions pin
to specific energies / distances rather than to a parameter family.

**Operationalised by:** Phase 3 observational-signature work;
non-blocking for Paper III v1.0 unless Channel 1 or 3 also fires.
**Audit row:** `Observational signature paths for δp_min (Phase 3)`.
**Likelihood:** depends on Channel 1 / Channel 3 outcomes.  This is
a *downstream* channel rather than an independent one.

## Channel 5: d^3 scaling probably survives as a prefactor (optimistic)

Even if $\delta p_\min$ is non-zero, the structural $d^3$ scaling of
the Roche limit is *unlikely* to change shape -- the scaling comes
from how tidal detuning grows with distance, not from how amplitudes
are floored.

Channel 5 is the optimistic case: Paper III's structural result
stands; the prefactor gets refined.  Outcome B in
`paper/sections/paper_iii_stance.tex` § `subsec:four_outcomes`.

**Operationalised by:** [[exp_18_dp_min_grid]] (the $T_\text{escape}$
sweep gives the scaling directly).
**Audit row:** indirectly tracked by the `4-cell grid on T_escape(g)`
row -- if the shape of $T_\text{escape}(g)$ is invariant in
$\delta p_\min$ up to a multiplicative shift, the $d^3$ scaling
survives.
**Likelihood:** high.  Tidal-detuning $d^3$ comes from how
$\Delta\omega \sim M/d^3$ in the continuum, and that scaling is fixed
by geometry, not by quantum discretisation.  The most likely outcome
is that Channels 1-3 set the prefactor while the $d^3$ exponent is
invariant.

## Cross-channel logic

The five channels are not independent.  The dependency structure:

- Channel 1 firing → Channel 4 firing (the Roche limit value shifts,
  observational predictions inherit).
- Channel 1 + Channel 2 both firing without Channel 3 → Outcome B
  (the optimistic case: multiplicative prefactor).
- Channel 3 firing → Outcome C regardless of Channels 1, 2.
- Channel 5 invariance + any of Channels 1-4 firing → still Outcome
  B or D (structural shape survives).
- All channels mute → Outcome A (Paper III ships unchanged).

The [[paper_iii_blocking_relationship]] note maps these into the
Phase 4 stance decision.

## Pointers

- Related notes: [[dp_min_definition]],
  [[four_cell_grid_methodology]],
  [[paper_iii_blocking_relationship]],
  [[cross_engine_equivalence]].
- Related paper sections:
  \S\ref{sec:introduction}, \S\ref{sec:paper_iii_stance}.
- Related repos:
  `external/dcl-paper-03-tidal-ionization` (the downstream
  consumer); `external/dcl` (Paper I, upstream-of-record).
