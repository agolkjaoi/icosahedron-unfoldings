"""Sharp lower bound in reverse 2+4 case. All signs tested exactly."""
from check_corner import (R,E,Point,require,dot,root,b,z,k,U,V,O,X,Y,a,r2,width)
zero=Point(0)
star=(O,X,U,V)
n2=1+b*b
def rows(data,t):
    o,x,u,v=data
    f,g=u+a,a-v
    p=(2-z)*o-(1-z)*f
    q=(1+z)*(o-k)+z*v-a
    y=z*x+(1-z)*(o-2)
    zz=2*o-2*(1-z)-y
    w=Point(1,-t)
    h=w/Point(1,-b)
    return [((g-p)*w).x,((q-f)*w).y,((q-y)*w).y,((q-zz)*w).y,
            dot(X,x*h),dot(Y,y*h),((g+a-u)*w).x]

# Gradient with variables in the order O_x, O_y, X_x, X_y, U_x, U_y, V_x, V_y.
def matrix(t):
    c=rows([zero]*4,t)
    def shift(j):
        d=[zero]*4
        d[j//2]=Point(1-j%2,j%2)
        return [v-w for v,w in zip(rows(d,t),c)]
    return [shift(j) for j in range(8)]
def solve(M):
    M=[list(row)+[E(int(i==4))] for i,row in enumerate(M)]
    for j in range(5):
        i=next(i for i in range(j,5) if M[i][j].sgn())
        M[j],M[i]=M[i],M[j]
        M[j]=[p/M[j][j] for p in M[j]]
        for i in range(5):
            if i!=j:
                M[i]=[p-M[i][j]*q for p,q in zip(M[i],M[j])]
    return [r[-1] for r in M]
def linear(p,q):
    return sum((x*y for x,y in zip(p,q)),E(0))
def combine(l,m,c):
    return [x*c+y*(1-c) for x,y in zip(l,m)]
m0=matrix(0)
m1=matrix(1)
ms=matrix(b)
l=[(root-1)/2,E(0),(3-root)/4,(3-root)/4,E(0),E(0),E(0)]
sub=[0,1,3,4,5]
d=solve([[r[i] for i in sub] for r in ms[:4]]+[[E(int(i<4)) for i in sub]])
l2=[d[sub.index(i)] if i in sub else E(0) for i in range(7)]
l3=[E(0)]*6+[E(1)]
for p in [l,l2]:
    require(all(v.sgn()>=0 for v in p))
    require((sum(p[:4])-1).sgn()==0)
    require(all(linear(p,q).sgn()==0 for q in m0[:4]+m1[:4]))
    require((linear(p,rows(star,b))-r2*(p[4]+p[5])-width).sgn()==0)
for j,(v,y) in enumerate(zip(d,['.06623723','.09436418','.83939859','.40719762','.04463500'])):
    require((R(1,10**7)**2-(v-R(y))*(v-R(y))).sgn()>0)
def check(p,lo,hi,limits):
    c=(p[4]+p[5])*r2
    A=linear(p,rows(star,0))
    B=linear(p,rows(star,1))-A
    require(A.sgn()>0 and B.sgn()>0)
    for t,target in zip([lo,hi],limits):
        h=[linear(p,y)*(1-t)+linear(p,z1)*t for y,z1 in zip(m0,m1)]
        for i in [4,6]:
            for s in [-1,1]:
                require((h[i+1]+s*h[i]/25-R('0.1')).sgn()>0)
        if t is b:
            require((A+t*B-c-width).sgn()==0)
        else:
            # Compare (A+Bt)/sqrt(1+t*t) - c/sqrt(1+b*b) > target.
            v=R(target)
            g=(A+B*t)*(A+B*t)/(1+t*t)-v*v-c*c/n2
            require(g.sgn()>0 and (g*g-4*v*v*c*c/n2).sgn()>0)
check(combine(l,l3,R(3,4)),R('.65'),R('.735'),['4.117','4.100'])
check(l,R('.735'),b,['4.086',None])
check(combine(l,l2,R(1,2)),b,R('.945'),[None,'4.110'])
print('PASS support inequalities on three closed angle intervals')
