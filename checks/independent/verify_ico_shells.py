"""Direct shell check for sections 5–9 of the icosahedron revision.

An ordered integer difference vector d corresponds bijectively to x in the
right column of section 5. We assume this identification and D = ||x||²/3.
We count x satisfying (I) at D4 = 3 and D5 = 10. These are NOT numbers of
unfoldings. No quotient by units, permutations or conjugation is taken.

The algorithm does not use the reflection, orbit argument or double count
in the manuscript. For every regular x in the D5 shell, it also tests that
the values c* d hit BOTH associate classes of norm 21. This is a check of
the last step only, not a verification of the whole period argument.

Run with Python 3.10+ using only its standard library.
"""

from collections import Counter, defaultdict
from itertools import product
from math import isqrt


# A pair (m, n) denotes m + n*w, w² + w + 1 = 0.  eta = 1 + 2*w.
ZERO = (0, 0)


def norm(x):
    m, n = x
    return m*m - m*n + n*n


def residue(x):
    return sum(x) % 3  # w = 1 mod eta


def negative(x):
    return -x[0], -x[1]


def add(x, y):
    return x[0]+y[0], x[1]+y[1]


def eta_times(x):
    m, n = x
    return m - 2*n, 2*m - n


def phases(x):
    m, n = x
    return (x, (-n, m-n), (n-m, -m))  # x, w*x, w²*x


def integers_up_to(limit):
    # 4*N(x) = (2*m-n)² + 3*n², and similarly after exchanging m,n.
    radius = isqrt(4*limit // 3)
    for x in product(range(-radius, radius+1), repeat=2):
        if norm(x) <= limit:
            yield x


def norm21_classes():
    # Since c* d = -conj(z) (b* x)/eta, work directly with b* x.
    # The fixed unit -conj(z) has no effect on membership in a class.
    remaining = {x for x in integers_up_to(21) if norm(x) == 21}
    targets = []
    while remaining:
        u = min(remaining)
        orbit = set(phases(u) + phases(negative(u)))
        if len(orbit) != 6 or not orbit <= remaining:
            raise ArithmeticError("Incorrect unit orbit")
        remaining -= orbit
        targets.append({eta_times(x) for x in orbit})
    if len(targets) != 2:
        raise ArithmeticError("Expected two norm-21 classes")
    return targets


def codewords():
    # Span of 1110 and 01(-1)1 modulo 3.
    return [(a, (a+b) % 3, (a-b) % 3, b) for a, b in product(range(3), repeat=2)]


def root_directions(n):
    # Every norm-3 vector in the root lattice is either a coordinate
    # vector times eta and a unit, or has exactly three unit entries.
    # On a three-element support fix the first sign to +, leaving two
    # independent cube-root phases. Conjugation permutes the phases.
    words = [(1, 1, 1)] if n == 3 else codewords()
    directions = []
    for word in words:
        entries = [(i, 1 if a == 1 else -1) for i, a in enumerate(word) if a]
        if entries and entries[0][1] == 1:
            if len(entries) != 3:
                raise ArithmeticError("Bad root support")
            directions.append(entries)
    return directions


def candidate_shell(n):
    # A zero coordinate is already orthogonal to a coordinate root.
    # Skip it before counting candidates. For n=3, x_4 is fixed to zero
    # and omitted entirely. The two shells have squared norms 9 and 30.
    limit = {3: 9, 4: 30}[n]
    entries = [x for x in integers_up_to(limit) if x != ZERO]
    pairs = defaultdict(list)
    for a, b in product(entries, repeat=2):
        k = norm(a) + norm(b)
        if k <= limit:
            pairs[k, residue(a), residue(b)].append((a, b))
    if n == 3:
        for a in entries:
            for r in range(3):
                key = limit-norm(a), r, (-r-residue(a)) % 3
                for b, c in pairs[key]:
                    yield a, b, c
    else:
        for r, s, t, u in codewords():
            for k in range(2, limit-1):
                for left, right in product(pairs[k, r, s], pairs[limit-k, t, u]):
                    yield left + right


def analyze(n):
    directions = root_directions(n)
    classes = norm21_classes()
    counts = Counter()
    for x in candidate_shell(n):
        counts["nonzero_coordinates"] += 1
        values = {eta_times(y) for y in x}
        for direction in directions:
            a, b, c = [x[i] if sign == 1 else negative(x[i]) for i, sign in direction]
            for y in phases(b):
                u = add(a, y)
                values.update(add(u, z) for z in phases(c))
            if ZERO in values:
                break
        else:
            counts["regular"] += 1
            if n == 4:
                if not any(residue(y) for y in x):
                    counts["eta_zero"] += 1
                if all(values & orbit for orbit in classes):
                    counts["both_norm21"] += 1
                else:
                    raise ArithmeticError(f"Missing norm-21 class for x = {x}")
    return counts


def main():
    expected = {
        3: dict(nonzero_coordinates=702, regular=648),
        4: dict(nonzero_coordinates=252720, regular=155520,
                eta_zero=15552, both_norm21=155520),
    }
    for n in (3, 4):
        counts = analyze(n)
        print(f"D{n+1} equality shell:", dict(counts))
        if counts != expected[n]:
            raise ArithmeticError(f"Unexpected counts for n={n}")


if __name__ == "__main__":
    main()
