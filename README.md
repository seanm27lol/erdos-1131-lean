# A Lean disproof of Erdős Problem 1131

This repository gives a complete human-readable and Lean 4 disproof of the
conjecture

\[
  \lim_{n\to\infty} n(2-M_n)=1
\]

from Erdős Problem 1131.  Here `M n` is defined as the infimum over all
pairwise-distinct `n`-node configurations in `[-1,1]`; no minimizing
configuration or limit-infimum interchange is assumed.

The counterexample family consists of the roots of

\[
  T_n(x)-\frac16T_{n-2}(x).
\]

For all sufficiently large `N`, the development proves

\[
  (N+1)\bigl(2-M_{N+1}\bigr)\geq\frac{106}{105}>1,
\]

which contradicts convergence to `1`.

## Reproducing the proof

The development is pinned to:

- Lean `4.28.0`, commit
  `7e01a1bf5c70fc6167d49c345d3bf80596e9a79b`;
- mathlib `v4.28.0`, commit
  `8f9d9cff6bd728b17a24e163c9402775d9e6a365`.

From a clean checkout with `elan` and `lake` installed:

```text
lake update
lake --wfail build
```

To regenerate the PDF:

```text
uv run --with reportlab python scripts/build_solution_pdf.py
```

The final theorem is:

```lean
Erdos1131.not_erdos_1131 :
  ¬ Tendsto Erdos1131.scaledDefect atTop (nhds 1)
```

The project contains no `sorry`, `admit`, added axiom, or unsafe escape
hatch.

## Proof map

| Mathematical step | Lean declarations |
|---|---|
| Exact problem definitions, product normalization, nonzero denominators, integrability, infimum facts, permutation invariance, and `M 1 = 2` | `Erdos1131/Definitions.lean` |
| Root isolation and admissibility of the roots of `T_n-(1/6)T_{n-2}` | `Erdos1131/ChebyshevFamily.lean` |
| Sparse reciprocal polynomial and Newton identities for the exact root moments | `Erdos1131/ChebyshevRootSums.lean` |
| Exact unweighted integrals of Chebyshev products | `Erdos1131/ChebyshevMoment.lean` |
| Lagrange coefficients and the exact interpolation trace identity | `Erdos1131/InterpolationTrace.lean` |
| Identification of the discrete Gram matrix with the finite model | `Erdos1131/ChebyshevGram.lean` |
| Row-sum bounds, the continuous trace, and the inverse remainder | `Erdos1131/ChebyshevBound.lean` |
| Lower bound for the first-order trace | `Erdos1131/ChebyshevFirstOrder.lean` |
| Exact second-order inverse expansion | `Erdos1131/ChebyshevResolvent.lean` |
| Explicit finite comparison inequality | `Erdos1131/FiniteComparison.lean` |
| Arithmetic conversion to the eventual `106/105` gap | `Erdos1131/AsymptoticConclusion.lean` |
| Assembly of the final quantified disproof | `Erdos1131/Main.lean` |

The accompanying mathematical proof is in [`SOLUTION.md`](SOLUTION.md), with
a rendered version at
[`output/pdf/erdos_1131_solution.pdf`](output/pdf/erdos_1131_solution.pdf).

## License

Apache-2.0; see [`LICENSE`](LICENSE).
