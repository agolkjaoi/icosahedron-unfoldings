"""Additional finite check at the candidate minimum six-leaf period v = 5.

Based on the four-coordinate lattice in section 5. This calculation is
separate from the lower-bound proof. All counts are for formal vectors,
not geometrically realized nets.

We test two finite sets independently: the non-singular norm-30 shell
and the non-singular residue classes modulo 5. Then we compare the two
sets under reduction. The latter step does not assume transitivity of any
reflection group. Only the Python standard library is required.
"""

from collections import Counter, defaultdict
from itertools import combinations, product

from verify_ico_shells import (
    ZERO, add, candidate_shell, eta_times, negative, norm, phases, root_directions,
)


def mod5(v):
    return v[0] % 5, v[1] % 5


def measurements(x, directions):
    """Return b* x up to units for 40 directions or None for a zero value."""
    values = {eta_times(y) for y in x}
    for direction in directions:
        a, b, c = [x[i] if sign == 1 else negative(x[i]) for i, sign in direction]
        for y in phases(b):
            u = add(a, y)
            values.update(add(u, z) for z in phases(c))
        if ZERO in values:
            return None
    return values


def count_regular_classes(directions):
    # E/5E is a field because w²+w+1 is irreducible mod 5. Reduction of
    # Lambda onto (E/5E)^4 is surjective (eta*E^4 is already sufficient),
    # with kernel 5*Lambda because 5 is invertible mod eta. Regularity in
    # (II) is therefore tested by the same 40 linear forms mod 5.
    nonzero = [v for v in product(range(5), repeat=2) if v != ZERO]
    normalized_count = 0
    for tail in product(nonzero, repeat=3):
        # The first coordinate is nonzero, so normalize it to 1 by scaling.
        values = measurements(((1, 0),) + tail, directions)
        if values and all(mod5(v) != ZERO for v in values):
            normalized_count += 1
    total = normalized_count * len(nonzero)
    print("Regular classes mod 5: normalized", normalized_count, "full", total)
    return total


def reduced_shell(directions):
    groups = defaultdict(list)
    for x in candidate_shell(4):
        values = measurements(x, directions)
        if not values:
            continue
        if any(mod5(v) == ZERO for v in values):
            raise ArithmeticError(f"Singular reduction mod 5 for x = {x}")
        groups[tuple(map(mod5, x))].append(x)
    print("Regular shell points:", sum(map(len, groups.values())))
    print("Multiplicity -> number of classes:", dict(Counter(map(len, groups.values()))))
    return groups


def check_simplex(group):
    # In the usual Euclidean metric all 10 squared distances should be 75.
    # The even lattice metric Q used in section 7 scales these to 50.
    if len(group) != 5:
        raise ArithmeticError("Unexpected multiplicity")
    for x, y in combinations(group, 2):
        if sum(norm(add(a, negative(b))) for a, b in zip(x, y)) != 75:
            raise ArithmeticError(f"Unexpected squared distance for {x},{y}")
    for column in zip(*group):
        if any(sum(component) != 0 for component in zip(*column)):
            raise ArithmeticError("Group not centered at the origin")


def check_pairs(groups):
    # A line over F_5 contains a, 2a, 4a and 3a. The last two
    # simplices are negatives of the first two by lattice symmetry.
    def multiple(a, k):
        return tuple((k*m % 5, k*n % 5) for m, n in a)

    lines = 0
    for a, xs in groups.items():
        line = {multiple(a, k) for k in (1, 2, 3, 4)}
        if len(line) != 4 or not line <= groups.keys():
            raise ArithmeticError("Invalid scalar line")
        if a != min(line):
            continue
        lines += 1
        for k in (1, 2):
            negated = {tuple(map(negative, x)) for x in groups[multiple(a, k)]}
            if negated != set(groups[multiple(a, -k)]):
                raise ArithmeticError("Opposite fibers disagree")
        for x, y in product(xs, groups[multiple(a, 2)]):
            # This sum is 3 times the real inner product for Q.
            if sum(2*m*p + 2*n*q - m*q - n*p
                   for (m, n), (p, q) in zip(x, y)) != 0:
                raise ArithmeticError("Doubled class fails real orthogonality")
    if lines != 7776:
        raise ArithmeticError("Unexpected number of scalar lines")
    print("F_5 lines:", lines, "| all doubled fibers orthogonal; opposite fibers negated.")


def main():
    directions = root_directions(4)
    total = count_regular_classes(directions)
    groups = reduced_shell(directions)
    # We have already checked inclusion. Equal finite cardinalities imply
    # every regular residue class has a representative on this shell.
    if total != 31104 or len(groups) != total:
        raise ArithmeticError("Unexpected class count")
    for group in groups.values():
        check_simplex(group)
    print("All fibers are centered regular 4-simplices; squared side 75 (Q = 50).")
    check_pairs(groups)


if __name__ == "__main__":
    main()
