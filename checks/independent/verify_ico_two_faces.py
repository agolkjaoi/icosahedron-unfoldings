"""Integer checks for the two-face argument. Pairs a,b represent a+b*z
where z^2=z-1. A projected vector is stored doubled. Standard library only.
The choice of paths and the global signature are arguments in the note.
"""

from collections import Counter
from itertools import product

O = (0, 0)
I = (1, 0)
Z = (0, 1)


def add(*xs):
    return tuple(map(sum, zip(*xs)))


def neg(x):
    return -x[0], -x[1]


def diff(x, y):
    return add(x, neg(y))


def mul(x, y):
    a, b = x
    c, d = y
    return a*c-b*d, a*d+b*c+b*d


def conj(x):
    return x[0]+x[1], -x[1]


def norm(x):
    return mul(x, conj(x))[0]


def orientation(x, y):
    return x[0]*y[1]-x[1]*y[0]


def fan(units):
    counts = Counter()
    for rest in product([O]+units, repeat=4):
        v = [I, *rest, conj(Z)]
        if any(norm(diff(v[j], v[i])) > 1 or norm(diff(mul(conj(Z), v[i]), v[j])) > 1
               for i in range(5) for j in range(i+1, 5)):
            continue
        signs = [orientation(a, b) for a, b in zip(v, v[1:])]
        assert set(signs) <= {0, -1}
        counts[signs.count(-1)] += 1
    assert counts == {0: 20, 1: 28}
    print("Normalized fans by number of negative faces:", dict(counts))


def projection(units):
    # 2w = u(g_i + z g_{i+1}) relative to the three slots.
    for u in units:
        t = mul(u, Z)
        coords = neg(t), diff(u, mul(t, Z)), t
        d1, d2 = [diff(b, a) for a, b in zip(coords, coords[1:])]
        assert d1 == add(u, u) and d2 == mul(mul(Z, Z), d1)
        assert any(a % 2 for a in coords[0])
        # A(2w) = -(d1*conj(u)+d2*conj(t))/(1+z) = -2.
        assert add(mul(d1, conj(u)), mul(d2, conj(t))) == (2, 2)
        for a in units:
            b = neg(mul(Z, a))  # original face, clockwise
            assert add(mul(a, conj(u)), mul(b, conj(t))) == O
    print("Projection: all 36 phase pairs passed; doubled first coordinate odd mod 2.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O or -OO to keep all checks active")
    units = [I]
    for _ in range(5):
        units.append(mul(Z, units[-1]))
    fan(units)
    projection(units)
