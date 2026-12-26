"""Check sections M1 and M2 of the unfolding supplement. Python 3 standard library.

Signs and identities use Q(sqrt(3),sqrt(15961)).  Normalized lengths have an
extra square root and are compared by squaring positive quantities.  Displayed
decimals are truncated, using integer bisection.  No floating point is used.
"""
from fractions import Fraction as F


def check(ok):
    if not ok:
        raise ArithmeticError('M1/M2 certificate failed')


def sign(x):
    return (x > 0) - (x < 0)


def quadratic(base, n):
    """Build x+y*sqrt(n) over base, with the positive real square root."""
    class Q:
        def __init__(self, x=0, y=0):
            if isinstance(x, Q):
                self.x, self.y = x.x, x.y
            else:
                self.x, self.y = base(x), base(y)

        def __add__(self, other):
            b = Q(other)
            return Q(self.x+b.x, self.y+b.y)

        __radd__ = __add__

        def __neg__(self):
            return Q(-self.x, -self.y)

        def __sub__(self, other):
            return self + (-Q(other))

        def __rsub__(self, other):
            return -self + other

        def __mul__(self, other):
            b = Q(other)
            return Q(self.x*b.x+n*self.y*b.y, self.x*b.y+self.y*b.x)

        __rmul__ = __mul__

        def inverse(self):
            v = self.x*self.x-n*self.y*self.y
            check(v != 0)
            return Q(self.x/v, -self.y/v)

        def __truediv__(self, other):
            return self * Q(other).inverse()

        def __rtruediv__(self, other):
            return self.inverse() * other

        def sgn(self):
            sx, sy = sign(self.x), sign(self.y)
            if sy == 0 or sx == sy:
                return sx
            if sx == 0:
                return sy
            return sx * sign(self.x*self.x - n*self.y*self.y)

        def __eq__(self, other):
            b = Q(other)
            return self.x == b.x and self.y == b.y

        def __lt__(self, other): return (self-other).sgn() < 0
        def __gt__(self, other): return (self-other).sgn() > 0
        def __le__(self, other): return (self-other).sgn() <= 0
        def __ge__(self, other): return (self-other).sgn() >= 0
    return Q


Q3 = quadratic(F, 3)
K = quadratic(Q3, 15961)
u = K(Q3(0, 1))
a, h, r = K('2.5'), u/18, 13/(3*u)
M, w = 19*u/6, r-a


def sq(x):
    return x*x


def show_root(x, digits=12):
    """Decimal truncation of sqrt(x) for 0<=x<10."""
    unit = 10**digits
    lo, hi = 0, 10*unit
    check(0 <= x < 100)
    while hi - lo > 1:
        mid = (hi+lo)//2
        if sq(F(mid, unit)) <= x:
            lo = mid
        else:
            hi = mid
    return str(lo//unit)+'.'+str(lo%unit).zfill(digits)


def mul(p, q):
    x, y = p
    z, t = q
    return (x*z-y*t, x*t+y*z)


def add(*points):
    return tuple(map(sum, zip(*points)))


def scale(t, p):
    return p[0]*t, p[1]*t


def units(n):
    return [tuple(K(int(i == j)) for j in range(n)) for i in range(-1, n)]


def m2(p, q, x, y, al, ga, t):
    return p-q/u-x+al/u-y+t, M-q-p/u-al-x/u-ga


def m1():
    check(sq(r) == sq(a)+sq(h))
    check(0 < w < F('.002') and 2*h/5 < F('.04'))
    area = F(3,10)*(10+F(10,3)+2)
    cap = (u+F(3,2))*(r+h)/u
    check(area == F('4.6') and cap < 5)
    check([i for i in range(18,21) if area <= F(i,4) <= cap] == [19])
    z = K('.5'), u/2
    beta = add((1, 0), z)
    z2 = mul(z, z)
    check(sq(beta[0])+sq(beta[1]) == 3)
    # The affine expression for K on the allowed lattice, checked on a basis.
    for e0,e1,f0,f1 in units(4):
        e = add((e0, 0), scale(e1, z))
        f = add((f0, 0), scale(f1, z))
        shift = scale(a, add((F(9,2), 0), scale(-1, beta)))
        re, im = add(shift, mul(beta, e), scale(F(3,2), f))
        check(4*im/u == -5+2*e0+4*e1+3*f1)
        check(2*re/3 == 5+e0+f0+f1/2)
    check((-19+5) % 2 == 0)  # forces f1 even, hence t is integral
    # Substitute M2 back into the complex definition of K.
    for p,q,x,y,al,ga,t in units(7):
        l, m = m2(p,q,x,y,al,ga,t)
        b1 = add((-p, -q), scale(-1, mul(z2, (x, -al))))
        b2 = add((l, -m), (y, -ga))
        val = add(scale(F(2,3), mul(beta,b1)), b2)
        check(val == (t, -M))
        # (l,m) - (p-q/u, -q-p/u) is the vector bounded by (1+2/u)r.
        check((l-p+q/u, m+q+p/u) == (t+al/u-x-y, M-al-x/u-ga))
    check(1+1/sq(u) == 4/sq(u))
    # Both components are positive in the t>=1 relaxation.  The derivative
    # of the squared norm has positive slope and is negative even at al=h.
    A, B = 1+h/u-2*w, M-2*h-w/u
    check(1-h/u-2*w > 0 and B > 0 and A/u-B < 0)
    lhs, rhs = sq(A)+sq(B), sq((1+2/u)*r)
    check(lhs > sq(F('5.394')) and rhs < sq(F('5.391')))
    print('M1 exclusion: '+show_root(lhs)+' > '+show_root(rhs))


def reference():
    v1, v2 = -h/u, M-2*h
    D = sq(v1)+sq(v2)
    b = (D+sq(r)/3)/(2*D)
    rad = u*K(0,1)/2269
    check(D == F(2269,81) and b == F(1219,2269))
    check(rad > 0 and sq(rad) == 4*sq(r)/(3*D)-sq(b))
    expected = [
        ('.82367568', '2.36237542', '-.48468685', '2.45445267'),
        ('1.16666667', '2.11695099', '0', '2.50185117'),
        ('1.59390916', '1.92839644', '.53610451', '2.44373714')]
    rows = []
    for i in range(3):
        if i == 1:
            X, Y = v1, v2-r
        else:
            e = 1-i
            X, Y = b*v1-e*rad*v2, b*v2+e*rad*v1
        p, q = 3*(X+Y/u)/4, 3*(Y-X/u)/4
        l, m = m2(p,q,0,0,h,h,0)
        check(X == p-q/u and Y == q+p/u)
        check(sq(l)+sq(m) == sq(r) and m > 0)
        if i == 1:
            check(l == 0 and m == r)
        else:
            check(sq(p)+sq(q) == sq(r))
        data = p,q,l,m
        for x,y in zip(data,expected[i]):
            check(-F('1e-8') < x-F(y) < F('1e-8'))
        rows.append(data)
    check(rows[0][0] < rows[2][0])
    p,q,l,m = rows[2]
    xi = (a+l)/(m-h)
    check(F('1.29332859') < xi < F('1.29332860'))
    norm = p+a+(q+h)*xi
    check(norm == p-l+(q+m)*xi and norm > 0)
    target = sq(norm)/(1+sq(xi))
    check(sq(F('4.105853638')) < target < sq(F('4.105853639')))
    print('M1 comparison rows: exact, all 12 rounding errors < 1e-8')
    print('xi* = '+show_root(sq(xi))+', L23 = '+show_root(target))
    return rows, xi, target

def check_row(i, data, lo, hi, targets, L2):
    p0,q0,l0,m0 = data
    j = l0/m0
    A, B = 1/u-j, 1+j/u
    middle = i in (1,2)
    if i >= 2:
        check(F('.2193') < j < F('.2194'))
    if middle:
        check(B*(q0+h)-u*A*(q0+m0) < 0)
        check(B-u*A == 4*j/u and j >= 0)
    else:
        check(sq(p0)+sq(q0) == sq(r))
    check(0 < lo < hi)

    def evaluate(t):
        f,g = [(K(1),K(0)), (A+t*B,u*(B-t*A)), (A+t*B,u*(B-t*A)),
               (K(0),K(1))][i]
        X, Y = f-t*g/u, t*f+g/u
        if middle:
            d,e = 1+sq(t),K(0)
        else:
            den = A*q0-B*p0
            d,e = (X*q0-Y*p0)/den, r*(B*X-A*Y)/den
        check(X == d*A-e*p0/r and Y == d*B-e*q0/r)
        coeffs = (g-d*j, g*(1/u+t)+d*(1-j/u), d-(f-g)*t,
                  g*(1-t/u)-d*(j+1/u), g-f-d*j)
        U0 = p0+a+(q0+h)*t
        V0 = p0-l0+(q0+m0)*t
        # Subtract the stated RHS and check the two exact tangent residuals.
        # This is affine in (p,q,x,y,H,G,s), where s=-t_lattice.
        for p,q,x,y,H,G,s in units(7):
            l,m = m2(p,q,x,y,h-H,h-G,-s)
            dm = m-m0+j*(l-l0)
            dp = (p0*(p-p0)+q0*(q-q0))/r
            U = p+a-y+(q+h-G)*t
            V = p-l+(q+m)*t
            rhs = sum(c*v for c,v in zip(coeffs,(s,H,G,x,y)))
            check(f*(U-U0)+g*(V-V0) == rhs-d*dm-e*dp)
        return (f,g,d,e)+coeffs, f*U0+g*V0

    # Each entry is polynomial of degree <=2 in xi.  Check the complete
    # interval using Bernstein coefficients at degree 2. Three evaluations
    # also certify the algebraic identities above on the whole interval.
    mid = (lo+hi)/2
    (c0,N0),(cm,Nm),(c1,N1) = [evaluate(t) for t in [lo,mid,hi]]
    cmid = [2*m-(x+y)/2 for x,m,y in zip(c0,cm,c1)]
    for c in [c0,cmid,c1]:
        check(min(c[:4]) >= 0 and c[0]+c[1] > 0)
        check(min(c[4:7]) >= F('.2'))
        check(min(c[7:]) > -3 and max(c[7:]) < 3)
    check(F('.2') > 3*F('.04'))
    # Concavity of N - L23*(f+g)*sqrt(1+xi^2) follows since N has
    # nonpositive quadratic term, and f+g is positive affine nondecreasing.
    check(N0+N1 <= 2*Nm)
    check(c1[0]+c1[1] >= c0[0]+c0[1])
    check(c0[0]+c0[1]+c1[0]+c1[1] == 2*(cm[0]+cm[1]))
    answers = []
    for t,c,N,target in zip((lo,hi),(c0,c1),(N0,N1),targets):
        check(N > 0)
        val = sq(N)/((1+sq(t))*sq(c[0]+c[1]))
        if target is None:
            check(val == L2)
        else:
            check(val > sq(F(target)) > L2)
        answers.append(show_root(val))
    print('M2 row '+str(i+1)+': '+'  '.join(answers))


def main():
    m1()
    rows, xi, target = reference()
    cap = F('4.106')
    check(target < sq(cap))
    check(sq(cap)*(1+sq(F('.65'))) < 25)
    check(sq(cap)*(1+sq(F('1.5'))) < 25*sq(F('1.5')))
    ends = [K('.65'), K('.9'), K('1.1'), xi, K('1.5')]
    bounds = [('4.126','4.115'), ('4.116','4.130'),
              ('4.116',None),(None,'4.224')]
    for i in range(4):
        check_row(i,rows[min(i,2)],ends[i],ends[i+1],bounds[i],target)
    print('PASS: M1/M2 constants, affine identities, tangency, signs, concavity and endpoints.')


if __name__ == '__main__':
    main()
