[日本語](containers.md) · **English**

# From the cut tree to the two optima

[Overview](../README.en.md) · [Proof of the lower bounds by hand](lower-bound.en.md#sec-1) · [Simultaneous disk and square constraints](jumps.en.md)

<a name="contents"></a>

<details>
<summary>Contents</summary>

- [1  Tracking the cuts with finitely many marked points](#sec-1)
- [2  Star coordinates and signed area](#sec-2)
- [3  Vertex labels and the next step in the lower-bound proof](#sec-3)
- [6  Three exceptional types and the lower bound for the disk](#sec-6)
- [7  The optimal square forces a three-to-three split at both ends of the central edge](#sec-7)
- [8  The lattice determines the optimal side length and the equality case](#sec-8)
- [9  Constructing the regular icosahedron from a 42-gon](#sec-9)
- [10  Covering each face once and attaining the disk bound](#sec-10)
- [10A  Two diameters in the smallest disk](#sec-10a)

</details>

This excerpt from Part B covers the regular icosahedron and retains the original section numbers for reference. Only the face numbering remains in Section 3. The revision replaces the enumeration in the original Sections 3–5. The target square side length is $L_*=(5+3\sqrt3)/(2\sqrt2)$. An [independent check](../checks/independent/verify_ico_diamond.py) uses the same coordinates as Section 9.

<a name="sec-1"></a>

## 1. Tracking the cuts with finitely many marked points

[Contents](#contents) · [日本語で読む](containers.md#sec-1)

**Scope.** We consider nets that use the entire surface of a convex polyhedron exactly once. The interior must remain connected after cutting and must unfold into the plane without overlap. Parts of the boundary may touch. We use weaker assumptions for the lower bounds. It suffices to have a connected open set $U$ in the surface with the vertices removed, dense in the whole surface, such that $U$ admits a single-valued planar development $F$. This map takes a neighborhood of each point isometrically into the plane. We reflect it if necessary to fix the orientation.

### Approximation by finite trees

First triangulate each face. Divide each edge into $m$ equal parts and subdivide each triangle into similar triangles. Choose a point of $U$ in the interior of each small triangle and connect these points by finitely many paths in $U$. Their union $P$ is compact and lies at positive distance from the closed subset $S\setminus U$ of the surface. Subdivide again, dividing each edge of each small triangle into $k$ equal parts. For sufficiently large $k$, every closed triangle meeting $P$ lies in $U$. These triangles are connected by edge adjacency, since a path passing through a subdivision vertex selects all the triangles around that vertex.

Take a spanning tree of the adjacency graph of the selected triangles. Extend it by breadth-first search to a spanning tree of the dual graph of the whole surface. Within each coarse triangle, a line segment in general position crosses at most $k$ grid lines in each of the three subdivision directions. Thus every triangle added later lies within $3k$ steps of the original set. Each step covers a distance of $O(1/(mk))$ in the unfolding. If we place the original set in the coordinates given by $F$, the distance from any point of the unfolding to $\overline{F(U)}$ is $O(1/m)$.

Cut along the edges whose duals do not belong to the dual tree. The cuts form a tree spanning all the vertices. A cycle would prevent the dual tree from connecting its two sides, and Euler’s formula gives one fewer edge than vertices. We can remove redundant branches ending at regular points one by one, since their two sides unfold to the same position.

### Leaves and branch points

If a vertex of the polyhedron occurs at an internal point of the tree, add a branch of length zero to make it a leaf. Suppress regular points of degree two. Resolve higher-degree branch points into points of degree three by inserting edges of length zero and preserving the cyclic order. This construction also arises as a limit. Inside a small disk around each node, replace the tree by a trivalent tree joining the branch ends in the same order. We can fix finitely many paths to the regions outside the disks and scale down a fixed polygonal pattern inside each disk. The additional error can therefore be made arbitrarily small.

A tree with $n$ leaves has $n-2$ branch points. As we trace the boundary of the cut surface, which is a disk, we encounter each branch point three times and each leaf once. Thus $4n-6$ marked points suffice, however much the branches bend. Assign each leaf weight 1. Repeatedly move toward the side containing more than half the leaves. We eventually reach a point at which each branch contains at most half the leaves. If an edge divides the leaves equally, call it the *central edge*. Otherwise, use the three branches issuing from this point.

**Equality cases.** The approximating unfoldings may overlap. Pass to a subsequence with fixed tree type and cyclic order, and take limits of the positions and orientations of the finitely many marked points. All limiting points lie in the closure of the original net. We can therefore apply the lower-bound argument simultaneously to two containers enclosing the same net.

<a name="sec-2"></a>

## 2. Star coordinates and signed area

[Contents](#contents) · [日本語で読む](containers.md#sec-2)

### Rotations from paths around vertices

Take $(n,z)=(12,e^{\mathrm{i}\pi/3})$ for the regular icosahedron and $(8,\mathrm{i})$ for the right square prism. Multiplication by $z$ is the rotation corresponding to the angle defect. From a regular base point draw paths to the $n$ vertices, disjoint except at the base point. Call this collection a *star* and order its paths clockwise about the base point. Let $q_j$ be the coordinate of the corresponding vertex obtained by unfolding directly along its path in the initial coordinate system.

As we traverse the boundary of the cut disk in the positive direction, the rotation about each leaf with multiplier $z$ takes the copy just before the leaf to the copy just after it. In coordinates obtained by unfolding directly along the path, this rotation is $\rho_j(w)=zw+(1-z)q_j$. With the convention that transformations for earlier paths act on the left in the composition, $\rho_1\circ\cdots\circ\rho_n=1$. Hence

$$
\sum_{j=1}^n z^{j-1}q_j=0. \tag{1}
$$

With the base point at the origin, the leaves $P_j$ and the copies $C_j$ of the base point occur on the boundary at

$$
C_0=0,\qquad P_j=C_{j-1}+z^{j-1}q_j,\qquad
C_j=C_{j-1}+(1-z)z^{j-1}q_j .
$$

In particular, $P_{j+1}-P_j=z^j(q_{j+1}-q_j)$. For any cut tree, we can draw a star with the same cyclic order inside narrow strips along the branches and small disks around the nodes. The corresponding paths can be deformed, while avoiding the vertices, to run along the two sides of the branches. This preserves the transformations around the branches and the locations of the marked points. The auxiliary star itself need not fit in the container.

### Defining area for formal shapes

A *shape* $f$ is a tuple of complex coordinates satisfying (1), taken modulo simultaneous translation. Write $\kappa$ for the actual shape. An *integral shape* is one with a representative in the lattice $\mathbb{Z}[z]$. The fundamental group of the sphere punctured at the vertices is generated by loops around the vertices, with the single relation that their product is the identity. Thus even a formal shape defines a representation by isometries. Changing paths conjugates the loops and moves their fixed points by the same transformations. The change of coordinates is complex linear, and both it and its inverse preserve integrality.

Triangulate the surface and lift each triangle to the universal cover of the surface with the vertices removed. Assign to each lift of a cone point the fixed point of the corresponding loop. For each auxiliary regular point, choose an arbitrary value at one lift and transport it to the others using the representation. Extend affinely over each triangle and sum the signed areas, counting each triangle of the surface once. Changing lifts acts by an orientation-preserving isometry. Moving a regular point preserves the sum of the surrounding areas, which depends only on the outer boundary. Since we may use the original affine map on a subdivision, comparison on a common subdivision shows that the sum is independent of the star and the triangulation.

Multiply the area by $2/\sqrt3$ for the regular icosahedron and leave it unchanged for the right square prism. Denote the result by $A(f)$. This is a Hermitian form, with the convention that $\langle {f},{g}\rangle$ is linear in the first argument. The two sides of each cut are congruent paths with opposite orientations. Replacing both by their chords produces changes in area that cancel. Thus we can compute the area from the coordinates of the marked points alone using the shoelace formula.

<a name="sec-3"></a>

## 3. Vertex labels and the next step in the lower-bound proof

[Contents](#contents) · [日本語で読む](containers.md#sec-3)

Label the vertices $0,\ldots,11$. For $0\le i\le4$ and $j=(i+1)\bmod 5$, take the ordered triples

$$
(10,i,j),\quad(j,i,i+5),\quad(i+5,j+5,j),\quad(11,j+5,i+5)
$$

These give the 20 oriented faces.

Continue with [Sections 1–8 of the revision](lower-bound.en.md#sec-1). Once the lower bounds for the branch area corrections and the period for six leaves are in hand, resume below.

<a name="sec-6"></a>

## 6. Three exceptional types and the lower bound for the disk

[Contents](#contents) · [日本語で読む](containers.md#sec-6)

Suppose an edge divides the 12 leaves into two groups of six. The two copies of a point on this edge are related by the transformation around six vertices. By Sections 4–8 of the revision they are at least 5 apart, so the disk has radius at least $5/2$. Here we treat the case in which no such edge exists, for both the square and the disk.

### The central triangle

By Section 1, the possible triples of leaf counts are $(4,4,4),(5,4,3),(5,5,2)$. Label the three copies of the central branch point $P_1,P_2,P_3$ in boundary order. Suppose the branch from $P_j$ to $P_{j+1}$ encloses $k_j$ leaves. Indices are cyclic. Let $[P_1P_2P_3]$ denote the usual signed area.

$$
10+\sum_jD_{k_j}=
\frac2{\sqrt3}[P_1P_2P_3]+\sum_{j=1}^3 a_j|P_{j+1}-P_j|^2=:Q,\qquad
a_j=-\frac{\cot(k_j\pi/6)}{2\sqrt3}.
$$

For $k=2,3,4,5$ the coefficients are $-1/6,0,1/6,1/2$, respectively. In each type, $a_1a_2+a_2a_3+a_3a_1=1/12$. After translating so that $P_1=0$, we obtain a Hermitian form $Q$ with diagonal entries $a_1+a_2,a_2+a_3$ and off-diagonal entries $-a_2\pm\mathrm{i}/(2\sqrt3)$. The determinant is zero and the diagonal entries are positive, so the original $Q$ is the squared modulus of a linear form. The quadratic term in $P_j$ shows that the corresponding coefficient in the linear form has modulus $\sqrt{a_{j-1}+a_j}$.

### Bounds for both containers

For a disk of radius $R$, the triangle inequality gives $Q\le M R^2$ with $M=(\sum_j\sqrt{a_{j-1}+a_j})^2$. For a square of side length $L$, convexity allows us to move each point to a corner. If the three corners are distinct, the area term is at most $L^2/\sqrt3$ and one side of the triangle is a diagonal of the square. If the points occupy at most two corners, the area term vanishes. Thus $Q\le T L^2$ with

$$
T=\max\{1/\sqrt3+\sum a_j+\max a_j,\ 2\max_j(a_{j-1}+a_j)\}
$$

Combining this with the area corrections from Section 4 gives the following table.

$$
\begin{array}{c c c c}
(k_1,k_2,k_3)& Q\text{ lower bound}&M&T\\ \hline
(4,4,4)&19&3&2/3+1/\sqrt3\\
(5,4,3)&24&2+\sqrt3&7/6+1/\sqrt3\\
(5,5,2)&91/3&(1+2/\sqrt3)^2&2\\
\end{array}
$$

In every row both $25M/4$ and $13T$ fall below the stated lower bound. Thus all three types satisfy $R>5/2$ and $L>\sqrt{13}$. The target $L_{\ast}=(5+3\sqrt3)/(2\sqrt2)$ is less than $\sqrt{13}$. This completes the lower bound for the disk. For the square, only the case of a central edge remains.

<a name="sec-7"></a>

## 7. The optimal square forces a three-to-three split at both ends of the central edge

[Contents](#contents) · [日本語で読む](containers.md#sec-7)

Suppose the net fits in a square of side length $L\le L_{\ast}$ centered at the origin. Let $v$ be the translation associated with the central edge. Then

$$
25\le |v|^2\le2L^2<26 .
$$

The only elements of norm 25 in the triangular lattice are unit multiples of 5. Indeed, $a^2+ab+b^2\equiv0\bmod 5$ implies that both $a,b$ are multiples of 5. Multiply by a lattice unit to arrange that $v=5$. The lattice origin need not coincide with the center of the square.

### Computing area from six copies

Denote the copies of one end of the central edge by $A=X-5/2,B,C=X+5/2$. Rotate the other end by a half-turn about the origin and use the same notation. Distinguishing the ends by subscripts, we have the boundary order

$$
A_1,B_1,C_1,-A_2,-B_2,-C_2.
$$

At each end let $AB,BC$ be the chords of branches enclosing $k,6-k$ leaves, respectively, and put $t=\cot(k\pi/6)$ and $D=D_k+D_{6-k}$. Each branch has its own correction term, even when the leaf counts agree.

$$
F=-X_y-B_y+t(X_x-B_x),\quad
J=\frac{5}{\sqrt3}F-D,\qquad \boxed{J_1+J_2=10}. \tag{4}
$$

Indeed, one end contributes $-10X_y/\sqrt3$ from the central parallelogram. The triangle $ABC$ contributes $5(X_y-B_y)/\sqrt3$, and the distance terms for the branches contribute $t(|C-B|^2-|B-A|^2)/(2\sqrt3)$. The two sides of the central edge correspond by translation, so the effects of any bends cancel.

### Projections onto the square axes

Reflecting if necessary, take the axes of the square to be $a=(c,s),b=(-s,c)$ with $c\ge s\ge0$. Since $c^2+s^2=1$ and $5c\le L\le L_{\ast}<3.605$, we have $c<0.721,\ s>0.692$. Also, $c+s=\sqrt{2-(c-s)^2}>1.413$. From the endpoints $X\pm5/2$ we obtain

$$
|X_a|\le(L-5c)/2,\quad |X_b|\le(L-5s)/2,\qquad |X|<0.073 .
$$

In $F$, the term involving $X$ is at most $0.073\sqrt{1+t^2}$. The term involving $B$ is at most $L(|tc+s|+|ts-c|)/2$. Evaluating the absolute values gives the following upper bounds. The decimals in the table are rational bounds rounded outward.

$$
\begin{array}{cccc}
k&D\text{ lower bound}&B\text{ term, upper bound}&J\text{ upper bound}\\\hline
1,5&10&\sqrt3\,c L &3.43\\
2,4&10/3&L(\sqrt2+0.029/\sqrt3)/2&4.36\\
3&2&L/\sqrt2&5.57\\
\end{array}
$$

Since $4.36+5.57<10$, equation (4) forces $k=3$ at both ends.

<a name="sec-8"></a>

## 8. The lattice determines the optimal side length and the equality case

[Contents](#contents) · [日本語で読む](containers.md#sec-8)

### Rounding up the area bound

The rotation for a three-leaf branch is a half-turn. The transformation at a boundary leaf $P$ is
$H_P(w)=zw+(1-z)P$, so the composition of three such transformations has the form $w\mapsto-w+\lambda$. Writing the common lattice as $o+\mathcal{E}$, we have $P$ in this lattice and $\lambda\in2o+\mathcal{E}$.

Write $B_j=-A_j+\lambda_j$. Because we rotated the second end by a half-turn, $\lambda_2\in-2o+\mathcal{E}$. Hence

$$
W=(X_1+B_1)+(X_2+B_2)=5+\lambda_1+\lambda_2\in\mathcal{E}.
$$

Equation (4) and the lower bound $D_3\ge1$ on each of the four three-leaf branches give

$$
-\frac5{\sqrt3}W_y=10+D^{(1)}+D^{(2)}\ge14.
$$

Here $D^{(j)}$ denotes the correction $D$ for one end in Section 7. Since $W_y\in(\sqrt3/2)\mathbb{Z}$, the left-hand side is a multiple of $5/2$ and is therefore at least 15. The lower bound for the disk alone does not reveal this constraint.

On the other hand, $|W|\le\sqrt2 L+2\cdot0.073<\sqrt{28}$. Thus $W_y=-3\sqrt3$, and $W_x$ is an integer of absolute value less than 1. It follows that

$$
\boxed{W=-3\sqrt3\,\mathrm{i}}.
$$

### Determining the angle

Projecting onto the $b$ axis gives $|W_b|=3\sqrt3\,c\le 2L-5s$. Hence

$$
2L\ge 5\sqrt{1-c^2}+3\sqrt3\,c,\qquad
\frac1{\sqrt2}\le c\le\frac{L_{\ast}}{5}.
$$

The right-hand side is strictly concave. Its value at the left endpoint is $2L_{\ast}$, and its value at the right endpoint exceeds $2L_{\ast}$. For the last comparison, substitute $c=L_{\ast}/5$ into $25-(25+(10-3\sqrt3)^2)c^2>0$. Thus the only possibility is $L=L_{\ast}$ and $c=s=1/\sqrt2$.

Both projections onto the axes $a,b$ now attain their upper bounds. In particular, $B_1$ and $B_2$ each have both $a,b$ components equal to $-L/2$. Undoing the half-turn at the second end gives two opposite corners of the square.
**Consequence.** Every net optimal for the square has diameter $(5+3\sqrt3)/2$, and its smallest enclosing disk has radius $(5+3\sqrt3)/4>5/2$. No single net is optimal for both the disk and the square.
The same argument works with approximations. There is a positive gap between norm 25 and the next integer, and the projection estimates in (4) have slack. We can therefore fix the type and the lattice direction sufficiently far along the sequence. The lattice condition persists in the limit, so the conclusion about the closure in Section 1 applies.

![Figure 1. Nets attaining the optima for the disk and the square](../figures/containers.svg)

<a name="sec-9"></a>

## 9. Constructing the regular icosahedron from a 42-gon

[Contents](#contents) · [日本語で読む](containers.md#sec-9)

Take the square on the right of Figure 1 to be $|x|+|y|\le h$. Write $\sigma=\sqrt3$ and $[u,v]=(u+\mathrm{i}\sigma v)/4$, and define

$$
h=\frac{5+3\sigma}{4},\quad t=h-\frac52,\qquad
A=-\frac52-\mathrm{i} t,\quad B=-\mathrm{i} h,\quad C=\frac52-\mathrm{i} t.
$$

The lower half of the boundary consists of two polygonal chains running from $A$ to $B$ and from $B$ to $C$. For each chain denote its endpoints by $J,K$ and take $s,U,p,q,r$ from the table.

$$
\begin{array}{cccccc}
JK&s& U&p&q&r\\ \hline
AB&1/5&[-5,-2]&[-7,-1]&[-3,-1]&[-1,-3]\\
BC&3/20&[2,-5/2]&[1,-5]&[1,-1]&[5,-1]\\
\end{array}
$$

Set $H_p(w)=p+z(w-p)$. The following formulas give the vertices of each chain in order.

$$
\begin{gathered}
X=J+s(K-J),\quad Y=H_p(X),\quad V=H_q(U),\quad W=H_r(V),\\
Z=J+K-X=H_r(H_q(Y)),\\
\boxed{J,\ X,\ p,\ Y,\ U,\ q,\ V,\ r,\ W,\ Z,\ K}.
\end{gathered}
$$

Concatenate the two chains to form a sequence from $A$ to $C$. Append the sequence obtained by rotating all its points by a half-turn about the origin, then close the polygon. The boundary includes the edges joining $C$ to $-A$ and $-C$ to $A$.

### Checks in the plane

`verify_ico_diamond.py` scales each coordinate by $64$ to put it in $\mathbb{Z}[\sqrt3]$ and determines signs by comparing squares of integers. The 42 points are distinct and lie in the square. Adjacent edges are never collinear, and nonadjacent edges are disjoint even at their endpoints. The shoelace formula gives the ordinary area as $5\sqrt3$.

Superimpose the triangular lattice $[-5,-3]+\mathcal{E}$. There are 16 lattice points in the square. Every point in the square is less than 5 units from the base point of this lattice, so it suffices to check lattice coefficients from $-6$ to 6. Twelve points are the vertices $p,q,r$ of the four chains. The remaining four are

$$
[-5,-3],\quad [5,3],\quad [3,-3],\quad[-3,3]
$$

None lies on the boundary, and the winding number about each is zero. Thus the closed sheet contains exactly 12 lattice points. The interior grid lines serve as fold lines.

<a name="sec-10"></a>

## 10. Covering each face once and attaining the disk bound

[Contents](#contents) · [日本語で読む](containers.md#sec-10)

### Pairing the cut edges and checking the angles

On each chain, pair the following edges with opposite boundary orientations.

$$
JX\leftrightarrow KZ,\quad Xp\leftrightarrow Yp,\quad
YU\leftrightarrow ZW,\quad Uq\leftrightarrow Vq,\quad Vr\leftrightarrow Wr.
$$

The corresponding maps are a half-turn, $H_p$, $H_r\circ H_q$, $H_q$ and $H_r$, respectively. Finally, a translation pairs the edge from $C$ to $-A$ with the edge from $A$ to $-C$. This gives 21 pairs in all.

On each chain these identifications merge the triple $X,Y,Z$ into one point and the triple $U,V,W$ into another. The two remaining triples at the center are $A,B,C$ and $-A,-B,-C$. The 12 leaves each have interior angle $300^\circ$. The product of rotations around each triple is the identity, so the sum of the interior angles at that triple is a positive multiple of $360^\circ$. The ten triples together account for $40\cdot180^\circ-12\cdot300^\circ=3600^\circ$, so each contributes exactly $360^\circ$.

### A local isometry to the regular icosahedron

There are no lattice points in the interior of the polygon. Place the first small region on the corresponding equilateral triangular face. Each time we cross a lattice edge, continue the map by unfolding onto the adjacent face. Since the interior is simply connected and contains no lattice points, this map is single-valued. Indeed, deforming a path cancels successive crossings of the same edge in opposite directions, and all paths within a small disk free of lattice points give the same coordinates. The map extends continuously from the interior to each copy of every edge and corner.

A neighborhood of a leaf is a sector of angle $300^\circ$ that wraps exactly once around a vertex of the regular icosahedron. The paired edges issuing from the leaf therefore agree at first, and since they contain no intervening lattice points, they agree up to their endpoints. At a branch point where the two child edges have been matched, the three angles fill a full turn. The two copies of the parent edge therefore agree in their initial direction as well. Repeat this argument from the leaves to the central edge. The resulting map from the glued surface to the regular icosahedron is a local isometry. Since the surface is closed and compact, the map is a surjective finite covering. The area ratio is 1, so the covering has one sheet and uses each face of the regular icosahedron exactly once.

### The disk and the regular hexagon

On the left of Figure 1, use the labels from Section 3 and denote the midpoint of edge $7$–$8$ by $M$. Bisect the two incident faces along $3M,11M$ and leave the other 18 faces intact. The file `check_icosa_net.py` gives the coordinates of the 22 pieces as integer pairs $[u,v]$. It checks the correspondence with the original faces, the edge lengths, pairwise disjointness of the interiors and connectivity through 21 shared edges with matching labels at both endpoints.

All vertices satisfy $|v|\le5,\ |u|+|v|\le10$. These inequalities describe a regular hexagon of circumradius $5/2$. Thus for any compact convex container invariant under rotation by 60 degrees, if the farthest point from the center is at distance at least $5/2$, the net fits in the convex hull of that point and its rotated images. The converse follows from the disk bound. For a regular $6m$-gon, the minimum side length is $5\sin(\pi/(6m))$.

<a name="sec-10a"></a>

## 10A. Two diameters in the smallest disk

[Contents](#contents) · [日本語で読む](containers.md#sec-10a)

**Theorem.** If a net $N$ of the regular icosahedron fits in a disk of radius $5/2$, then $\overline N$ contains the endpoints of two diameters meeting at an angle of $60^\circ$. Consequently,

$$
\min_{R(N)=5/2}S(N)=5\sqrt3/2\simeq4.330127 .
$$

The net on the left of Figure 1 also attains this conditional minimum.

By Section 6 there is a central edge. As in Section 7, we may take $v=5$. With the disk centered at the origin we have $X=0$ and $A=-5/2,\ C=5/2$ at both ends. For approximations, the integrality of $|v|^2$ allows us to fix $v$ sufficiently far along the sequence. We then argue with the limiting marked points. We may also pass to a subsequence on which the lattice offset $o$ converges modulo $\mathcal{E}$.

### Excluding a three-to-three split at either end

Substituting $|B|\le5/2$ into (4) gives $J\le25\sqrt{1+t^2}/(2\sqrt3)-D$. Hence

$$
\begin{array}{c|ccc}
k&1,5&2,4&3\\\hline
J\text{ upper bound}&25/\sqrt3-10&5&25/(2\sqrt3)-2 .
\end{array}
$$

Even the sum of the first upper bound and the largest one is less than 10, ruling out $k=1,5$. If both ends have $k=3$, Section 8 gives $|(B_1+B_2)_y|\ge3\sqrt3>5$, which is impossible.

For the remaining mixed type take $k_1=k\in\{2,4\},\ k_2=3$. Composing rotations about the leaves on the boundary gives

$$
B_1-z^kA\in(1-z^k)o+\mathcal{E},\qquad B_2+A\in-2o+\mathcal{E} .
$$

The two possible values of $\beta=3/(1-z^k)$ are $1+z,1+\bar z$, respectively. Multiply the two relations by $\beta,3/2$, respectively, and add them. Then $T=\beta B_1+3B_2/2$ satisfies $T_y\in(\sqrt3/4)\mathbb{Z}$. Indeed, $o$ cancels, $\beta z^k=\beta-3$, and $A$ is a real half-integer. On the other hand, $\Im(\beta B_1)=3((B_1)_y+t(B_1)_x)/2$, so (4) gives

$$
\frac{23}5=\frac3{10}\left(10+\frac{10}3+2\right)
\le\frac{-T_y}{\sqrt3}\le\frac5{2\sqrt3}\left(\sqrt3+\frac32\right)<\frac{19}4 .
$$

This interval contains no integer multiple of $1/4$.

### The contact directions agree

Thus each end has $k=2,4$ and necessarily $J=5$. Equality in the projection bound gives the two possible values of $B$ as $-5z/2,\,5\bar z/2$, respectively. In either case $2(B-z^kA)\equiv1\pmod{2\mathcal{E}}$. If the two values of $k$ differed, $2(1-z^2)o$ and $2(1-z^4)o$ would both be congruent to 1 modulo $2\mathcal{E}$. But the latter is $z$ times the former and $z\not\equiv1$. Hence $B_1=B_2$, and the actual marked points include $\pm5/2,\pm B_1$.

If the square side length were less than $5\sqrt3/2$, projecting each diameter onto the two axes would force its angle modulo $90^\circ$ to lie in $(30^\circ,60^\circ)$. This is impossible because the directions differ by $60^\circ$. On the left of Figure 1, every vertex satisfies $|x|\le2,\ |y|\le5\sqrt3/4$, so equality holds. $\square$
