"""Both continuous families of optimal icosahedron nets for the upper interval.

No dependencies or floating point. Let e be the tilt variable and E its
maximum. All polynomials belong to Q[sqrt(3)][e]. To certify f>=0 on [0,E],
check coefficients of (1+u)^deg(f) f(E*u/(1+u)) are nonnegative; for strict
inequalities both endpoint coefficients must also be positive.
"""

from fractions import Fraction as Q
from itertools import combinations
from math import comb
from functools import lru_cache


def require(ok):
    if not ok:
        raise ArithmeticError('right branch check failed')


def pair_sign(a,b):
    # a+b sqrt(3), a and b rational
    if not b:
        return (a>0)-(a<0)
    if b<0:
        return -pair_sign(-a,-b)
    return 1 if a>=0 or 3*b*b>a*a else -1


class Poly(tuple):
    """Coefficients (a,b) denote a+b*sqrt(3), lowest degree first."""
    def __new__(cls,c):
        c=list(c)
        while c and c[-1]==(0,0):
            c.pop()
        return tuple.__new__(cls,c)

    def __neg__(p):
        return Poly((-a,-b) for a,b in p)

    def __add__(p,q):
        if not isinstance(q, Poly): q=const(q)
        if len(q)>len(p):
            return q+p
        return Poly([(a+c,b+d) for (a,b),(c,d) in zip(p,q)] + list(p[len(q):]))

    __radd__=__add__

    def __sub__(p,q):
        return p+(-q)

    def __rsub__(p,q):
        return (-p)+q

    def __mul__(p,q):
        if not isinstance(q,Poly):
            return Poly((q*a,q*b) for a,b in p)
        vals=[(0,0)]*(len(p)+len(q)-1)
        for i,(a,b) in enumerate(p):
            for j,(c,d) in enumerate(q):
                r,s=vals[i+j]
                vals[i+j]=r+a*c+3*b*d,s+a*d+b*c
        return Poly(vals)

    __rmul__=__mul__

    def __truediv__(p,n):
        return p*Q(1,n)

    def at(p,x):
        val=Poly([])
        for ab in p[::-1]:
            val=val*x+Poly([ab])
        return val

    def derivative(p):
        return Poly((j*a,j*b) for j,(a,b) in enumerate(p) if j)


def const(a,b=0):
    return Poly([(a,b)])


root=const(0,1)
e=Poly([(0,0),(1,0)])
a=const(Q(5,2))
H=3*root/2
D=H-a
E=2*D*D
T0=root/18
require((H+a)*E==D)


@lru_cache(None)
def power(j):
    return E*power(j-1) if j else const(1)


@lru_cache(None)
def witness(f):
    if not f:
        return (0,)
    l=len(f)-1
    k=[power(i)*const(*ab) for i,ab in enumerate(f)]
    out=[]
    for i in range(l+1):
        z=sum((k[j]*comb(l-j,i-j) for j in range(i+1)),const(0))
        out.append(pair_sign(*z[0]) if z else 0)
    return tuple(out)


def nn(f):
    return min(witness(f))>=0


def pos(f):
    w=witness(f)
    return min(w)>=0 and w[0]>0 and w[-1]>0


def sign(f):
    return int(pos(f))-int(pos(-f))


def add(p,q):
    return p[0]+q[0],p[1]+q[1]


def mul(p,c):
    return p[0]*c,p[1]*c


def sub(p,q):
    return p[0]-q[0],p[1]-q[1]


def rotate(p,k=1):
    for _ in range(k):
        x,y=p
        p=(x-root*y)/2,(y+root*x)/2
    return p


def turn(p,v):
    return add(p,rotate(sub(v,p)))


def cross(p,q):
    return p[0]*q[1]-p[1]*q[0]


def dot(p,q):
    return p[0]*q[0]+p[1]*q[1]


def orient(p,q,r):
    return sign(cross(sub(q,p),sub(r,p)))


def branch(J,K,s,U,leaves):
    p,q,r=leaves
    X=add(J,mul(sub(K,J),s))
    Y=turn(p,X)
    V=turn(q,U)
    W=turn(r,V)
    Z=sub(add(J,K),X)
    require(Z==turn(r,turn(q,Y)))
    return [J,X,p,Y,U,q,V,r,W,Z,K]


def clear(p,q,u,v):
    # Strict separation by coordinate boxes or by the line through an edge.
    for j in (0,1):
        if abs(sum(sign(b[j]-a[j]) for a in (p,q) for b in (u,v)))==4:
            return True
    return (orient(p,q,u)*orient(p,q,v)==1 or
            orient(u,v,p)*orient(u,v,q)==1)


def no_contact(p,q,r):
    return (orient(p,q,r)!=0 or pos(dot(sub(p,r),sub(q,r))))


def winding_start(edges,r):
    # No edge can meet r at any parameter. Count at e=0.
    def val(z):
        return z.at(const(0))
    k=0
    for p,q in edges:
        require(no_contact(p,q,r))
        yp=sign(val(p[1]-r[1]))
        yq=sign(val(q[1]-r[1]))
        d=sign(val(cross(sub(q,p),sub(r,p))))
        if yp<=0<yq and d>0: k+=1
        if yq<=0<yp and d<0: k-=1
    return k


def check_family(index):
    # t=T/L, x=X/L, all planar coordinates scaled by positive L.
    n2=1+e*e
    if index==1:
        L=H-a*e
        T=H*T0-a*a*e
    else:
        L=2*n2
        T=D*(1+e)+2*a*e*e
    X=e*(a*L-T)
    radius2=X*X+(H*L-T)*(H*L-T)
    bound=a*L+T-e*X  # S*n*L/sqrt(2)
    require(pos(L) and pos(T) and nn(X) and pos(bound))
    require(nn(T-9*L/200) and nn(L/10-T) and nn(L/20-X))
    require(nn((a+H)*(a+H)*L*L-4*radius2) and nn(radius2-a*a*L*L))
    dr=radius2.derivative()*L-2*radius2*L.derivative()
    dq=bound.derivative()*n2*L-bound*(e*L+n2*L.derivative())
    if index==1:
        require(pos(dr) and pos(-dq))
        require(radius2==(a*L+X)*(a*L+X)+T*T)
        require(T.at(const(0))==T0*L.at(const(0)))
    else:
        require(pos(-dr) and nn(dq))
        require(2*bound==(a+H+D*e)*L)
        require(4*n2*radius2==((a+H)*(a+H)-e+5*D*D*e*e)*L*L)
        require(4*n2*n2*dr==(e*e+(104-90*root)*e-1)*L*L*L)
        require(pos(4*n2*n2+e*e+(104-90*root)*e-1))
        require(T.at(const(0))==D*L.at(const(0))/2)
    require(not (2*bound*bound-13*n2*L*L).at(E))

    def grid(i,j):
        return L*i/4,L*root*j/4
    A,B,C=(X-a*L,-T),(-X,T-H*L),(X+a*L,-T)
    l=branch(A,B,Q(1,5),grid(-5,-2),[grid(-7,-1),grid(-3,-1),grid(-1,-3)])
    r=branch(B,C,Q(3,20),grid(2,Q(-5,2)),[grid(1,-5),grid(1,-1),grid(5,-1)])
    half=l+r[1:]
    P=half+[mul(p,-1) for p in half]
    edges=list(zip(P,P[1:]+P[:1]))
    for p in P:
        require(nn(radius2-dot(p,p)))
        for u in ((1+e,1-e),(e-1,1+e)):
            require(nn(bound-dot(u,p)) and nn(bound+dot(u,p)))
    require(dot(B,B)==radius2)
    require(dot((-1-e,e-1),A)==bound)
    require(dot((e-1,1+e),C)==-bound)
    require(sum(cross(p,q) for p,q in edges)==10*root*L*L)
    for i in range(42):
        require(orient(P[i-1],P[i],P[(i+1)%42])!=0)
    for i,j in combinations(range(42),2):
        if j-i not in (1,41):
            if not clear(*edges[i],*edges[j]):
                raise ArithmeticError(('separation',index,i,j))
    print('Family',index,': monotonicity, frames, area, 819 disjoint nonadjacent pairs: OK')

    seams=[(20,41,0)]
    leaves=set()
    for i in (0,10,21,31):
        for j,k,t in ((0,9,3),(1,2,1),(3,8,2),(4,5,1),(6,7,1)):
            seams.append((i+j,i+k,t))
        leaves.update([i+2,i+5,i+7])
    goto={}
    for i,j,k in seams:
        p,q=edges[i]
        u,v=edges[j]
        require(rotate(sub(q,p),k)==sub(u,v))
        goto[i]=(j+1)%42,k
        goto[j]=(i+1)%42,-k
    require(len(goto)==42)
    unseen=set(goto)
    while unseen:
        start=w=min(unseen)
        count=turns=0
        while w in unseen:
            unseen.remove(w)
            count+=1
            w,k=goto[w]
            turns+=k
        require(w==start)
        if start in leaves:
            require(count==1 and turns%6==5 and turn(P[w],P[w-1])==P[w+1])
        else:
            require(count==3 and turns%6==0)
    # Radius R* < 2.55 and lattice shift norm < 2 give |i+j*z| < 5.
    # 4 |i+j*z|^2 >= 3 max(i^2,j^2), so checking +/-6 suffices.
    lattice={grid(-5+4*i+2*j,-3+2*j) for i in range(-6,7) for j in range(-6,7)}
    candidates={p for p in lattice if nn((a+H)*(a+H)*L*L-4*dot(p,p))}
    require(all(pos(4*dot(p,p)-(a+H)*(a+H)*L*L) for p in lattice-candidates))
    leaf_points={P[i] for i in leaves}
    require(len(leaf_points)==12 and leaf_points<=candidates)
    for p in candidates-leaf_points:
        require(winding_start(edges,p)==0)
    print('Family',index,': 21 matched pairs; 12 leaves; 10 triple cycles; other lattice points excluded:',len(candidates-leaf_points))
    return T.at(E),L.at(E)


if __name__=='__main__':
    t1,l1=check_family(1)
    t2,l2=check_family(2)
    require(t1*l2==t2*l1)
    print('Both endpoints at switch agree; square side sqrt(13).')
