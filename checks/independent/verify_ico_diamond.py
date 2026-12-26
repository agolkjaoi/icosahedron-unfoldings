"""Independent check of the 42-gon in B sections 9-10. Standard library only.

Points are quadruples (a,b,c,d) representing
    ((a + b sqrt(3))/64, (c + d sqrt(3))/64).
All tests are exact and use integer arithmetic.
"""

from collections import Counter
from itertools import combinations, product


def mul(x, y):
    """Multiply the numerators of two scalars in Z[sqrt(3)]."""
    a, b = x
    c, d = y
    return a*c + 3*b*d, a*d + b*c


def sign(x):
    a, b = x
    if b < 0:
        return -sign((-a, -b))
    if a >= 0:
        return int(a > 0 or b > 0)
    return int(3*b*b > a*a) - int(3*b*b < a*a)


def add(p, q):
    return tuple(x+y for x, y in zip(p, q))


def sub(p, q):
    return tuple(x-y for x, y in zip(p, q))


def scale(x, k, d=1):
    assert all(a*k % d == 0 for a in x)
    return tuple(a*k//d for a in x)


def cross(x, y):
    return sub(mul(x[:2], y[2:]), mul(x[2:], y[:2]))


def dot(x, y):
    return add(mul(x[:2], y[:2]), mul(x[2:], y[2:]))


def orientation(a, b, c):
    return sign(cross(sub(b, a), sub(c, a)))


def on(a, b, c):
    return orientation(a, b, c) == 0 and sign(dot(sub(a, c), sub(b, c))) <= 0


def disjoint(a, b, c, d):
    if on(a, b, c) or on(a, b, d) or on(c, d, a) or on(c, d, b):
        return False
    return (orientation(a, b, c)*orientation(a, b, d) >= 0 or
            orientation(c, d, a)*orientation(c, d, b) >= 0)


def rotate(p, k):
    """Multiply by exp(i k pi/3), using z^2 = z - 1."""
    k %= 6
    if k == 0:
        return p
    if k == 1:
        a, b, c, d = p
        return scale((a-3*d, b-c, c+3*b, d+a), 1, 2)
    if k == 2:
        return sub(rotate(p, 1), p)
    return scale(rotate(p, k-3), -1)


def turn(center, x):
    return add(center, rotate(sub(x, center), 1))


def grid(x, y):
    """B's [x,y] = (x/4, y sqrt(3)/4)."""
    return 16*x, 0, 0, 16*y


def polygon():
    a = (-160, 0, 80, -48)
    b = (0, 0, -80, -48)
    c = (160, 0, 80, -48)
    rows = [
        (a, b, 1, 5, grid(-5, -2), grid(-7, -1), grid(-3, -1), grid(-1, -3)),
        (b, c, 3, 20, (32, 0, 0, -40), grid(1, -5), grid(1, -1), grid(5, -1)),
    ]
    lower = []
    for j, k, num, den, u, p, q, r in rows:
        x = add(j, scale(sub(k, j), num, den))
        y = turn(p, x)
        v = turn(q, u)
        w = turn(r, v)
        z = sub(add(j, k), x)
        assert z == turn(r, turn(q, y))
        lower.extend([j, x, p, y, u, q, v, r, w, z])
    lower.append(c)
    return lower + [scale(x, -1) for x in lower]


def in_diamond(p):
    # x and y are represented by their numerators. 64h = 80 + 48 sqrt(3).
    return all(sign(sub(add(scale(p[:2], i), scale(p[2:], j)), (80, 48))) <= 0
               for i, j in product((-1, 1), repeat=2))


def check_polygon(poly, sides):
    assert len(poly) == len(set(poly)) == 42
    assert all(in_diamond(p) for p in poly)
    twice_area = (0, 0)
    for i, (a, b) in enumerate(sides):
        assert orientation(a, b, poly[(i+2) % 42]) != 0
        twice_area = add(twice_area, cross(a, b))
    assert twice_area == (0, 2*5*64*64)
    count = 0
    for i, j in combinations(range(42), 2):
        if j-i not in (1, 41):
            assert disjoint(*sides[i], *sides[j])
            count += 1
    assert count == 819
    print("PASS: 42 vertices, 819 disjoint nonadjacent side pairs, "
          "area 5 sqrt(3), diamond containment")


BLOCKS = (0, 10, 21, 31)
LEAVES = {base+i for base in BLOCKS for i in (2, 5, 7)}


def check_lattice(poly, sides):
    # For grid(-5,-3)+i+j*z in the diamond, |y| <= h < 3 implies |j| <= 5
    # from y = sqrt(3)*(2*j-3)/4. Then |x| <= h implies |i| <= 6.
    vertices = set()
    for i, j in product(range(-6, 7), repeat=2):
        w = grid(-5+4*i+2*j, -3+2*j)
        if in_diamond(w):
            vertices.add(w)
    occupied = {poly[k] for k in LEAVES}
    assert len(vertices) == 16 and len(occupied) == 12 and occupied <= vertices
    rest = vertices - occupied
    assert rest == {grid(u, v) for u, v in [(-5,-3), (5,3), (3,-3), (-3,3)]}
    for w in rest:
        winding = 0
        for a, b in sides:
            assert not on(a, b, w)
            # Horizontal ray toward +x; half-open vertical intervals.
            rise = int(sign(sub(b[2:], w[2:])) > 0) - int(sign(sub(a[2:], w[2:])) > 0)
            if rise * orientation(a, b, w) > 0:
                winding += rise
        assert winding == 0
    print("PASS: 16 lattice points in square, 12 boundary leaves, "
          "4 strictly outside polygon, none inside")


def check_gluing(poly, sides):
    # Each triple lists a directed edge, its reversed partner, and the
    # rotation taking the first tangent to the reverse of the second.
    local = [(0,9,3), (1,2,1), (3,8,2), (4,5,1), (6,7,1)]
    pairs = [(base+i, base+j, k) for base in BLOCKS for i, j, k in local]
    pairs.append((20, 41, 0))
    successor = {}
    for i, j, k in pairs:
        a, b = sides[i]
        c, d = sides[j]
        assert sub(c, d) == rotate(sub(b, a), k)
        successor[i] = ((j+1) % 42, k)
        successor[j] = ((i+1) % 42, -k)
    assert len(successor) == 42
    cycles = Counter()
    while successor:
        start = next(iter(successor))
        j, turns, count = start, 0, 0
        while j in successor:
            j, k = successor.pop(j)
            turns += k
            count += 1
        assert j == start
        if count == 1:
            assert start in LEAVES
            a, b, c = poly[start-1], poly[start], poly[(start+1) % 42]
            assert orientation(a, b, c) == -1
            assert rotate(sub(a, b), 1) == sub(c, b)
        else:
            assert count == 3 and turns % 6 == 0
        cycles[count] += 1
    assert cycles == {1: 12, 3: 10}
    print("PASS: 21 reversed side pairs, 12 leaves at 300 degrees, "
          "10 triples with identity rotation")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O or -OO to keep all checks active")
    points = polygon()
    edges = list(zip(points, points[1:] + points[:1]))
    check_polygon(points, edges)
    check_lattice(points, edges)
    check_gluing(points, edges)
