"""First transition. Exact arithmetic over Q(sqrt(3),sqrt(303))."""
from fractions import Fraction as R
from itertools import combinations


def require(ok):
    if not ok:
        raise ArithmeticError('limiting polygon check failed')


def sign(x):
    return (x > 0) - (x < 0)


class K:
    """a + b sqrt(3), a and b rational."""
    def __init__(self, a, b=0):
        self.a, self.b = R(a), R(b)

    def __add__(x, y):
        if isinstance(y, K):
            return K(x.a+y.a, x.b+y.b)
        return K(x.a+y, x.b)

    __radd__ = __add__

    def __neg__(x):
        return K(-x.a, -x.b)

    def __sub__(x, y):
        return x+(-y)

    def __rsub__(x, y):
        return -x+y

    def __mul__(x, y):
        if isinstance(y, K):
            return K(x.a*y.a+3*x.b*y.b, x.a*y.b+x.b*y.a)
        return K(x.a*y, x.b*y)

    __rmul__ = __mul__

    def __truediv__(x, y):
        if isinstance(y, K):
            return x*K(y.a, -y.b)/(y.a*y.a-3*y.b*y.b)
        return K(x.a/y, x.b/y)

    def sgn(x):
        if x.b == 0:
            return sign(x.a)
        if x.b < 0:
            return -(-x).sgn()
        return 1 if x.a >= 0 else sign(3*x.b*x.b-x.a*x.a)


A,B,C=K(1),K(0),K(-303)
require(A.sgn() > 0 and C.sgn() < 0)
b2 = -C/A, -B/A


class E:
    """a + c b with a, c in K, evaluated at the positive root."""
    def __init__(self, a, c=0):
        self.a = a if isinstance(a, K) else K(a)
        self.c = c if isinstance(c, K) else K(c)

    def __add__(x, y):
        if isinstance(y, E):
            return E(x.a+y.a, x.c+y.c)
        return E(x.a+y, x.c)

    __radd__ = __add__

    def __neg__(x):
        return E(-x.a, -x.c)

    def __sub__(x, y):
        return x+(-y)

    def __rsub__(x, y):
        return -x+y

    def __mul__(x, y):
        if isinstance(y, E):
            h = x.c*y.c
            return E(x.a*y.a+h*b2[0], x.a*y.c+x.c*y.a+h*b2[1])
        return E(x.a*y, x.c*y)

    __rmul__ = __mul__

    def __truediv__(x, y):
        if isinstance(y, E):
            v = E(y.a+y.c*b2[1], -y.c)
            d = v*y
            require(d.c.sgn() == 0)
            return (x*v)/d.a
        return E(x.a/y, x.c/y)

    def sgn(x):
        if x.c.sgn() == 0:
            return x.a.sgn()
        t = -x.a/x.c
        # For t>=0 the quadratic has sign(t-b).
        if t.sgn() < 0:
            return x.c.sgn()
        return -x.c.sgn()*((A*t+B)*t+C).sgn()


class Point:
    def __init__(self, x, y=0):
        self.x = x if isinstance(x, E) else E(x)
        self.y = y if isinstance(y, E) else E(y)

    def __add__(p, q):
        if isinstance(q, Point):
            return Point(p.x+q.x, p.y+q.y)
        return Point(p.x+q, p.y)

    __radd__ = __add__

    def __neg__(p):
        return Point(-p.x, -p.y)

    def __sub__(p, q):
        return p+(-q)

    def __rsub__(p, q):
        return -p+q

    def __mul__(p, q):
        if isinstance(q, Point):
            return Point(p.x*q.x-p.y*q.y, p.x*q.y+p.y*q.x)
        return Point(p.x*q, p.y*q)

    __rmul__ = __mul__

    def __truediv__(p, q):
        if isinstance(q, Point):
            return (p*Point(q.x, -q.y))/dot(q, q)
        return Point(p.x/q, p.y/q)

    def __eq__(p, q):
        return (p.x-q.x).sgn() == (p.y-q.y).sgn() == 0


def dot(p, q):
    return p.x*q.x+p.y*q.y


def det(p, q):
    return p.x*q.y-p.y*q.x


def orient(p, q, r):
    return det(q-p, r-p).sgn()


def rotate(p, k):
    for _ in range(k):
        p = p*z
    return p


root = E(K(0, 1))
b = E(0, 1)
z = Point(R(1, 2), root/2)
k = Point(R(1, 2), -5*root/3)

T=b/2-5*root
a=R(5,2)
r2=T*T+a*a
U=V=Point(0,-T)
F,G=U+a,a-V
P=Point(R(3,2),3*T-5*root)/(2*(1+z))
Q=-Point(R(3,2),3*T-5*root)/(2*(2-z))
O=F+(P-F)/(2-z)
require(Q==(1+z)*(O-k)+z*V-a)
D=G-F+5
L=Q-O+(1-z)
tau=(L.y-D.x)/(L.x+D.y)
w=Point(1,-tau)
width=(D*w).x
require(((L*w).y-width).sgn()==0)
require((tau-R('.711801461')).sgn()>0 and (tau-R('.711801462')).sgn()<0)
require((width*width-R('4.12354372518')**2*(1+tau*tau)).sgn()>0)
require((width*width-R('4.12354372519')**2*(1+tau*tau)).sgn()<0)
for v,lo,hi in [(D,R('.65'),tau),(L,tau,R('.84')),(Q-F,R('.84'),R('.945'))]:
    s1,s2=(v.x,v.y) if v==D else (v.y,-v.x)
    require(min(s1.sgn(),s2.sgn())>0)
    for t in [lo,hi]:
        h=s1+t*s2
        require((h*h*(1+tau*tau)-width*width*(1+t*t)).sgn()>=0)
xx=R(-61,100)
yy=(((O-1+z-(1-z)*(O-2))*w).y-xx*(z*w).y)/(z*w).x
X=Point(xx,yy)
Y=z*X+(1-z)*(O-2)
Z=2*O-2*(1-z)-Y
print('Early contacts, support and exact side: OK')
def lattice(i, j):
    return O-2+i+z*j


seams = [(20, 41, 0)]
leaves = set()


def branch(start, J, K, pts, v):
    n = len(pts)
    require(len(v)+1 == n)
    p = lattice(*pts[0])
    if n == 1:
        require(z*J+(1-z)*p == K)
        seams.append((start, start+1, 1))
        leaves.add(start+1)
        return [J, p, K]
    d = v[0]
    seams.extend([(start, start+4*n-3, n), (start+1, start+2, 1)])
    leaves.add(start+2)
    child = branch(start+3, z*d+(1-z)*p, K+rotate(d-J, n), pts[1:], v[1:])
    return [J, d, p]+child+[K]


def fifth(i, j):
    return Point(i, j)/5


p0 = branch(0, F-5, P, [(-2, 2), (-1, 2)], [fifth(-6, -5)])
p1 = branch(6, P, F, [(0, 0), (0, 1), (0, 2), (1, 2)],
            [X, Y+(Z-Y)*R(2, 5), fifth(4, -3)])
p2 = branch(21, G, Q, [(1, 3), (0, 3), (-1, 4), (-1, 3)],
            [fifth(8, 5), fifth(6, 2), fifth(3, 7)])
p3 = branch(35, Q, G-5, [(-3, 4), (-2, 3)], [fifth(-9, 5)])
points = p0+p1[1:]+p2+p3[1:]
require(len(points) == 42 and points[9] == Y and points[19] == Z)
edges = list(zip(points, points[1:]+points[:1]))


def frames():
    active = [set() for _ in range(5)]
    for j, p in enumerate(points):
        values = [r2-dot(p, p), ((p-F+5)*w).x, ((G-p)*w).x,
                  ((p-Y)*w).y, ((Q-p)*w).y]
        for at, val in zip(active, values):
            require(val.sgn() >= 0)
            if val.sgn() == 0:
                at.add(j)
    require(active == [{0, 6, 20, 21, 35, 41}, {0}, {21}, {9, 10, 18, 19}, {35}])
    print('All disk and square inequalities; active vertices:', active)


def simple():
    straight = []
    for i, (p, q) in enumerate(edges):
        require(dot(p-q, p-q).sgn() > 0)
        t = points[i-1]
        if not orient(t, p, q):
            require(dot(t-p, q-p).sgn() < 0)
            straight.append(i)
    require(not straight)
    for i, j in combinations(range(42), 2):
        if j-i in (1, 41):
            continue
        p, q = edges[i]
        u, v = edges[j]
        if orient(p, q, u)*orient(p, q, v) == 1:
            continue
        if orient(u, v, p)*orient(u, v, q) == 1:
            continue
        signs = [(a.x-c.x).sgn() for a in (p, q) for c in (u, v)]
        require(abs(sum(signs)) == 4)
    require((sum(det(p, q) for p, q in edges)-10*root).sgn() == 0)
    print('No straight angles, 819 disjoint pairs and area 5 sqrt(3): OK')


def check_lattice():
    # |O-2|<5/2, radius<3 give |i+jz|<5.5. Thus |i|, |j| <=6.
    require((dot(O-2, O-2)-R(25, 4)).sgn() < 0)
    count = 0
    for i in range(-6, 7):
        for j in range(-6, 7):
            r = lattice(i, j)
            if (dot(r, r)-r2).sgn() > 0:
                continue
            if any(points[t] == r for t in leaves):
                continue
            count += 1
            index = 0
            for p, q in edges:
                d = orient(p, q, r)
                require(d != 0 or dot(p-r, q-r).sgn() > 0)
                yp, yq = (p.y-r.y).sgn(), (q.y-r.y).sgn()
                if yp <= 0 < yq and d > 0:
                    index += 1
                elif yq <= 0 < yp and d < 0:
                    index -= 1
            require(index == 0)
    print('Other lattice points in the disk, all of winding zero:', count)


def check_seams():
    goto = {}
    for i, j, k0 in seams:
        p, q = edges[i]
        u, v = edges[j]
        require(rotate(q-p, k0) == u-v)
        goto[i] = (j+1) % 42, k0
        goto[j] = (i+1) % 42, -k0
    require(len(seams) == 21 and len(goto) == 42 and len(leaves) == 12)
    unseen = set(goto)
    while unseen:
        start = i = min(unseen)
        count = turns = 0
        while i in unseen:
            unseen.remove(i)
            count += 1
            i, k0 = goto[i]
            turns += k0
        require(i == start)
        if start in leaves:
            require(count == 1 and turns % 6 == 5)
            require(z*(points[i-1]-points[i]) == points[i+1]-points[i])
        else:
            require(count == 3 and turns % 6 == 0)
    print('21 matched edge pairs, 12 leaves, 10 regular triple cycles: OK')



if __name__=="__main__":
    frames();simple();check_lattice();check_seams()
