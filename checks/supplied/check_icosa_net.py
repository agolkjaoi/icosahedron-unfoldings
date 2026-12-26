"""A one-piece regular icosahedron net in the radius-5/2 regular hexagon.

Run with python check_icosa_net.py. Only --draw uses Matplotlib.
Integer coordinates (x,y) in this script represent (x/4, sqrt(3)*y/4).
A point is recorded as (surface_label, x, y). Label 12 bisects edge 7--8.
"""
from collections import defaultdict, Counter
from itertools import combinations
import sys


def make_net():
    # Core and two extra triangles. Vertices with the same label on
    # the surface can have several distinct copies in the plane.
    a, b, c = (0,-2,0), (1,2,0), (10,0,2)
    d, e, f = (2,4,2), (3,2,4), (7,6,4)
    m, g, h = (12,5,5), (6,6,0), (7,8,2)
    core = [(a,b,c), (b,c,d), (c,d,e), (d,e,f), (e,f,m)]
    extra = [(b,d,g), (d,g,h)]
    swap_x = [1,0,4,3,2,5,9,8,7,6,10,11,12]
    swap_y = [0,1,6,11,9,10,2,7,8,4,5,3,12]
    out = []
    for i in range(2):
        for j in range(2):
            for tri in core + (extra if j == 0 else []):
                if i and tri == core[0]:  # the central triangle is fixed
                    continue
                new = []
                for k,x,y in tri:
                    if i:
                        k,x = swap_x[k],-x
                    if j:
                        k,y = swap_y[k],-y
                    new.append((k,x,y))
                out.append(tuple(new))
    return out


def edge(a,b):
    return tuple(sorted((a,b)))


def sq16(a,b):
    return (a[1]-b[1])**2 + 3*(a[2]-b[2])**2


def cross(a,b,c):
    return (b[1]-a[1])*(c[2]-a[2]) - (b[2]-a[2])*(c[1]-a[1])


def separated(T,U):
    for a,b in list(combinations(T,2))+list(combinations(U,2)):
        p = [cross(a,b,c) for c in T]
        q = [cross(a,b,c) for c in U]
        if max(p) <= min(q) or max(q) <= min(p):
            return True
    return False


def verify(net):
    if not __debug__:
        raise RuntimeError('Run Python without -O or -OO so checks are active.')
    assert len(net) == 22
    # All physical faces of the regular icosahedron.
    target = []
    for i in range(5):
        j = (i+1)%5
        target.extend([(10,i,j), (i,i+5,j), (j,i+5,j+5), (11,i+5,j+5)])
    wanted = []
    for f in target:
        if 7 in f and 8 in f:
            v, = set(f)-{7,8}
            wanted.extend([(v,7,12), (v,8,12)])
        else:
            wanted.append(f)
    assert Counter(tuple(sorted(v[0] for v in t)) for t in net) == \
           Counter(tuple(sorted(t)) for t in wanted)
    # Isometry to the labeled surface triangle. For a median the
    # squared length is 3/4. For an edge half it is 1/4.
    contacts = defaultdict(list)
    for i,t in enumerate(net):
        for a,b in combinations(t,2):
            labels = {a[0],b[0]}
            required = 16 if 12 not in labels else (4 if labels & {7,8} else 12)
            assert sq16(a,b) == required
            contacts[edge(a,b)].append(i)
    # Every pair of planar triangles has disjoint open interiors.
    assert all(separated(t,u) for t,u in combinations(net,2))
    # Connect only when actual surface labels agree at both endpoints.
    assert all(len(v) in (1,2) for v in contacts.values())
    joins = [p for p in contacts.values() if len(p) == 2]
    seen = {0}
    for _ in net:
        for p in joins:
            if seen.intersection(p):
                seen.update(p)
    assert len(seen) == len(net) and len(joins) == len(net)-1
    # The sum of the areas in units sqrt(3)/32 is 160.
    assert sum(abs(cross(*t)) for t in net) == 160
    # All of the net is in the regular hexagon with a vertex at (5/2,0).
    vertices = set(v for t in net for v in t)
    for k,x,y in vertices:
        assert abs(y) <= 5 and abs(x)+abs(y) <= 10
        assert abs(x)<=8
        assert x*x + 3*y*y <= 100
        assert (x*x + 3*y*y == 100) == (k == 12)
    assert {(x,y) for k,x,y in vertices if k==12}=={(a,b) for a in (5,-5) for b in (5,-5)}
    print('PASS   circle-optimal net in axis-parallel square of side 5 sqrt(3)/2')
    print('PASS   20 faces = 18 whole + 2 bisected | 22 pieces | 21 joins')
    print('PASS   area 5 sqrt(3) | hexagon and disk radius 5/2 | 4 contacts')
    return contacts


def draw(net, contacts):
    import matplotlib.pyplot as plt
    from matplotlib.patches import Polygon, Circle
    from math import sqrt
    def xy(p): return (p[1]/4,p[2]*sqrt(3)/4)
    fig,ax=plt.subplots(figsize=(6,6))
    ax.set_aspect('equal')
    ax.set_xlim(-2.62,2.62)
    ax.set_ylim(-2.62,2.62)
    ax.axis('off')
    teal='#136B76'
    dark='#153754'
    ax.add_patch(Circle((0,0),2.5,facecolor='#f5fafb',edgecolor=teal,lw=1.5))
    hx=[(10,0),(5,5),(-5,5),(-10,0),(-5,-5),(5,-5)]
    ax.add_patch(Polygon([xy((0,*p)) for p in hx],closed=True,facecolor='#e8f3f5',
                         edgecolor=teal,lw=1.0,ls=(0,(4,3))))
    for t in net:
        labels = {a[0] for a in t}
        col = ('#f9be73' if 3 in labels else '#c4b2e4') if 12 in labels else '#a2d8dd'
        ax.add_patch(Polygon([xy(a) for a in t],facecolor=col,edgecolor='none'))
    for (a,b),shared in contacts.items():
        outer=len(shared)==1
        ax.plot(*zip(xy(a),xy(b)),color=dark if outer else '#397a83',lw=1.4 if outer else .85,
                solid_capstyle='round',ls='-' if outer else (0,(4,2)))
    for k,x,y in sorted(set(v for t in net for v in t)):
        X,Y=xy((k,x,y))
        ax.text(X,Y,'M' if k==12 else str(k),ha='center',va='center',color=dark,
                fontsize=9.5,fontweight='bold',
                bbox=dict(facecolor='white',edgecolor='none',boxstyle='circle,pad=.2'))
    ax.scatter([0],[0],s=22,marker='o',color=teal,zorder=5)
    fig.subplots_adjust(left=0,bottom=0,right=1,top=1)
    for ext in ('pdf','png'):
        fig.savefig('icosa_net.'+ext,dpi=220)
    plt.close(fig)


if __name__ == '__main__':
    triangles = make_net()
    edges = verify(triangles)
    if '--draw' in sys.argv:
        draw(triangles, edges)
