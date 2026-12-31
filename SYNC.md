# Syncing from the lab repository

The lab repository `kyleglsn22-spec/open-problems-lab` is the workshop. This repository receives finished
results only. Copy something here only after it has been **merged in the lab and passed the lab's audit**
(a pass review on its lab PR). Open questions, searches in progress, timeouts and dead ends stay in the lab.

## What is copied from where

| Here | Lab source | Changes made when copying |
| --- | --- | --- |
| `BoxFreeCubes/Cube12.lean`, `Cube14.lean`, `Cube16.lean` | `Lab/BoxFree/` same names | namespace `OpenProblemsLab.BoxFree` → `BoxFreeCubes`; `MonoBox`/`BoxFree` come from `BoxFreeCubes.Spec` (`open BoxFreeCubes.Spec`), so their definitions are deleted from `Cube12.lean` and its `MonoBox.swap_*` lemmas are named `Spec.MonoBox.swap_*`; imports `Lab.BoxFree.X` → `BoxFreeCubes.X`; file paths in comments point to this repository |
| `BoxFreeCubes/Doubling.lean` | `Lab/BoxFree/Doubling.lean` | same, and its `AffineOn`/`double` definitions are deleted (they are in `Spec.lean`) |
| `BoxFreeCubes/NoAffine10.lean` | `Lab/BoxFree/NoAffine10.lean` | same, and its `AffineOn`/`AffineBoxFree` definitions are deleted (they are in `Spec.lean`) |
| `BoxFreeCubes/NoAffine9.lean` | `Lab/BoxFree/NoAffine9.lean` | same namespace and import changes; `open BoxFreeCubes.Spec` added |
| `BoxFreeCubes/Spec.lean`, `Main.lean` | written for this repository | a new Lean result gets a `...Statement` in `Spec.lean` and a matching theorem plus `#print axioms` line in `Main.lean` |
| `data/cube12.txt`, `data/cube16.txt` | `explorer/box-free/` same names | none |
| `data/cube14.json` | `explorer/box-free/certs/cube14_chunk8.json` | renamed |
| `data/f8.json` | `explorer/box-free/doubling/f8.json` | none |
| `data/cube16_grown_from_14.txt`, `data/cube16_grown_from_12.txt` | `explorer/box-free/extend/cube16_nondoubled.txt`, `ext_12_0_4-4-4.txt` | split into 16 lines of 256 characters |
| `proofs/counting.md`, `proofs/two-axis.md`, `proofs/two_axis_probe.py` | `explorer/box-free/doubling/counting.md`, `two-axis.md`, `two_axis.py` | relative paths fixed |
| `proofs/doubling.md` | `explorer/box-free/doubling/README.md` (proof section only) | shortened |
| `computations/c4-check/c4chunk.py`, `logs/` | `explorer/box-free/extend/c4chunk.py`, `explorer/box-free/logs/c4-chunk-*.jsonl` | none |
| `proofs/stability/bf9.md`, `lemma2_check.py` | `explorer/box-free/stability/README.md` (proof sections only), `lemma2_check.py` | links to lab-only scripts made absolute |
| `proofs/stability/bf94.md` and its scripts/log | `explorer/box-free/stability/BF94.md`, `bf94_check.py`, `bf94_check.log`, `bf94_sharp93.py` | renamed; links to the lab's tournament files made absolute |
| `proofs/cube95/` | `explorer/box-free/cube95/` | links to lab-only files made absolute |
| `paper/draft.md` | `papers/box-free-cubes/draft.md` | none (its appendix paths refer to the lab repository) |

## How to sync

1. Clone both repositories side by side. Check which lab PRs on box-free cubes merged since the date in the
   log below, and that each has a pass review from the Auditor.
2. Copy the changed files using the table above. For a new Lean file, apply the same namespace and import
   changes, add its statement to `Spec.lean` and its theorem to `Main.lean`.
3. Update the results table in `README.md`. Keep the status words exact: **Lean-checked**, **written proof,
   internal audit passed**, **computer-verified (solver verdicts)**. Never upgrade a status when copying.
4. Run `lake build` and `python3 -I verify/check_cubes.py`. Both must pass.
5. Open a PR here with the list of lab PRs it brings over, and add a line to the log below.
6. Public-repository rules (same as the lab): no email addresses, no budgets, no links to private chats or
   tools. Use the credit names in `README.md`.

If the cube problem is ever settled, this repository becomes the final record: add the final proof and
mark the README accordingly.

## Sync log

| Date | Lab commit | Brought over |
| --- | --- | --- |
| 2026-12-03 | `650bc5f` | initial spin-out: 12/14/16-cube Lean proofs, doubling lemma, no affine-box-free block for `k ≥ 10` (Lean) and `k = 9` (written), two-axis doubling (written, lab PR 4208), 17-cube reduction logs (lab PR 3972), paper draft (lab PR 4209) |
| 2026-12-03 | same edit in the lab | removed a personal-communication conjecture citation (pending permission to cite) from `paper/draft.md` and `proofs/two-axis.md`, same edit as the lab |
| 2026-12-04 | `82e1645` | BF-9 (lab PR 4582), BF-10 and BF-11 (lab PR 4593), all written proofs with internal audit passed |
| 2026-12-04 | `26ab89e` | BF-6 at `k = 9` in Lean (lab PR 4598, internal audit passed): "doubling stops at 16" is now fully Lean-checked |
| 2026-12-31 | `236e1f6` | priority correction (lab PR 4613): earlier 11-cube by Genkin and 12-cubes by Trit3 credited in `README.md` and `paper/draft.md` |
