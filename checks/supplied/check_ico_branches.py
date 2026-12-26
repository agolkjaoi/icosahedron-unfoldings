"""Icosahedron branch penalties and 6+6 translation.  Python 3, integers only.

A pair (a,b) represents a+b*z, with z^2=z-1 and Im z>0.
Run this file directly. No optimization flags or data files needed.
"""

def require(ok):
    if not ok:
        raise ArithmeticError("certificate check failed")

O=(0,0)
I=(1,0)
Z=(0,1)

def norm(u):
    a,b=u
    return a*a+a*b+b*b

def conj(u):
    a,b=u
    return (a+b,-b)

def mul(u,v):
    a,b=u
    c,d=v
    return (a*c-b*d, a*d+b*c+b*d)

def add(u,v):
    return (u[0]+v[0],u[1]+v[1])

def dot(c,d):
    s=O
    for u,v in zip(c,d):
        s=add(s,mul(u,v))
    return s

def root_norm3(c):
    # 3 G has diagonal 3 and superdiagonal -(1+z).
    return 3*sum(map(norm,c))-sum(
        2*x+y for x,y in
        (mul((1,1),mul(conj(a),b)) for a,b in zip(c,c[1:])))

def mirrors(n):
    """Produce a sufficient set of roots. No completeness assertion is needed."""
    units=[(a,b) for a in range(-1,2) for b in range(-1,2) if norm((a,b))==1]
    seen=set()
    pending=[(I,)+(O,)*(n-1)]
    while pending:
        c=pending.pop()
        if c in seen:
            continue
        require(root_norm3(c)==3)
        seen.add(c)
        for i in range(n):
            # Replace c_i by c_{i-1}+z*c_{i+1}-z*c_i.
            w=add(c[i-1] if i else O,mul(Z,c[i+1] if i+1<n else O))
            pending.append(c[:i]+(add(w,mul((0,-1),c[i])),)+c[i+1:])
    # Keep one (conjugate) normal per unit orbit.
    return sorted({min(tuple(mul(u,conj(t)) for t in c) for u in units)
                   for c in seen})

# The rows give linear forms and multiplicities in 18 D_k, used up
# to and including the (k-1)-st row.
ROWS=[
    (6, (I,)),
    (1, ((2,-1),(3,0))),
    (3, ((1,-1),(2,-1),(2,0))),
    (2, ((1,-2),(3,-3),(4,-2),(3,0))),
]

def check_energies(new):
    # If D_k<10, then |d_i|^2 <= 3 D_k < 30 by Cauchy-Schwarz.
    # 4 N(a+bz) >= 3 a^2 and >=3 b^2, so |a|,|b|<=6.
    pool=[(a,b) for a in range(-6,7) for b in range(-6,7) if norm((a,b))<30]
    active=[((),0)]
    for n,((mult,row),goal) in enumerate(zip(ROWS,(6,18,54,180)),1):
        nxt=[]
        for pre,energy in active:
            base=dot(row,pre)
            for x in pool:
                # Choose arg(d_1) in [0, pi/3) by multiplying d by a unit.
                if n==1 and not (x[0]>0 and x[1]>=0):
                    continue
                e=energy+mult*norm(add(base,mul(row[-1],x)))
                if e>=180:
                    continue
                d=pre+(x,)
                if all(dot(r,d)!=O for r in new[n-1]):
                    require(e>=goal)
                    nxt.append((d,e))
        active=nxt
        minimum=min((e for d,e in active),default=180)
        print("k=%d  surviving prefixes with D<10: %d, 18D >= %d"%
              (n+1,6*len(active),minimum))

def check_periods(new):
    # Up to a unit, each nonzero period of norm <25 has a unique
    # representative with a>0 and b>=0 (0 <= arg(v) < pi/3).
    for v in sorted(((a,b) for a in range(1,5) for b in range(5)
                     if norm((a,b))<25),key=norm):
        m=norm(v)
        def mod(x):
            a,b=mul(conj(v),x)
            return (a%m,b%m)
        # m=v*conj(v) is zero in E/(v).
        pool=list({mod((a,b)):(a,b) for a in range(m) for b in range(m)}.values())
        require(len(pool)==m)
        active=[()]
        counts=[]
        for forms in new:
            # For each normal sort its forbidden last coordinates by residue.
            # This also works when r[-1] is a zero divisor.
            tables=[]
            for r in forms:
                tab={}
                for x in pool:
                    u=mul(r[-1],x)
                    tab.setdefault(mod((-u[0],-u[1])),[]).append(x)
                tables.append((r,tab))
            nxt=[]
            for p in active:
                allowed=set(pool)
                for r,tab in tables:
                    allowed.difference_update(tab.get(mod(dot(r,p)),()))
                nxt.extend(p+(x,) for x in allowed)
            active=nxt
            counts.append(len(active))
        require(not active)
        print("v=%s N=%2d  surviving prefixes mod v: %s"%(v,m,counts))

def main():
    roots=[mirrors(n) for n in range(1,5)]
    print("tested root directions:",list(map(len,roots)))
    new=[[r for r in rs if r[-1]!=O] for rs in roots]
    for a,b in zip(roots,roots[1:]):
        require([r+(O,) for r in a]==[r for r in b if r[-1]==O])
    check_energies(new)
    check_periods(new)

if __name__=="__main__":
    main()
