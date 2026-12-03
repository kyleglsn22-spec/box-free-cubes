#!/usr/bin/env python3
"""Independent checks of every colouring in data/, with no SAT solver and no third-party packages.

    python3 -I verify/check_cubes.py          (about half a minute)

1. Each cube file is box-free: every pair of x-planes and every pair of y-lines is examined, and a box
   is monochromatic exactly when two z-levels have all four cells equal to the same colour.
   A second, plain brute force over all boxes is run on the 12-cube as a cross-check of the method.
2. The tables in the Lean files equal the data files (bit z of rows[x][y] = character n*y+z of line x).
3. data/f8.json is affine on no box of [8]^3, data/cube16.txt is its doubling, and the closed F_8 trace
   formula of the paper is also affine on no box.
4. The two grown 16-cubes are box-free and are not doubled: the script prints how many pairs of
   complementary slices each axis has (a doubled 16-cube has 8 on every axis).
Exits non-zero if any check fails.
"""
import itertools, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ok = True


def check(label, cond):
    global ok
    print(("PASS  " if cond else "FAIL  ") + label)
    ok = ok and bool(cond)


def load_txt(name):
    lines = [l.strip() for l in open(os.path.join(ROOT, "data", name)) if l.strip()]
    return lines


def load_json14():
    return json.load(open(os.path.join(ROOT, "data", "cube14.json")))["colouring"]


def to_cube(lines):
    n = len(lines)
    assert all(len(l) == n * n and set(l) <= set("01") for l in lines), "bad format"
    return [[[int(lines[x][n * y + z]) for z in range(n)] for y in range(n)] for x in range(n)]


def mono_boxes(c, n=None):
    """Number of monochromatic boxes, counted via plane/line pairs (exhaustive)."""
    n = n or len(c)
    total = 0
    for x1, x2 in itertools.combinations(range(n), 2):
        for y1, y2 in itertools.combinations(range(n), 2):
            ones = zeros = 0
            for z in range(n):
                s = c[x1][y1][z] + c[x1][y2][z] + c[x2][y1][z] + c[x2][y2][z]
                ones += s == 4
                zeros += s == 0
            total += ones * (ones - 1) // 2 + zeros * (zeros - 1) // 2
    return total


def mono_boxes_brute(c):
    n = len(c)
    bad = 0
    for x1, x2 in itertools.combinations(range(n), 2):
        for y1, y2 in itertools.combinations(range(n), 2):
            for z1, z2 in itertools.combinations(range(n), 2):
                s = sum(c[x][y][z] for x in (x1, x2) for y in (y1, y2) for z in (z1, z2))
                bad += s in (0, 8)
    return bad


def lean_rows(fname, defname):
    src = open(os.path.join(ROOT, "BoxFreeCubes", fname)).read()
    body = src[src.index("def %s " % defname):]
    body = body[body.index("[") + 1: body.index("]]") + 1]
    return [list(map(int, re.findall(r"\d+", r))) for r in re.findall(r"\[([^\]]*)\]", body)]


def matches_lean(c, rows):
    n = len(c)
    return len(rows) == n and all(len(r) == n for r in rows) and all(
        ((rows[x][y] >> z) & 1) == c[x][y][z] for x in range(n) for y in range(n) for z in range(n))


def affine_on(v):
    """v[i][j][l] for i,j,l in {0,1}: is v = a + b i + c j + d l (mod 2)?"""
    a = v[0][0][0]
    b, cc, d = v[1][0][0] ^ a, v[0][1][0] ^ a, v[0][0][1] ^ a
    return all(v[i][j][l] == a ^ (b & i) ^ (cc & j) ^ (d & l)
               for i in (0, 1) for j in (0, 1) for l in (0, 1))


def affine_boxes(f, k):
    bad = 0
    for x in itertools.combinations(range(k), 2):
        for y in itertools.combinations(range(k), 2):
            for z in itertools.combinations(range(k), 2):
                v = [[[f(x[i], y[j], z[l]) for l in (0, 1)] for j in (0, 1)] for i in (0, 1)]
                bad += affine_on(v)
    return bad


def complementary_pairs(c):
    """For each axis, the size of a maximum set of disjoint pairs of complementary slices (greedy is exact:
    complementarity is an equivalence-like matching where each slice has at most one complement class)."""
    n = len(c)
    out = []
    for axis in range(3):
        def sl(t):
            if axis == 0:
                return tuple(c[t][y][z] for y in range(n) for z in range(n))
            if axis == 1:
                return tuple(c[x][t][z] for x in range(n) for z in range(n))
            return tuple(c[x][y][t] for x in range(n) for y in range(n))
        S = [sl(t) for t in range(n)]
        used, pairs = set(), 0
        for a in range(n):
            if a in used:
                continue
            for b in range(a + 1, n):
                if b not in used and all(p != q for p, q in zip(S[a], S[b])):
                    used |= {a, b}
                    pairs += 1
                    break
        out.append(pairs)
    return out


# --- 1 and 2: the three Lean-checked cubes -------------------------------------------------------
c12 = to_cube(load_txt("cube12.txt"))
c14 = to_cube(load_json14())
c16 = to_cube(load_txt("cube16.txt"))
check("cube12.txt: 0 monochromatic boxes (plane/line pairs)", mono_boxes(c12) == 0)
check("cube12.txt: 0 monochromatic boxes (plain brute force over 287,496 boxes)", mono_boxes_brute(c12) == 0)
check("cube14.json: 0 monochromatic boxes", mono_boxes(c14) == 0)
check("cube16.txt: 0 monochromatic boxes", mono_boxes(c16) == 0)
check("cube16.txt restricted to [15]^3: 0 monochromatic boxes", mono_boxes(c16, 15) == 0)
check("Lean table Cube12.lean `rows` = cube12.txt", matches_lean(c12, lean_rows("Cube12.lean", "rows")))
check("Lean table Cube14.lean `rows14` = cube14.json", matches_lean(c14, lean_rows("Cube14.lean", "rows14")))
check("Lean table Cube16.lean `rows` = cube16.txt", matches_lean(c16, lean_rows("Cube16.lean", "rows")))

# --- 3: the 8-block and doubling ---------------------------------------------------------------------
f8 = json.load(open(os.path.join(ROOT, "data", "f8.json")))["f"]
F = lambda x, y, z: int(f8[x][8 * y + z])
check("f8.json: affine on none of the 21,952 boxes of [8]^3", affine_boxes(F, 8) == 0)
check("cube16.txt is the doubling of f8.json",
      all(c16[x][y][z] == F(x % 8, y % 8, z % 8) ^ (x >= 8) ^ (y >= 8) ^ (z >= 8)
          for x in range(16) for y in range(16) for z in range(16)))


def gf8_mul(a, b):  # F_8 = F_2[t]/(t^3 + t + 1)
    r = 0
    for i in range(3):
        if (b >> i) & 1:
            r ^= a << i
    for i in (4, 3):
        if (r >> i) & 1:
            r ^= 0b1011 << (i - 3)
    return r


INV = {a: next(b for b in range(1, 8) if gf8_mul(a, b) == 1) for a in range(1, 8)}
tr = lambda u: (u ^ gf8_mul(u, u) ^ gf8_mul(gf8_mul(u, u), gf8_mul(u, u))) & 1


def trace_formula(x, y, z):
    if x == y == z:
        return 0
    if y == z:
        return 1
    if x == y or x == z:
        return 0
    return tr(gf8_mul(y ^ x, INV[z ^ x]))  # subtraction in F_8 is XOR


check("trace formula f = Tr((y-x)/(z-x)) (paper section 2.4) is affine on no box",
      all(tr(u) in (0, 1) for u in range(8)) and affine_boxes(trace_formula, 8) == 0)

# --- 4: the non-doubled 16-cubes ---------------------------------------------------------------------
for name in ("cube16_grown_from_14.txt", "cube16_grown_from_12.txt"):
    c = to_cube(load_txt(name))
    check("%s: 0 monochromatic boxes" % name, mono_boxes(c) == 0)
    pairs = complementary_pairs(c)
    print("      complementary slice pairs per axis (x, y, z): %s (doubled 16-cube: 8, 8, 8)" % (pairs,))
    check("%s: not a doubled cube (fewer than 8 complementary pairs on some axis)" % name, min(pairs) < 8)
check("cube16.txt: doubled (8 complementary slice pairs on every axis)", complementary_pairs(c16) == [8, 8, 8])

print("ALL CHECKS PASSED" if ok else "SOME CHECKS FAILED")
sys.exit(0 if ok else 1)
