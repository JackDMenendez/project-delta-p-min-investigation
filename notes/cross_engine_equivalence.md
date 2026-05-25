# Cross-Engine Equivalence

**Status:** STABLE (Phase 1 finding landed 2026-05-24 in
`paper/sections/theoretical_foundations.tex` §subsec:cross_engine_equivalence;
audit row "Cross-engine equivalence" flipped STUB → PART).  Finding:
**non-equivalence at finite $N$**, **$O(1/N)$ continuum-limit
equivalence** as $N \to \infty$ at matched $\epsilon = 1/N$.
**Purpose:** Working space for resolving whether
`dcl_core.core`'s clamp-based $\delta p_\min$ is physically
equivalent to `dcl_core.core3d`'s token-granularity
$\delta p_\min$.  If yes, the 4-cell grid is a true cross-validation.
If no, the two engines' columns of the grid measure different
things and the paper-text must disentangle them.
**Cited by:** `paper/sections/theoretical_foundations.tex` §
`subsec:cross_engine_equivalence` (Definition~\ref{def:cross_engine_equivalence}).

---

## Setup

Two ways to "minimum probability quantum":

- **`dcl_core.core` with `prob_floor=ε`.**  Continuous-amplitude
  engine; per-site $|\psi|^2$ is clamped at $\epsilon$ when smaller.
  Phase preserved; state renormalised to satisfy the $\mathcal{A}=1$
  unity constraint.  $\delta p_\min = \epsilon$.
- **`dcl_core.core3d` with token budget $N$.**  Integer-token
  engine; probability is represented as `int / N`.  Smallest non-zero
  probability is $1/N$; the engine has no representational mechanism
  for smaller values.  $\delta p_\min = 1/N$.

Same nominal quantity, different mechanisms.  Are the resulting
physics identical?

## The formal question

\begin{definition}
\label{def:cross_engine_equivalence_note}
Let $T_\epsilon^{\text{core}}$ be the time-evolution operator on
`core` with `prob_floor=ε`, and $T_N^{\text{core3d}}$ the
time-evolution operator on `core3d` with token budget $N = 1/\epsilon$.
The two engines are \emph{$\delta p_\min$-equivalent at scale
$\epsilon$} if there exists an embedding $\iota$ of `core3d` states
into `core` states such that
$\iota \circ T_N^{\text{core3d}} = T_\epsilon^{\text{core}} \circ \iota$
on a load-bearing class of initial states.
\end{definition}

The "load-bearing class" is the class of states that appear in the
Paper III experiment runs -- bipartite-octahedral-lattice states
with hydrogen-like joint resonances + external tidal gradients.

## Argument for equivalence (a priori)

Both mechanisms enforce the same nominal $\delta p_\min$.  The
expected per-tick dynamics should agree:

1. At amplitudes well above $\epsilon$, both engines evolve
   identically (continuous dynamics; `core3d`'s Bresenham residual
   averages out at large amplitudes).
2. At amplitudes near $\epsilon$, both engines floor the probability
   -- `core` by explicit clamp, `core3d` by integer-token truncation.
3. The floor mechanism (clamp vs truncation) differs at sub-tick
   scales but agrees at observable extraction.

If this naive argument holds, equivalence holds.  Phase 2 numerics
either confirms or falsifies it.

## Argument against equivalence (a priori)

> **Correction 2026-05-24:** the original draft of this section
> claimed that `core3d`'s "token-level state has no continuous phase
> to preserve".  This is **wrong**.  Per `dcl_core.core3d`'s v0.1.0
> `session.py` docstring, the state representation is
> $\psi(x) = \sqrt{N(x)/N_\text{units}} \, e^{i \phi(x)}$, with
> $\phi(x)$ a continuous per-site `float64` phase.  Both engines
> preserve phase exactly through the floor mechanism; the structural
> obstruction to equivalence is the discrete magnitude lattice
> $|\psi|^2 \in \{k/N\}$, not phase loss.  See the Phase 1 finding
> in `paper/sections/theoretical_foundations.tex`
> §subsec:cross_engine_equivalence for the corrected analysis.

The structural difference that breaks finite-$N$ equivalence is the
discrete vs continuous magnitude representation:

1. **Discrete vs continuous magnitudes.**  `core` produces
   continuous $|\psi|^2 \in [\epsilon, 1]$ above the floor; `core3d`
   produces discrete $|\psi|^2 \in \{0, 1/N, 2/N, \ldots, 1\}$.
   The image of any embedding $\iota$ of `core3d` states into
   `core` states lies on the discrete sublattice, but
   $T_\epsilon^{\text{core}}$ does not preserve that sublattice.
   Therefore $\iota \circ T_N^{\text{core3d}} = T_\epsilon^{\text{core}} \circ \iota$
   fails on a measure-positive subset of initial states (Phase 1
   structural finding).
2. **Bresenham residual carry (real vs complex).**  `core3d`'s
   Bresenham residual carries a fractional-bit forward at each
   tick -- a genuine engine-architectural choice with no `core`
   analogue.  In v0.1.0 the carry is *real* (magnitude information
   only); the v0.1.0 release notes park a hypothesis that it
   should be *complex* (carrying phase information about the
   rejected fractional bit), to be discriminated by this
   investigation's min-$\Delta p$ experiments.  The real-vs-complex
   choice affects the *prefactor* on the $O(1/N)$ continuum-limit
   deviation, not its order.

## Empirical test

`exp_18_dp_min_grid` runs the same protocol on both engines at
matched $\delta p_\min$.  The empirical test:

- Cell (1,2) at $\epsilon$ and cell (2,2) at $N = 1/\epsilon$ should
  produce the same $g_\text{crit}$ within experimental tolerance.
- If they agree, equivalence holds empirically (regardless of the
  a priori arguments above).  Audit row flips to PASS.
- If they disagree, equivalence fails.  Audit row flips to FAIL.
  The disagreement is *itself* a result: the framework has two
  inequivalent realisations of $\delta p_\min$, and the paper-text
  has to discuss which one is canonical (or whether both are
  legitimate but measure different phenomena).

## Phase 1 deliverable

Before Phase 2 runs, Phase 1's theoretical pass either:

- **Proves equivalence** (a clean theorem under stated assumptions),
  in which case the audit row is PART going into Phase 2 (analytical
  evidence + numerical confirmation pending).
- **Proves non-equivalence** (a clean counter-example), in which case
  the audit row is "FAIL by design" and Phase 2 is reshaped to
  measure the *form* of the difference rather than test for
  equivalence.
- **Identifies a sufficient condition** under which equivalence
  holds (e.g.\ "$\epsilon$ small enough that the
  Bresenham residual is negligible"), in which case Phase 2
  measures whether the condition holds in the Paper III regime.

## Open questions

1. What is the right "load-bearing class of initial states"?  The
   definition above gestures at "Paper III experiment initial
   conditions"; pin this concretely.
2. Does the embedding $\iota$ need to be unique?  If multiple
   embeddings give different equivalence answers, the question is
   ill-posed and a finer definition is needed.
3. Does equivalence hold *only* in the large-$N$ limit (i.e.\
   converge to equivalence as $\epsilon \to 0$), or at finite $N$
   too?  If only in the limit, the 4-cell grid's "with $\delta p_\min$"
   columns measure non-equivalent physics by construction.

## Pointers

- Related notes: [[dp_min_definition]] (the operational meaning
  this equivalence is over), [[four_cell_grid_methodology]] (the
  experimental setup),
  [[dp_min_impact_channels]] (downstream consequences).
- Related paper sections:
  \S\ref{subsec:cross_engine_equivalence},
  \S\ref{subsec:cross_engine_comparison}.
- Related experiments: [[exp_18_dp_min_grid]] (the primary empirical
  test); [[exp_12_dp_min_sweep]] (a secondary test -- does the Bohr
  radius recover the same way in both engines at $\delta p_\min \to 0$?).
