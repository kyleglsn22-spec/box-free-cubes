# The doubling lemma

**Where it came from.** A box-free 14-cube found by a symmetric SAT search turned out to have four times the
symmetry that was imposed: shifting by 7 along any single axis swaps every colour,
`c(x+7, y, z) = 1 − c(x, y, z)` (and the same in `y` and `z`). So it is a doubled 7-cube. That suggested the
construction below.

**Lemma (paper proof).** Let `f : [k]^3 → 𝔽₂` be such that on no box `{x₁,x₂} × {y₁,y₂} × {z₁,z₂}` (`x₁ ≠ x₂`,
`y₁ ≠ y₂`, `z₁ ≠ z₂`) is `f` affine, i.e. of the form `f(x_i, y_j, z_l) = a + b·i + c·j + d·l` for `i, j, l ∈ {0,1}`.
Put `h(x) = [x ≥ k]` and

  `c(x, y, z) = f(x mod k, y mod k, z mod k) + h(x) + h(y) + h(z)` on `[2k]^3`.

Then `c` has no monochromatic box.

*Proof.* Take a box in `[2k]^3`. If `x₁ ≡ x₂ (mod k)`, the two x-faces are complementary (`h` differs, `f` agrees),
so the box is not monochromatic; the same for `y` and `z`. Otherwise the residues are distinct in all three coordinates,
so they span a box of `[k]^3`. If the box were monochromatic with colour `b`, then
`f(x̄_i, ȳ_j, z̄_l) = b + h(x_i) + h(y_j) + h(z_l)` on it, which is affine. ∎

Formalised in Lean for every `k ≥ 1`: `BoxFreeCubes/Doubling.lean` (`double_boxFree`), statement `DoublingStatement` in `BoxFreeCubes/Spec.lean`.

Monochromatic boxes are affine, so an affine-box-free `f` is also box-free. The condition is stronger: each box forbids
16 of the 256 patterns, not 2. But the search space is 8 times smaller, and SAT handles it easily.

**The 8-block.** `data/f8.json` is an 8 × 8 × 8 block affine on no box (SAT, 0.1 s, under a diagonal shift by 2).
Its doubling is `data/cube16.txt`. A closed formula also works: identify `[8]` with `F_8 = F_2[t]/(t³ + t + 1)` and
put `f(x,y,z) = Tr((y − x)/(z − x))` for distinct `x, y, z`, `f = 1` if `y = z ≠ x`, `f = 0` otherwise.
`verify/check_cubes.py` checks both.

**Limits.** No block of side `k ≥ 9` is affine on no box (`counting.md`), so doubling gives at most 16. Colourings
doubled on only two axes also stop at 16 (`two-axis.md`).
