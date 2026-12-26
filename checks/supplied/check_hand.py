"""Cross-checks for the elementary proof; no floating point. Python 3.10+.
Pairs a,b stand for a+b*omega, omega^2+omega+1=0.
A diagnostic independent of the main proof, not a mechanical formalization.
"""
from itertools import product, combinations
from collections import Counter

def ok(test):
    if not test: raise ArithmeticError('identity failed')

O=(0,0)
I=(1,0)
omega=(0,1)
z=(1,1)
theta=(1,2)
lam=(2,1)
def scale(k,x):return tuple(k*i for i in x)
def add(*xs):return tuple(map(sum,zip(*xs)))
def sub(x,y):return add(x,scale(-1,y))
def conj(x):return (x[0]-x[1],-x[1])
def mul(x,y):
    a,b=x;c,d=y
    return (a*c-b*d,a*d+b*c-b*d)
def dot(x,y):return add(*(mul(conj(a),b) for a,b in zip(x,y)))
def N(x):return mul(x,conj(x))[0]
def red(x):return sum(x)%3
def small(n):
    return [(a,b) for a,b in product(range(-5,6),repeat=2) if N((a,b))<=n]
mu=(I,omega,conj(omega))
units=[t for t in small(1) if N(t)==1]
def associate(x):return min(mul(x,t) for t in units)
def divtheta(x):
    a,b=mul(x,conj(theta))
    ok(a%3==b%3==0)
    return a//3,b//3

def fans():
    S=[O]+units
    k=0
    for parts in product(S,repeat=4):
        seq=(I,)+parts
        if not all(N(sub(x,y))<=1 and N(sub(mul(conj(z),x),y))<=1
                   for x,y in combinations(seq,2)):continue
        k+=1
        det=[x[0]*y[1]-x[1]*y[0] for x,y in zip(seq,seq[1:]+(conj(z),))]
        ok(all(d in (0,-1) for d in det) and sum(det)>=-1)
    ok(k>0)
    print('Allowed normalized fans:',k)
    faces=[]
    for i in range(5):
        j=(i+1)%5
        faces.extend(map(frozenset,[(10,i,j),(j,i,i+5),(i+5,j+5,j),(11,j+5,i+5)]))
    for f in faces:
        opp=set().union(*(g-f for g in faces if len(f&g)==2))
        ok(len(opp)==3 and all(len(g&opp)<=1 for g in faces))
    print('All 20 faces have pairwise nonadjacent opposite vertices.')

T=[(0,1,-1,1),(1,0,-1,-1),(1,-1,0,1),(1,1,1,0)]
def bases():
    for i,t in enumerate(T):
        ok(t[i]==0 and all(sum(a*b for a,b in zip(t,s))==3*(s==t) for s in T))
    cols=[(theta,O,O,O),tuple(scale(a,conj(z)) for a in T[3]),
          (O,mul(z,theta),O,O),tuple(scale(a,I) for a in T[0])]
    for i,x in enumerate(cols):
        for j,y in enumerate(cols[i:],i):
            ok(dot(x,y)==[(3,0),scale(-1,lam),O,O][j-i])
    ok(mul(lam,theta)==scale(3,omega))
    ok(mul(sub(omega,I),theta)==scale(-3,z))
    ok([red(divtheta(sub(conj(a),I))) for a in mu]==[0,1,2])
    ok(set(red(v) for v in units)=={1,2})
    words={tuple((a*g+b*h)%3 for g,h in zip(T[3],T[0])) for a,b in product(range(3),repeat=2)}
    ok(len(words)==9 and all(x.count(0)==1 for x in words if any(x)))
    # Test all residue classes mod theta^2=(3) on the nontrivial supports.
    count=0
    for a in T:
        for w in product(range(3),repeat=4):
            x=tuple(add((g,0),scale(h,theta)) for g,h in zip(a,w))
            good=0
            for r,s in product(mu,repeat=2):
                it=iter([I,r,s])
                b=tuple(scale(j,next(it)) if j else O for j in a)
                d=mul(z,divtheta(dot(b,x)))
                out=tuple(sub(v,mul(d,u)) for v,u in zip(x,b))
                ok(dot(out,out)==dot(x,x))
                good+=not any(red(h) for h in out)
            ok(good==3)
            count+=1
    print('Gram matrix, rotation, tetracode and reflection residues:',count,'passed')

def triples():
    choices=[x for x in small(7) if N(x)>0]
    cases=Counter()
    norm21={associate(x) for x in small(21) if N(x)==21}
    ok(len(norm21)==2)
    for a,b,c in product(choices,repeat=3):
        ns=tuple(sorted(map(N,(a,b,c))))
        if sum(ns)>9 or red(add(a,b,c)):continue
        sums={add(a,mul(v,b),mul(w,c)) for v,w in product(mu,repeat=2)}
        if O in sums:continue
        ok(sum(ns)==9)
        cases[ns]+=1
        values=sums|{mul(theta,t) for t in (a,b,c)}
        ok({associate(v) for v in values if N(v)==21}==norm21)
    ok(cases=={(1,1,7):324,(1,4,4):162,(3,3,3):162})
    print('Nonvanishing triples and coverage of both norm-21 classes:',dict(cases))
    print('D4 regular count:',sum(cases.values()))
    print('D5 count from double counting:',4*6*sum(cases.values())*10)
if __name__=='__main__':
    fans()
    bases()
    triples()
