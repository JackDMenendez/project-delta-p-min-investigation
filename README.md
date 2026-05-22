# dcl-delta-p-min

*Minimum Probability Quantum ($\delta p_\min$) in the A=1 Discrete
Causal Lattice: a Cross-Engine Investigation as Paper III Prerequisite.*

Investigation-hub repository in the A=1 Discrete Causal Lattice (DCL)
series.  Houses the theoretical-pass writing, the 4-cell-grid numerical
experiments, and the paper-shaped writeup of the $\delta p_\min$
investigation -- a *blocking prerequisite* for Paper III v1.0 deposit.

## Why this repo exists

Paper III's central result -- the quantum Roche limit
$M_\text{min}(d) = \Delta\omega_\text{tongue} \cdot d^3 / R_1$ -- has
multiple load-bearing places where a non-zero minimum probability
quantum $\delta p_\min$ could enter materially.  Five impact channels
are documented in
[`notes/dp_min_impact_channels.md`](notes/dp_min_impact_channels.md);
the most direct is the possibility that $\Delta\omega_\text{tongue}$
itself has a $\delta p_\min$-set floor, in which case $\delta p_\min$
appears as a multiplicative factor in the Roche limit formula.

Publishing Paper III v1.0 with $\delta p_\min$ implicit risks a
$\delta p_\min$-aware correction six months later.  This investigation
resolves the question in advance.

## What the investigation does

The investigation runs over both `dcl_core` engines, in a 4-cell grid:

|                                  | $\delta p_\min \approx 0$ (baseline)         | $\delta p_\min > 0$                                  |
|---|---|---|
| **`dcl_core.core`** (continuous-amplitude) | current baseline (no clamp)       | exp_18 with new `prob_floor=\epsilon` parameter |
| **`dcl_core.core3d`** (integer-token)      | large token budget $N \to \infty$ | small/moderate $N$ → intrinsic $\delta p_\min = 1/N$ |

`dcl_core.core3d` is a *natural laboratory* for non-zero $\delta p_\min$
-- the floor is intrinsic, not patched in.

## Investigation program (4 phases)

1. **Theoretical pass** (~1-2 days).  Pin $\delta p_\min$'s precise
   operational meaning; verify consistency with already-`PASS` audit
   rows in upstream papers (exp_12 hydrogen Bohr radius, exp_09
   Arnold-tongue width -- neither may become FAIL under non-zero
   $\delta p_\min$); work out the cross-engine equivalence between
   `core`'s clamp and `core3d`'s token granularity.
2. **Numerical probe** (~3-5 days).  Run the 4-cell grid; sweep
   $\delta p_\min$ from $10^{-10}$ to $1/4$; measure $g_\text{crit}$,
   $T_\text{escape}(g)$, and exp_12's hydrogen-ground-state recovery
   as a function of $\delta p_\min$.
3. **Observational signatures** (parallel, non-blocking).  Identify
   experiments that could pin $\delta p_\min$ externally -- CMB
   small-angular scales, quantum precision tests, single-photon
   counting.
4. **Paper III stance decision and revision**.  Decide Paper III's
   framing: incorporate $\delta p_\min$ as a parameter, or assume
   $\delta p_\min \to 0$ with a footnote.  Revise Paper III audit
   table and paper-text accordingly; bump `dcl_core` pin to the
   v0.2.0 (or equivalent) tag.

## Role in the series

| Repo | Relationship |
|---|---|
| [`dcl`](https://github.com/JackDMenendez/dcl) | Paper I -- *Geometry First*.  Source-of-record for `exp_09` (Arnold-tongue width) and `exp_12` (hydrogen Bohr).  Already PASS; must not become FAIL under non-zero $\delta p_\min$. |
| [`dcl-paper-03-tidal-ionization`](https://github.com/JackDMenendez/dcl-paper-03-tidal-ionization) | Paper III -- **blocked by this investigation**.  v1.0 deposit waits on Phase 1-2 outcomes here. |
| [`dcl-core`](https://github.com/JackDMenendez/dcl-core) | Engine.  This investigation motivates adding a `prob_floor` parameter to `dcl_core.core`; new minor release (e.g. v0.2.0) coordinates with Phase 2. |
| [`dcl-mathematics`](https://github.com/JackDMenendez/dcl-mathematics) | If $\delta p_\min$ enters the discrete-to-continuum limit structurally, this hub's findings feed Sections 7-8 of `dcl-mathematics`. |
| `dcl-discrete-probability` (planned) | The discrete-probability paper plausibly fixes $\delta p_\min$'s natural value via a token-conservation constraint.  This investigation surfaces $\delta p_\min$ as load-bearing; the discrete-probability paper pins the number. |

## Status

`v0.1-DRAFT` -- scaffolded from
[`dcl-paper-experiment-template`](https://github.com/JackDMenendez/dcl-paper-experiment-template).
Audit table seeded with the 4-cell-grid STUB rows; experiment-script
stubs in place; notes migrated from Paper III's draft.  Phase 1
(theoretical pass) is the next concrete action.  See
[`CLAUDE.md`](CLAUDE.md) for the current-status block and audit-row
status.

## Build and run

```sh
# Set up venv + install dependencies (numpy + dcl_core via git pin)
./setup.sh                       # POSIX / MSYS2 UCRT64 on Windows
setup.cmd                        # Windows cmd / PowerShell

# Sanity check
./build.sh tests                 # pytest against tests/
./build.sh paper                 # pdflatex 3-pass + bibtex

# Experiments (Phase 2; require dcl_core v0.2.0+ with prob_floor)
python -u src/experiments/exp_09_dp_min_floor.py \
    | tee data/exp_09_dp_min_floor.log
python -u src/experiments/exp_12_dp_min_sweep.py \
    | tee data/exp_12_dp_min_sweep.log
python -u src/experiments/exp_18_dp_min_grid.py \
    | tee data/exp_18_dp_min_grid.log

# Master audit roll-up
python audit_universe.py
```

## License

Paper text and figures: CC BY 4.0.
Source: MIT (see [`LICENSE`](LICENSE)).

## Citing this investigation

See [`CITATION.cff`](CITATION.cff).  Until v1.0 Zenodo deposit (if
the Phase 4 decision warrants one):

> Menendez, J. (2026).  *Minimum Probability Quantum ($\delta p_\min$)
> in the A=1 Discrete Causal Lattice: a Cross-Engine Investigation*,
> v0.1-DRAFT.  Investigation hub of the A=1 Discrete Causal Lattice
> series.  GitHub: `JackDMenendez/dcl-delta-p-min`.
