# Box-free cubes: a box-free 16-cube and the limits of doubling

Colour every cell of the grid `[n]³ = {0,…,n−1}³` red or blue. A **box** is a set of eight cells
`{x₁,x₂} × {y₁,y₂} × {z₁,z₂}` with `x₁ ≠ x₂`, `y₁ ≠ y₂`, `z₁ ≠ z₂`. A colouring is **box-free** if no box
has all eight cells the same colour.

**Question** (J. F. Alm and A. Miller, arXiv:2611.19635): what is the largest `n` for which `[n]³` has a
box-free colouring? They proved `n ≤ 20` and found colourings up to `n = 10`. Box-free 11- and 12-cubes were then
posted by others (see Credits).

**This repository shows `n ≥ 16`.** So the answer is somewhere from 16 to 20.

> **The problem is still open.** Our working guess is that 16 is the answer, but nobody has ruled out a
> box-free 17-cube. Work on that continues in the lab repository (see "Where the work happens" below).
> This repository holds the finished, checked results only.

## Results

| Result | Status | Where |
| --- | --- | --- |
| A box-free colouring of `[16]³` exists (and so of `[n]³` for every `n ≤ 16`) | **Lean-checked**: the kernel checks all 1,728,000 boxes of an explicit colouring | `BoxFreeCubes/Cube16.lean`, `data/cube16.txt` |
| Box-free 12-cube and 14-cube (found earlier, by symmetric SAT searches) | **Lean-checked** | `BoxFreeCubes/Cube12.lean`, `Cube14.lean` |
| **Doubling lemma**: if `f : [k]³ → 𝔽₂` is affine on no box, then `f(x mod k, y mod k, z mod k) + [x ≥ k] + [y ≥ k] + [z ≥ k]` is box-free on `[2k]³` | **Lean-checked**, every `k ≥ 1` | `BoxFreeCubes/Doubling.lean`, `proofs/doubling.md` |
| **Doubling stops at 16**: no `f : [k]³ → 𝔽₂` with `k ≥ 9` is affine on no box | **Lean-checked** (`k ≥ 10` by counting; `k = 9` by the determinant step, Barba's bound) | `BoxFreeCubes/NoAffine10.lean`, `NoAffine9.lean`, `proofs/counting.md` |
| **Two-axis doubling also stops at 16**: no box-free cube of side `≥ 18` is doubled on two of its axes | Written proof, internal audit passed, **not formalised** | `proofs/two-axis.md` |
| No box-free 17-cube contains a doubled 16-cube | **Computer-verified** (512 SAT cases, all unsatisfiable; solver verdicts, no proof certificates yet) | `computations/c4-check/` |
| Two non-doubled 16-cubes (grown from doubled 14- and 12-cubes) | Checked by brute force (not in Lean) | `data/cube16_grown_from_14.txt`, `data/cube16_grown_from_12.txt` |
| **BF-9**: every C4-free 20 × 20 0/1 matrix with at least 95 ones embeds in `PG(2,4)` (the 95 case is new as far as we know; 96 is Damásdi–Héger–Szőnyi) | Written proof, internal audit passed, **not formalised** | `proofs/stability/bf9.md` |
| **BF-11**: the same with at least 94 ones; sharp, a 93-one matrix does not embed | Written proof plus two small enumerations (exact cover twice, SAT once), internal audit passed, **not formalised** | `proofs/stability/bf94.md` |
| **BF-10**: in a box-free 20-cube some slot matrix has at most 94 ones (a step toward "no box-free 20-cube") | Written proof plus a short exact computation, internal audit passed, **not formalised** | `proofs/cube95/README.md` |

In the notation of Alm and Miller, `m(n)` is the least number of monochromatic boxes in a colouring of `[n]³`.
The 16-cube gives `m(n) = 0` for every `n ≤ 16`.

The full story, with proofs, is the paper draft `paper/draft.md` ("A box-free 16-cube and the limits of
doubling"). It has not been reviewed by an outside expert yet.

## What is *not* claimed

- We do **not** claim that 16 is the answer. A 17-cube (or anything up to 20) is still possible.
- Searches for a 17-cube (symmetric ansatz searches, a "rolling table" search, growing 16-cubes) all ended
  with no answer within their time limits. Timeouts are **not** proofs that no 17-cube exists. They are
  recorded in the paper (section 5) and in the lab repository.

## How to check everything

**Lean** (Lean 4 `v4.33.1`, Mathlib `v4.33.1`):

```
lake exe cache get     # download compiled Mathlib
lake build             # about a minute after the cache
```

The statements are in **`BoxFreeCubes/Spec.lean`**, a short file with definitions only and no proofs, so
you can read exactly what is claimed. `BoxFreeCubes/Main.lean` proves each statement word for word, and
its `#print axioms` lines show that only Lean's standard axioms are used (`propext`, `Quot.sound`, and
`Classical.choice` in the Mathlib counting proof). There is no `sorry`.

**Data** (Python 3, no extra packages, a few seconds):

```
python3 -I verify/check_cubes.py
```

This independently re-checks every colouring in `data/` box by box, checks that the tables inside the Lean
files are the same colourings, checks that `data/f8.json` is affine on no box and that the 16-cube is its
doubling, checks the closed formula for the 8-block from the paper, and confirms the two grown 16-cubes are
not doubled.

**The 17-cube reduction** (`computations/c4-check/`): `python3 -I computations/c4-check/summarize.py` reads
the 512 solver logs. Re-running the cases needs PySAT (CaDiCaL 1.5.3) and about 31 CPU-hours.

## Data formats

- `data/cube12.txt`, `data/cube16.txt`, `data/cube16_grown_*.txt`: `n` lines of `n²` characters `0`/`1`;
  character `n·y + z` of line `x` is the colour of cell `(x, y, z)`.
- `data/cube14.json`: the same, as the list `"colouring"` (with the SAT search settings in `"spec"`).
- `data/f8.json`: the 8 × 8 × 8 block; character `8·y + z` of string `x` in `"f"` is `f(x, y, z)`.

## Where the work happens

This is a **spin-out** of the public lab repository
[`kyleglsn22-spec/open-problems-lab`](https://github.com/kyleglsn22-spec/open-problems-lab), which is
the workshop: all search scripts, logs, dead ends, audits and the live status of each claim live there
(`explorer/box-free/`, `Lab/BoxFree/`, `ledger/box-free-cubes.md`, `papers/box-free-cubes/`).
Cube work continues in the lab. When a new result there is finished and has passed the lab's audit, it is
copied here; `SYNC.md` says what is copied and how. If the two ever disagree, the lab's ledger is the
current record and this repository is behind.

## Credits

- The problem, the upper bound 20 and the colourings up to 10 are due to J. F. Alm and A. Miller
  (arXiv:2611.19635).
- The earliest box-free 11-cube we know of is due to V. Genkin (Zenodo preprint doi:10.5281/zenodo.24397815, 20 November 2026);
  another, with a Lean proof, was posted by GitHub user Jac0xb (`alm-miller-box-free-colorings-lean`, 28 November).
- The first box-free 12-cubes are due to Trit3 (trit3.com/research, 22 November 2026). Our 12-cube was found
  independently a week later (29 November); earlier versions of this repository wrongly called it the first.
- The 14- and 16-cubes, the doubling lemma and the results on its limits are ours: Christopher
  Gilson, with AI assistance (Claude, Anthropic), including an in-house audit process in which a separate
  AI session re-derives each proof and re-runs each computation. Ben Bailey (RocketSloth) ran helper search
  chunks. See the paper's acknowledgements.
- Related earlier work on monochromatic rectangles and boxes in coloured grids: Fenner, Gasarch, Glover and
  Purewal; Cooper, Fenner and Purewal.

## License

Apache License 2.0 (`LICENSE`), the same as Mathlib.
