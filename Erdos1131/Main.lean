import Erdos1131.AsymptoticConclusion
import Erdos1131.ChebyshevFirstOrder
import Erdos1131.ChebyshevGram
import Erdos1131.FiniteComparison

/-!
# Erdős Problem 1131

The explicit roots of `T_(N+1) - (1/6) T_(N-1)` have interpolation
functional at most

`2 - 107 / (105 N) + 118 / N²`.

Consequently the scaled defect is eventually at least `106 / 105`, so it
cannot converge to `1`.
-/

namespace Erdos1131

open ChebyshevBound ChebyshevFirstOrder ChebyshevGram FiniteComparison
open Filter

noncomputable section

/-- The complete finite estimate for the explicit admissible Chebyshev
comparison family. -/
theorem functional_chebNodes_le
    {N : ℕ} (hN : 6 ≤ N) :
    let hn : 2 ≤ N + 1 := by omega
    functional (chebNodes (N + 1) hn) ≤
      2 - 107 / (105 * (N : ℝ)) + 118 / (N : ℝ) ^ 2 := by
  let hn : 2 ≤ N + 1 := by omega
  dsimp only
  rw [functional_chebNodes_eq_modelTrace hN]
  exact trace_modelGram_inv_le hN
    (rowBound_chebK N)
    (modelGram_det_isUnit hN)
    (trace_firstOrder_lower_bound hN)

/-- For every sufficiently large index, the explicit nodes certify the
strictly larger first-order defect `106 / 105`. -/
theorem eventual_cheb_comparison :
    ∀ᶠ N : ℕ in atTop,
      ∃ x : Fin (N + 1) ↪ ℝ,
        Admissible x ∧
          (106 : ℝ) / 105 ≤
            ((N + 1 : ℕ) : ℝ) * (2 - functional x) := by
  filter_upwards [eventually_ge_atTop 24780] with N hN
  let hn : 2 ≤ N + 1 := by omega
  refine ⟨chebNodes (N + 1) hn, chebNodes_admissible hn, ?_⟩
  apply scaled_comparison_of_functional_le hN
  exact functional_chebNodes_le (by omega)

/-- A stronger eventual lower bound on the scaled extremal defect. -/
theorem eventually_scaledDefect_ge :
    ∀ᶠ N : ℕ in atTop, (106 : ℝ) / 105 ≤ scaledDefect N := by
  filter_upwards [eventual_cheb_comparison] with N hN
  obtain ⟨x, hx, hcomparison⟩ := hN
  exact scaledDefect_ge_of_comparison x hx hcomparison

/-- Erdős Problem 1131, as stated, is false. -/
theorem not_erdos_1131 :
    ¬ Tendsto scaledDefect atTop (nhds 1) :=
  not_erdos_1131_of_eventual_comparison eventual_cheb_comparison

end

end Erdos1131
