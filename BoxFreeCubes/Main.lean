import BoxFreeCubes.Spec
import BoxFreeCubes.Cube12
import BoxFreeCubes.Cube14
import BoxFreeCubes.Cube16
import BoxFreeCubes.Doubling
import BoxFreeCubes.NoAffine10
import BoxFreeCubes.NoAffine9

/-!
# Main theorems

Each theorem below proves one statement of `BoxFreeCubes/Spec.lean`, word for word. The
`#print axioms` lines at the end show that only Lean's standard axioms are used
(`propext`, `Quot.sound`, and `Classical.choice` for the Mathlib counting proof).
-/

namespace BoxFreeCubes

open Spec

/-- **A box-free 16-cube exists.** The colouring is the explicit table in `Cube16.lean`; the kernel
checks every one of its 1,728,000 boxes. -/
theorem boxFree_cube_16 : Cube16Statement := Cube16.exists_boxFree_16

/-- Box-free cubes exist for every side `n ≤ 16`: restrict the 16-cube to a corner. -/
theorem all_up_to_16 : AllUpTo16Statement := by
  intro n hn
  obtain ⟨c, hc⟩ := Cube16.exists_boxFree_16
  exact ⟨_, Cube16.BoxFree.restrict hn hc⟩

/-- The 12-cube and 14-cube found along the way (both by symmetric SAT searches). -/
theorem boxFree_cube_12 : BoxFreeCubeExists 12 := exists_boxFree_12
theorem boxFree_cube_14 : BoxFreeCubeExists 14 := exists_boxFree_14

/-- **Doubling lemma**, for every `k ≥ 1`. -/
theorem doubling : DoublingStatement := fun _ hk f hf => double_boxFree hk f hf

/-- **No affine-box-free block of side `k ≥ 10`** (the counting half of "doubling stops at 16"). -/
theorem no_affine_box_free_10 : NoAffineBoxFree10Statement := fun _ hk =>
  NoAffine10.no_affineBoxFree hk

/-- **Doubling stops at 16**: no affine-box-free block for any `k ≥ 9`. -/
theorem no_affine_box_free_9 : NoAffineBoxFree9Statement := fun _ hk =>
  NoAffine9.no_affineBoxFree_ge9 hk

end BoxFreeCubes

#print axioms BoxFreeCubes.boxFree_cube_16
#print axioms BoxFreeCubes.all_up_to_16
#print axioms BoxFreeCubes.boxFree_cube_12
#print axioms BoxFreeCubes.boxFree_cube_14
#print axioms BoxFreeCubes.doubling
#print axioms BoxFreeCubes.no_affine_box_free_10
#print axioms BoxFreeCubes.no_affine_box_free_9
