"""Parametric one-sheet construction for the (2,2) central type.
Run alongside check_icosa_net.py. Pure Python, exact integer/rational comparisons.
Planar pairs (a,b) denote (a/4,sqrt(3)*b/4). Parameter l=4*T/sqrt(3)
is in [0,2/9]. The original two adjacent faces form a rhombus.
"""
from fractions import Fraction as F
from itertools import combinations
import check_icosa_net as base

def check(ok):
    if not ok:
        raise ValueError('left family check failed')

def diff(a,b):
    return (a[0]-b[0],a[1]-b[1])

def neg(a):
    return (-a[0],-a[1])

def det(a,b):
    return a[0]*b[1]-a[1]*b[0]

def ori(a,b,c):
    return det(diff(b,a),diff(c,a))

def edges(P):
    return list(zip(P,P[1:]+P[:1]))

def area2(P):
    return sum(det(a,b) for a,b in edges(P))

def rot_back(a):  # clockwise 60 degrees
    x,y=a
    return (F(x+3*y,2),F(y-x,2))

def sq(a):
    return a[0]**2+3*a[1]**2

u,v=(3,-1),(1,1)  # vertex 11 and 8 respectively
O=(0,0)
L=F(2,9)

def patch(l):
    X=(0,-l)
    quad=[u,X,neg(X),v]
    triangle=[u,X,neg(v)]
    return [quad, triangle, list(map(neg,quad)),list(map(neg,triangle))]

def place(i,p):
    if i>=2:
        return neg(place(i-2,neg(p)))
    if i==0:
        return diff(p,(10,0))
    return diff(neg(rot_back(p)),(5,5))  # +120 degrees and translation

def main():
    # The following reuses the disk certificate for the unchanged faces.
    all_faces=base.make_net()
    base.verify(all_faces)
    faces=[[(k,rot_back((a,b))) for k,a,b in tri] for tri in all_faces
           if not any(k==12 for k,a,b in tri)]
    check(len(faces)==18)
    links={}
    for n,tri in enumerate(faces):
        for e in combinations(tri,2):
            links.setdefault(tuple(sorted(e)),[]).append(n)
        for k,p in tri:
            a,b=p
            # a30 projection times 8/sqrt(3), b30 projection times 8
            check(abs(a+b)<=8 and abs(-a+3*b)<=16 and sq(p)<100)
    connected={0}
    for _ in faces:
        for ns in links.values():
            if set(ns)&connected:
                connected.update(ns)
    check(len(connected)==18)
    for i,(x,y) in enumerate([(11,8),(11,7),(3,7),(3,8)]):
        P=patch(0)[i]
        e=tuple(sorted(((x,place(i,P[0])),(y,place(i,P[-1])))))
        check(len(links[e])==1)
    print("Unmoved 18 faces connected, all four base edges match, support bounds hold.")

    # All vertices of the physical partition lie on fixed vertices or
    # on the y-axis; thus every oriented triple below is affine in l.
    # Interior disjointness has one separating line per pair of pieces.
    source=[[u,v,neg(u),neg(v)][i] for i in range(4)]
    for i,j in combinations(range(4),2):
        def separates(k,m,side):
            for l in (0,L):
                P,Q=patch(l)[i],patch(l)[j]
                a,b=(P+Q)[k],(P+Q)[m]
                if any(side*ori(a,b,x)<0 for x in P):return False
                if any(side*ori(a,b,x)>0 for x in Q):return False
            # The two endpoints cannot coincide at positive l: every
            # moving point is (0,+/-l), all fixed vertices have x!=0.
            return a!=b
        n=len(patch(0)[i]+patch(0)[j])
        check(any(separates(k,m,side) for k,m in combinations(range(n),2)
                  for side in (-1,1)))
    for l in (0,L):
        P=patch(l)
        for i,W in enumerate(P):
            sign=(-1,1,-1,1)[i]
            check(sign*area2(W)>0)
            for a,b in edges(W):
                check(all(sign*ori(a,b,c)>=0 for c in W))
            for a,b in edges(source):
                check(all(ori(a,b,c)>=0 for c in W))
        check(sum(abs(area2(W)) for W in P)==area2(source)==16)
        for i,W in enumerate(P):
            for p in W:
                a,b=place(i,p)
                # Outside the supporting strip, in two separated
                # patches on each side. All these inequalities are affine.
                s=1 if i<2 else -1
                check(s*(a+b)<=-8)
                check(s*a<=-7 if i%2==0 else s*a>=-5)
                if p[0]==0:
                    if i%2==0:
                        check(a*a+3*b*b==100+3*l*l)
                    else:
                        check(a*a+3*b*b==100-30*l+3*l*l)
        # At l=0 the four attachments are ordinary triangles sharing
        # no interiors. In particular they are in disjoint outside boxes.
    print("Rhombus partition, containment, matching and nonoverlap hold for all 0<=l<=2/9.")

    # α = θ−π/6, tan α = 3T/(5−sqrt(3)T), 0≤T≤sqrt(3)/18.
    # Bracket sqrt(3) by two rationals and bound projections uniformly.
    lo,hi=F(1732,1000),F(1733,1000)
    check(lo**2<3<hi**2)
    q=F(6,100)
    check(3*(hi/18)/(5-F(1,6))<q)
    check((1+q*q)*F(998,1000)**2<1)
    check((5-F(1,6))/3>F(8,5))
    check(F(5,2)*lo/2*F(998,1000)-F(45,100)*q>F(213,100))
    check(2+hi*q<F(2105,1000))
    check(F(5,2)*(F(1,2)+hi*q/2)+hi/18<F(8,5))
    print("At the support crossing P>2.13; old projections <2.105; new transverse projections <1.6.")

if __name__=='__main__':
    main()
