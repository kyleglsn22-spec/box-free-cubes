/-!
# Specification: box-free cubes

This file holds **only definitions and statements**, no proofs. It imports nothing beyond core Lean,
so a reader can check that the theorems in `BoxFreeCubes/Main.lean` prove what they claim by reading
this one short file.

## The problem (Alm–Miller, arXiv:2611.19635)

Colour every cell of the grid `[n]³ = {0,…,n−1}³` with one of two colours. A *box* is a set of eight
cells `{x₁,x₂} × {y₁,y₂} × {z₁,z₂}` with `x₁ ≠ x₂`, `y₁ ≠ y₂`, `z₁ ≠ z₂`. The colouring is *box-free*
if no box has all eight cells the same colour. What is the largest `n` with a box-free colouring of
`[n]³`? Alm and Miller proved `n ≤ 20`. This repository proves `n ≥ 16`. **The exact answer is open.**

Colours are `Bool`; a colouring of `[n]³` is a function `Fin n → Fin n → Fin n → Bool`.
-/

namespace BoxFreeCubes.Spec

/-! ## Box-free colourings -/

/-- The box with sides `{x₁, x₂}`, `{y₁, y₂}`, `{z₁, z₂}` is monochromatic under `c`:
all eight corners have the same colour `b`. -/
def MonoBox {n : Nat} (c : Fin n → Fin n → Fin n → Bool) (x₁ x₂ y₁ y₂ z₁ z₂ : Fin n) : Prop :=
  ∃ b : Bool, ∀ x y z : Fin n, (x = x₁ ∨ x = x₂) → (y = y₁ ∨ y = y₂) → (z = z₁ ∨ z = z₂) →
    c x y z = b

/-- `c` is box-free: no box with two distinct values in every coordinate is monochromatic. -/
def BoxFree {n : Nat} (c : Fin n → Fin n → Fin n → Bool) : Prop :=
  ∀ x₁ x₂ y₁ y₂ z₁ z₂ : Fin n, x₁ ≠ x₂ → y₁ ≠ y₂ → z₁ ≠ z₂ → ¬ MonoBox c x₁ x₂ y₁ y₂ z₁ z₂

/-- A box-free 2-colouring of `[n]³` exists. -/
def BoxFreeCubeExists (n : Nat) : Prop :=
  ∃ c : Fin n → Fin n → Fin n → Bool, BoxFree c

/-! ## Affine boxes and the doubling construction -/

/-- `f` is affine over `𝔽₂` on the box `{x₁,x₂} × {y₁,y₂} × {z₁,z₂}`: writing the box in local
coordinates `i, j, l ∈ {0,1}` (`false ↦ x₁`, `true ↦ x₂`, and likewise for `y`, `z`), the eight
values are `a + b·i + c·j + d·l` (mod 2) for some `a b c d`. Monochromatic is the case `b = c = d = 0`. -/
def AffineOn {k : Nat} (f : Fin k → Fin k → Fin k → Bool) (x₁ x₂ y₁ y₂ z₁ z₂ : Fin k) : Prop :=
  ∃ a b c d : Bool, ∀ i j l : Bool,
    f (if i then x₂ else x₁) (if j then y₂ else y₁) (if l then z₂ else z₁) =
      xor a (xor (b && i) (xor (c && j) (d && l)))

/-- `f` is affine on no box with two distinct values in every coordinate. -/
def AffineBoxFree {k : Nat} (f : Fin k → Fin k → Fin k → Bool) : Prop :=
  ∀ x₁ x₂ y₁ y₂ z₁ z₂ : Fin k, x₁ ≠ x₂ → y₁ ≠ y₂ → z₁ ≠ z₂ → ¬ AffineOn f x₁ x₂ y₁ y₂ z₁ z₂

/-- The doubled colouring of `[2k]³`:
`c(x, y, z) = f(x mod k, y mod k, z mod k) + [x ≥ k] + [y ≥ k] + [z ≥ k]` (mod 2). -/
def double {k : Nat} (hk : 0 < k) (f : Fin k → Fin k → Fin k → Bool) (x y z : Fin (2 * k)) : Bool :=
  xor (f ⟨x.val % k, Nat.mod_lt _ hk⟩ ⟨y.val % k, Nat.mod_lt _ hk⟩ ⟨z.val % k, Nat.mod_lt _ hk⟩)
    (xor (decide (k ≤ x.val)) (xor (decide (k ≤ y.val)) (decide (k ≤ z.val))))

/-! ## The statements proved in `BoxFreeCubes/Main.lean` -/

/-- **Main result.** A box-free colouring of `[16]³` exists. -/
def Cube16Statement : Prop := BoxFreeCubeExists 16

/-- Box-free colourings of `[n]³` exist for every `n ≤ 16`. -/
def AllUpTo16Statement : Prop := ∀ n : Nat, n ≤ 16 → BoxFreeCubeExists n

/-- **Doubling lemma.** If `f` is affine on no box of `[k]³`, its doubling is a box-free colouring
of `[2k]³`. -/
def DoublingStatement : Prop :=
  ∀ (k : Nat) (hk : 0 < k) (f : Fin k → Fin k → Fin k → Bool), AffineBoxFree f → BoxFree (double hk f)

/-- **Doubling stops (counting half).** No `f : [k]³ → 𝔽₂` with `k ≥ 10` is affine on no box. -/
def NoAffineBoxFree10Statement : Prop :=
  ∀ k : Nat, 10 ≤ k → ¬ ∃ f : Fin k → Fin k → Fin k → Bool, AffineBoxFree f

/-- **Doubling stops at 16.** No `f : [k]³ → 𝔽₂` with `k ≥ 9` is affine on no box, so doubling
gives box-free cubes of side at most 16 (`proofs/counting.md`, with the `k = 9` determinant step). -/
def NoAffineBoxFree9Statement : Prop :=
  ∀ k : Nat, 9 ≤ k → ¬ ∃ f : Fin k → Fin k → Fin k → Bool, AffineBoxFree f

end BoxFreeCubes.Spec
