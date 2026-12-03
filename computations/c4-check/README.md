# No box-free 17-cube contains a doubled 16-cube (computer-verified)

Paper section 4.2. Status: **computer-verified by SAT solver verdicts, without proof certificates.** A re-check
with DRAT certificates or a second solver would make it airtight.

**Reduction (written, audited).** If a doubled 16-cube gained a new x-value and a new y-value, look at the
corner column `K(z)` (new x, new y, z). Pick one level from each of 7 of the 8 residue classes of `z` mod 8; four of
those corner cells share a colour. On those 4 levels the cube is `g(x mod 8, y mod 8, z) + [x ≥ 8] + [y ≥ 8]` with
`g : [8] × [8] × [4] → 𝔽₂` affine on no box. So it is enough to show:

> For every such `g`, the `16 × 16 × 4` colouring has no extension by a new x-slice and a new y-slice with a
> constant corner column.

**Check.** `c4chunk.py` encodes this for CaDiCaL 1.5.3 (via PySAT), with sound symmetry breaking (each `g` may be
normalised so `g(r,0,0) = g(0,s,0) = 0`, then double-lex order), and splits it into 512 cases by the 9 bits
`g(r,s,0)`, `1 ≤ r,s ≤ 3`. **All 512 cases are UNSAT** (`logs/`, about 31 CPU-hours, hardest case 2.8 hours).

    python3 -I summarize.py                 # read the logs
    python3 c4chunk.py selftest             # needs: pip install python-sat
    python3 c4chunk.py chunk --id J --log logs/c4-chunk-J.jsonl    # cases 8J .. 8J+7, J = 0..63

Chunks with a `-b` suffix are re-runs of the same cases. The full derivation and the symmetry-breaking argument are
in the lab repository, `explorer/box-free/extend/README.md`, section "The corner column".
