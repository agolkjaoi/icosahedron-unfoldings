"""Exact integer checker. Pass build to optionally regenerate LP witnesses via scipy."""
from itertools import product
from functools import lru_cache
from pathlib import Path
from math import isqrt
import sys,json
import check_ico_branches as br
def check(v):
    if not v:raise ValueError("certificate failed")
def leaves():
    pool=[(a,b) for a,b in product(range(-3,4),repeat=2) if br.norm((a,b))<=9]
    roots=br.mirrors(3)
    out=[]
    for d in product(pool,repeat=3):
        if sum(a*br.norm(br.dot(r,d)) for a,r in br.ROWS[:3])!=54:continue
        if any(br.dot(r,d)==br.O for r in roots):continue
        p=[br.O];u=br.I
        for x in d:
            u=br.mul(br.Z,u);p.append(br.add(p[-1],br.mul(u,x)))
        b=br.O
        for v in p:b=br.add(br.mul(br.Z,b),br.mul((1,-1),v))
        t=br.mul((2,-1),b)
        check(all(j%3==0 for j in t))
        out.append(tuple((a-t[0]//3,c-t[1]//3) for a,c in p))
    check(len(out)==648)
    return sorted(out)

# Plane coordinates are in basis (1,i*sqrt(3)), multiplied by 24.
def add(*w):return tuple(map(sum,zip(*w)))
def neg(p):return -p[0],-p[1]
def sub(p,q):return add(p,neg(q))
def z(p):
    x,y=p
    check((x-y)%2==0)
    return (x-3*y)//2,(x+y)//2
def rotate(p,c):return add(c,z(sub(p,c)))
def points(state,ls,m):
    u,v,o,l,x=[tuple(24*a for a in state[i:i+2]) for i in range(0,10,2)]
    a=(60,0)
    f=add(a,u)
    p=add(o,sub(o,z(o)),z(f),neg(f))
    w=sub(o,(12,-40))
    q=add(w,z(w),z(v),neg(a))
    pts=[sub(u,a),f,p,neg(add(v,a)),sub(a,v),q]
    ps=[add(o,(24*i+12*j,12*j)) for i,j in ls]
    pts+=ps
    if m:
        y=x
        for e in ps[:m]:y=rotate(y,e)
        w=rotate(rotate(rotate(rotate(x,o),o),o),o)
        pts.extend([x,y,w])
    return pts,l

def upper(x,y):
    return 1+isqrt((10**16*x)//y)
def directions():
    out=set()
    for v in range(-8,9):
        out.update([(8,v),(-8,v),(v,8),(v,-8)])
    out.update([(i,j) for i in (-45,45) for j in (-1,1)])
    out.update([(i,j) for i in (-1,1) for j in (-3,3)])
    return sorted(out)
DIR=[(a,b,upper(169*(a*a+3*b*b),27)) for a,b in directions()]
@lru_cache(None)
def planes(lo,hi):
    # tan(theta)/sqrt(3) in [lo/10000,hi/10000]
    a=20000;b=lo+hi
    t=upper(a*a+3*b*b,1)+upper(3*(hi-lo)**2,1)
    s=upper(3*(a*a+3*b*b),1)+3*(hi-lo)*10**8
    return [(i,j,(h*2065+999)//1000) for i,j,h in
            [(a,b,t),(-a,-b,t),(-3*b,a,s),(3*b,-a,s)]]
@lru_cache(None)
def basis(ls,m):
    raw=[points(tuple(int(i==j) for j in range(10)),ls,m) for i in range(-1,10)]
    return [[(p[j],sub(p[j],l)) for p,l in raw] for j in range(len(raw[0][0]))]
def row(I,k,lo,hi,ls,m):
    a,b,h=(DIR+planes(lo,hi))[k]
    v=[a*p[k>=len(DIR)][0]+3*b*p[k>=len(DIR)][1] for p in basis(ls,m)[I]]
    return [v[0]*10**8-24*h]+[(t-v[0])*10**8 for t in v[1:]]
def verify(lp,lo,hi,ls,m):
    q=[0]*11
    for i,k,j in lp:
        check(type(j)==int and j>0 and 0<=i<len(basis(ls,m)) and 0<=k<len(DIR)+4)
        q=[a+j*b for a,b in zip(q,row(i,k,lo,hi,ls,m))]
    check(q[0]>6*sum(map(abs,q[1:])))

def find(lo,hi,ls,m):
    from scipy.optimize import linprog
    import numpy as np
    ind=list(product(range(len(basis(ls,m))),range(len(DIR)+4)))
    mat=np.array([row(i,k,lo,hi,ls,m) for i,k in ind],float)
    scale=np.maximum(24*10**8,abs(mat).max(axis=1))
    mat/=scale[:,None]
    res=linprog([0]*10+[1],np.c_[mat[:,1:],-np.ones(len(mat))],-mat[:,0],bounds=(None,None))
    if not res.success or res.fun<1e-8:return None
    lp=[]
    for (i,k),w,s in zip(ind,-res.ineqlin.marginals,scale):
        j=round(w*10**28/s)
        if j>0:lp.append([i,k,j])
    verify(lp,lo,hi,ls,m)
    return lp

def run(build):
    file=Path(__file__).with_name('pruning.json')
    cert=[] if build else json.loads(file.read_text())
    count=[0]
    def prove(lo,hi,ls=(),m=0):
        if build:
            p=find(lo,hi,ls,m)
            if p is None:
                if hi-lo<=2:raise RuntimeError((lo,hi,ls,m))
                p=False
            cert.append(p)
        else:p=cert[count[0]]
        count[0]+=1
        if p is False:
            check(hi-lo>2)
            mid=(lo+hi)//2
            prove(lo,mid,ls,m);prove(mid,hi,ls,m)
        else:verify(p,lo,hi,ls,m)
    prove(5450,8600)
    print('directions',count[0],flush=True)
    groups=leaves()
    good={(-2,0),(-2,1),(-2,2),(-1,1),(-1,2)}
    all_offsets=set(sum(groups,()))
    for p in sorted(all_offsets-good):prove(3800,5450,(p,))
    small=[ls for ls in groups if set(ls)<=good]
    print('leaves',len(all_offsets),len(small),count[0],flush=True)
    check(len(small)==5 and all(ls[0]==(-2,0) for ls in small))
    for ls in small:
        for m in (2,3):prove(3800,5450,ls,m)
    check(count[0]==len(cert))
    if build:file.write_text(json.dumps(cert,separators=(',',':'))+'\n')
    print('PASS (2,4):',sum(bool(p) for p in cert),'integer certificates;',len(cert),'tree nodes')
if __name__=='__main__':run('build' in sys.argv)
