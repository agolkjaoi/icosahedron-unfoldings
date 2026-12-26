"""Matching and area for arbitrary O, X, U, V in the four-branch polygon.
All coordinates are real affine forms in eight real parameters, so it is
enough to check the identities of degree <= 2 on the grid |alpha|_1<=2.
"""
from itertools import combinations_with_replacement
import check_corner as c
from check_corner import (R, require, z, k, a, Point, det, rotate, root,
                          branch, fifth, seams)


def test(o, x, u, v):
    old = c.O
    c.O = o
    try:
        y = z*x+(1-z)*(o-2)
        t = 2*o-2*(1-z)-y
        f, g = u+a, a-v
        p = (2-z)*o-(1-z)*f
        q = (1+z)*(o-k)+z*v-a
        a0 = branch(0, f-5, p, [(-2, 2), (-1, 2)], [fifth(-6, -5)])
        a1 = branch(6, p, f, [(0, 0), (0, 1), (0, 2), (1, 2)],
                    [x, y+(t-y)*R(2, 5), fifth(4, -3)])
        a2 = branch(21, g, q, [(1, 3), (0, 3), (-1, 4), (-1, 3)],
                    [fifth(8, 5), fifth(6, 2), fifth(3, 7)])
        a3 = branch(35, q, g-5, [(-3, 4), (-2, 3)], [fifth(-9, 5)])
        poly = a0+a1[1:]+a2+a3[1:]
        require(poly[19] == t and poly[7] == x and poly[9] == y)
        pairs = list(zip(poly, poly[1:]+poly[:1]))
        for i, j, k0 in seams[:21]:
            p0, q0 = pairs[i]
            u0, v0 = pairs[j]
            require(rotate(q0-p0, k0) == u0-v0)
        require((sum(det(p, q) for p, q in pairs)-10*root).sgn() == 0)
    finally:
        c.O = old
        del seams[21:]


if __name__ == '__main__':
    tests = 0
    for i, j in combinations_with_replacement(range(9), 2):
        alpha = [int(i == t)+int(j == t) for t in range(8)]
        test(*(Point(*alpha[m:m+2]) for m in (0, 2, 4, 6)))
        tests += 1
    require(tests == 45)
    print('Matching and area for eight free parameters: 45 exact checks passed.')


def formulas(h, t):
    # P = |X'|^2-(a^2+h^2)(1+t^2), L the unnormalized side.
    w = Point(1, -t)
    v = Point(0, -h)*w
    f, g = v+w*a, w*a-v
    y = Point(-f.x, f.y)
    o0 = Point(0, (f+(1-z)*w).y)
    p0 = (2-z)*o0-(1-z)*f
    q0 = (1+z)*(o0-k*w)+z*v-w*a
    o = o0+((g-p0).x-(q0-f).y)/((3+root)/2)
    x = (y-(1-z)*(o-2*w))*(1-z)
    p = (2-z)*o-(1-z)*f
    return c.dot(x, x)-(a*a+h*h)*(1+t*t), (g-p).x


def derivative():
    # Central differences are exact here; degree at most 2 in each variable.
    t = c.b
    h = root/18
    poly, L = formulas(h, t)
    require(poly.sgn() == 0 and (L-c.width).sgn() == 0)
    ph, lh = [(x-y)/2 for x, y in zip(formulas(h+1, t), formulas(h-1, t))]
    pb, lb = [(x-y)/2 for x, y in zip(formulas(h, t+1), formulas(h, t-1))]
    require(pb.sgn() > 0)
    rate = -ph/pb
    # d h/d r at r0 equals 26.
    d = 26*((lh+rate*lb)/L-t*rate/(1+t*t))
    require(d.sgn() < 0)
    require((d*R('4.0851713670458')+R('19.048')).sgn() > 0)
    require((d*R('4.0851713670457')+R('19.047')).sgn() < 0)
    print('Left extension slope strictly between -19.048 and -19.047.')


if __name__ == '__main__':
    derivative()
