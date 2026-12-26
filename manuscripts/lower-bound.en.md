[日本語](lower-bound.md) · **English**

# A proof by hand of the lower bounds for enclosing a net of the regular icosahedron

[Overview](../README.en.md) · [Reduction to a finite tree and projections for the containers](containers.en.md) · [Period 5 addendum](../docs/period-five.en.md)

<a name="contents"></a>

<details>
<summary>Contents</summary>

- [1  Invariants under a change of star](#sec-1)
- [2  A shape of small area cannot lengthen short arcs](#sec-2)
- [3  A contradiction from two negatively oriented faces](#sec-3)
- [4  Branch areas and the period of six leaves](#sec-4)
- [5  A four-coordinate model and a lemma on three numbers](#sec-5)
- [6  Lower bounds for four and five leaves](#sec-6)
- [7  A direct proof of the rounding bound in eight dimensions](#sec-7)
- [8  Ruling out short periods and settling the boundary case of norm 21](#sec-8)
- [9  Counting the equality cases without enumeration tables](#sec-9)
- [10  From the bounds to the smallest enclosing disk and square](#sec-10)

</details>

This revision comprises the introduction and Sections 1–10. To follow the proof of the lower bounds through to the examples attaining them, begin with Sections 1 and 2 of Part B, read through Section 8 here, and then return to Section 6 of B. The counts in Section 9 are corollaries included as a cross-check. As in the addendum, we write $\eta=i\sqrt3$.

Cut open a regular icosahedron of edge length 1 to form a single net with connected interior. Cuts may pass through faces. Part B claimed that every such net $N$ satisfies

$$
R(N)\ge\frac52,\qquad S(N)\ge\frac{5+3\sqrt3}{2\sqrt2}
$$

Here $R$ is the radius of the smallest enclosing disk and $S$ is the side length of the smallest enclosing square. This paper replaces Sections 3 and 5 of that proof, which relied on computer searches.

**Main steps of the revision.** We use the five edges at a vertex and the adjacency of faces to prove that no integral shape of area $-1$ is orthogonal to the actual shape. We then use a four-coordinate model of $E_8$ to reduce the area correction for a branch to a sum of three numbers. Finally, rounding and a division into three cases show that the period of six leaves has length at least 5.

### How much of the proof can be done by hand?

$$
\begin{array}{lll}
\text{Part B}&\text{Material covered}&\text{This paper}\\\hline
\text{Section 2}&\text{More on changes of star and area}&1\\
\text{Section 3}&\text{Completing squares and enumeration in 18 integer variables}&2\text{–}3\\
\text{Section 4}&\text{Area formula and period conditions restated}&4\\
\text{Section 5, first half}&\text{Finite checks for }D_2,D_3,D_4,D_5&5\text{–}6\\
\text{Section 5, second half}&\text{Enumeration of residues for }0<|v|^2<25&7\text{–}8\\
\end{array}
$$

We retain the reduction to a finite tree in Section 1 of B and the projection arguments for the containers in Sections 6–8 of B. The verification of the explicit nets that attain the optima and the proofs of the two jumps in Supplement D remain separate.

<a name="sec-1"></a>

## 1. Invariants under a change of star

[Contents](#contents) · [日本語で読む](lower-bound.md#sec-1)

### Shapes and area

Set $z=e^{\mathrm{i}\pi/3}$, $\mathcal{E}=\mathbb{Z}[z]$, and $\mathrm{N}(x)=|x|^2$. On the surface of the regular icosahedron, draw simple polygonal arcs from a base point to all 12 vertices. The arcs meet only at the base point and avoid all vertices in their interiors. Call this system a star and number its arcs clockwise. Let $q_j$ be the coordinate of each vertex obtained by developing directly along its arc. Then

$$
\rho_j(w)=zw+(1-z)q_j,\qquad
\rho_1\circ\cdots\circ\rho_{12}=1
\quad\Longleftrightarrow\quad\sum_{j=1}^{12}z^{j-1}q_j=0 .
$$

A shape is a sequence satisfying this relation, taken modulo simultaneous translation. It is an integral shape if it has a representative with values in $\mathcal{E}$. Unfolding equilateral triangles across their edges places all vertices on a single triangular lattice, so the actual shape $\kappa$ is integral.

The fundamental group of the sphere punctured at the vertices has just one defining relation among the loops around the vertices. Their product is the identity. Thus for any shape the rotations above determine a representation, and we can define the image of each lift of a vertex as the fixed point of its corresponding loop. When moving the base point, transport the lifts along a common path. Choosing a different path changes the whole configuration only by a translation and multiplication by a unit, so the ratios of edge vectors to those of the actual shape are unchanged.

Multiply the signed area enclosed by the boundary obtained by cutting along the star by $2/\sqrt3$ and denote the result by $A$. Join the images of the vertices of each piece by straight segments and count areas with orientation. As in Section 2 of B, replacing a path by its chord on both sides of a cut produces cancelling changes in area. Thus for any shape we may lift each of the original 20 faces and add the signed areas of their images. Changing a lift acts by a rotation and a translation. In a common subdivision, moving auxiliary interior points leaves the total area unchanged. Polarizing $A$ gives a Hermitian form $\langle {\cdot},{\cdot}\rangle$, which we take to be linear in the first argument. We have $A(\kappa)=10$.

### Interchanging adjacent paths

For two adjacent coordinates $x,y$, a half-twist in one direction acts by

$$
(x,y)\longmapsto (x',y')=((1-z)x+zy,x)
$$

We have $\rho_{x'}=\rho_x\circ\rho_y\circ\rho_x^{-1}$, so the product of the two rotations is unchanged. Also, $y'-x'=-z(y-x)$. Consider just the outward and return paths for this pair, closed by a chord. Taking the starting point as the origin, the five points are

$$
0,\ x,\ (1-z)x,\ (1-z)x+zy,\ (1-z)(x+zy)
$$

Writing $h$ for the chord length, the shoelace formula gives

$$
B_2=-h^2/6-|y-x|^2/3 .
$$

The interchange preserves this value, and the inverse transformation also has coefficients in $\mathcal{E}$. For the cube, with the orientation of B and $z=\mathrm{i}$, the ordinary area is $B_2=-|y-x|^2/2$.

Remove a small disk around the base point and align the starting points of the paths in cyclic order. What remains is a disk with marked points. Cutting it open along each of two systems of paths and matching the resulting disks along corresponding edges gives a homeomorphism taking one system to the other while fixing the outer boundary. Once we forget the marked points, this homeomorphism is isotopic to the identity relative to the boundary. The motion of the marked points is a braid, which in general position decomposes into adjacent interchanges. Relabeling the starting points and applying the calculation above lets us track any change of star.

<a name="sec-2"></a>

## 2. A shape of small area cannot lengthen short arcs

[Contents](#contents) · [日本語で読む](lower-bound.md#sec-2)

**Lemma 1.** On the orthogonal complement of the actual shape $\kappa$, the form $A$ is negative definite. There is no integral shape $f$ satisfying $\langle {f},{\kappa}\rangle =0,\ A(f)=-1$.

### Determining the signature

In positions $q_i,q_{i+1}$ put $(-z,1)$, leaving all other entries zero. Denote this shape by $g_i$. Adding a multiple of $g_i$ preserves the product of the two rotations and increases $q_{i+1}-q_i$ by the same multiple of $1+z$. Section 1 gives

$$
A(g_i)=-1,\qquad
\langle f,{g_i}\rangle =-\frac{q_{i+1}(f)-q_i(f)}{1+z},\qquad
-A\left(\sum_{i=1}^n c_i g_i\right)=c^*G_nc .
$$

Here $G_n$ is the tridiagonal matrix with diagonal entries 1, superdiagonal entries $-z/(1+z)$, and their conjugates on the subdiagonal. Setting $q_{12}=0$, we see by elimination from the last coordinate backwards that $g_1,\ldots,g_{10}$ form a basis. A diagonal change of phase makes both off-diagonals equal to $-1/\sqrt3$. The sine eigenvectors then give the eigenvalues of $G_{10}$ as

$$
1-\frac2{\sqrt3}\cos\frac{j\pi}{11}\qquad(1\le j\le10).
$$

Exactly one is negative, so $A$ has just one positive direction. The first assertion now follows from $A(\kappa)>0$.

### Differences along arcs

Let $\alpha$ be a simple arc joining two vertices with no vertex in its interior. For a shape $f$, write $d_\alpha(f)$ for the difference between the endpoint coordinates in a single lift of the arc. Draw paths to the two endpoints side by side in a thin neighborhood of the arc and add the remaining paths outside it. This realizes the difference as that of two adjacent coordinates of a star. Compare the differences for the actual shape and the formal shape using the same lift. Changing the lift multiplies both differences by the same unit. Denote the corresponding $g_i$ by $g$. Then $|d_\alpha(f)|=\sqrt3|\langle f,g\rangle |$.

Suppose now that $f$ is a counterexample. Set $g_\perp=g-\langle g,\kappa\rangle \kappa/10$ and, on $\kappa^\perp$, apply Cauchy–Schwarz to $-A$. Writing $s=|d_\alpha(\kappa)|$, we obtain

$$
|d_\alpha(f)|^2\le3(-A(g_\perp))=3+s^2/10 .
$$

**Claim.** If $0<s\le2$, then $|d_\alpha(f)|\le1$. Indeed, the only norms in $\mathcal{E}$ at most $3.4$ are $0,1,3$. If the norm is 3, then $\gamma=\langle f,g\rangle$ is a unit, since every element of norm 3 is a unit multiple of $1+z$. The integral shape $w=f+\gamma g$ then satisfies $A(w)=0$ and $|\langle w,\kappa\rangle |=s/\sqrt3$.

For each edge $e$ of the icosahedron, choose $g_e$ similarly. On the orthogonal component of $w$, the value of $-A$ is $|\langle w,\kappa\rangle |^2/10$, and the corresponding value for $g_e$ is $31/30$. Hence

$$
|d_e(w)|\le\frac{1+\sqrt{31}}{10}|\langle w,\kappa\rangle |
\le\frac{2(1+\sqrt{31})}{10\sqrt3}<1 .
$$

By integrality, the differences vanish on every edge. Passing from face to adjacent face gives $w=0$, contradicting $s>0$.

<a name="sec-3"></a>

## 3. A contradiction from two negatively oriented faces

[Contents](#contents) · [日本語で読む](lower-bound.md#sec-3)

### The five faces at a vertex

Develop the five edges emanating from a vertex in counterclockwise order. In the actual shape and the shape $f$, denote the edge vectors by $u_j,v_j$, respectively. We have $u_j=z^ju_0$, and repeating the first edge after one circuit gives $u_5=\bar z u_0$. Since the rotational parts agree, we also have $v_5=\bar z v_0$.

For $0\le i<j\le4$, join the two neighbors of the central vertex by narrow detours passing on either side of the center. The endpoint differences for the actual shape have lengths $|u_j-u_i|$ and $|\bar z u_i-u_j|$, both positive and at most 2. Section 2 gives

$$
|v_j-v_i|\le1,\qquad|\bar z v_i-v_j|\le1 .
$$

If any edge vector is nonzero, take that edge first and multiply by a unit to make $v_0=1$. The only lattice points within distance 1 of all three points $0,1,\bar z$ are $0,1,\bar z$ themselves. No 1 can occur after a $\bar z$, since $|\bar z^2-1|=\sqrt3$. Thus at most one nondegenerate face meets any vertex, and that face has negative orientation and normalized area $-1/2$. Intervening zero vectors can leave no nondegenerate face at all. Since $A(f)=-1$, there are exactly two nondegenerate faces, and they share no vertex.

### Using all six edges at once

There is also an [alternative proof by projection onto two faces](../docs/review.en.md#two-faces).

For an edge $e$ of the icosahedron, set $x_e(t)=d_e(t)/d_e(\kappa)=\langle t,{h_e}\rangle$. Here $h_e$ is $g_e$ multiplied by $-\overline{(1+z)/d_e(\kappa)}$, and $A(h_e)=-3$.
For two edges with no common vertex, use two narrow strips to realize their endpoints as pairs 1, 2 and 3, 4 in the same star. For two edges sharing a vertex, place the base point on one side of the path formed by joining the edges to realize the pairs 1, 2 and 2, 3. In either case, cutting open the subtree lets us add the remaining paths through a single gap. The ratio is independent of the star, and by nondegeneracy so is its representing vector. From $G_n$ we get $\langle h_e,h_{e'}\rangle=0$ in the first case and a unit multiple of $1+z$ in the second.

Let $I$ be the set of six edges of the two faces and put $H=\sum_{e\in I}x_e(f)h_e$. On each negatively oriented face, the three ratios are $1,z^2,z^4$ multiplied by a unit common to that face. Thus $H\perp\kappa$. Also, $\langle f,H\rangle =6$. The real part of each nonzero cross term has absolute value at most $3/2$, so

$$
36=|\langle f,H\rangle |^2\le -A(H)\le 6\cdot3+2\cdot6\cdot3/2=36 .
$$

Consequently $f=-H/6$. For either face $F$, the three vertices opposite its edges in the neighboring faces are pairwise nonadjacent. Indeed, any two of them lie two steps apart in the pentagon around a vertex of $F$, and the icosahedron has no edge along a diagonal of this pentagon. Choose an opposite vertex that does not belong to the other nondegenerate face. Each edge $e'$ joining it to an endpoint of the corresponding edge meets just two edges in $I$, so $|x_{e'}(f)|\le2\sqrt3/6<1$. Both edge vectors therefore vanish. Closing the triangle forces the corresponding edge vector of $F$ to vanish as well, a contradiction. $\square$

<a name="sec-4"></a>

## 4. Branch areas and the period of six leaves

[Contents](#contents) · [日本語で読む](lower-bound.md#sec-4)

### Four positive definite matrices

We now relate our notation to the formulas in Section 4 of B. Place a block of $k=n+1$ consecutive leaves first, and set $d_i=q_{i+1}(\kappa)-q_i(\kappa)$ and $d=(d_1,\ldots,d_n)^T$. For $n=1,2,3,4$, the determinants of $G_n$ are $1,2/3,1/3,1/9$, respectively, so all four matrices are positive definite. Let $\lambda=1+z$ and put

$$
p=(\lambda G_n)^{-1}d,\qquad D_{n+1}=p^*G_np .
$$

Subtracting $\sum p_i g_i$ from the actual shape makes all the adjacent differences zero. The rotation of the whole branch is unchanged, and the new shape is orthogonal to every $g_i$. Thus $D_{n+1}$ is the area correction. The normalized area of the branch closed by a chord of length $h$ is

$$
-\frac{\cot(k\pi/6)}{2\sqrt3}h^2-D_k,\qquad D_1=0.
$$

Call $c\in\mathcal{E}^n$ a root if $c^*G_nc=1$. Lemma 1 of Sections 2–3 gives

$$
c^*d\ne0\qquad\text{for every root }c. \tag{I}
$$

Indeed, $\sum c_i g_i$ has area $-1$ and its inner product with the actual shape is $-\overline{c^*d/\lambda}$.

### When the motion is a translation

A loop around six leaves induces translation by $v=(1-z)\sum_{j=1}^6 z^{j-1}q_j(\kappa)\in\mathcal{E}$. Let $u$ be the shape with its first six coordinates equal to 1 and the rest equal to 0. Then $u\ne0$ and

$$
u=\sum_{i=1}^5 a_i g_i,\qquad a_i=-\bar z\sum_{j=0}^{i-1}\bar z^j,\qquad
\sum_{i=1}^5\overline{a_i}\,d_i=z^2 v .
$$

Since its first five differences vanish, $u\perp g_i\ (i\le5)$ and hence $A(u)=0$. Negative definiteness on $\kappa^\perp$ implies $v\ne0$. For the first four differences, we let $t\in\mathcal{E}$ vary freely and apply Lemma 1 to $\sum_{i=1}^4c_i g_i+tu$ to obtain

$$
c^*d\not\equiv0\pmod v\qquad\text{for every root }c\in\mathcal{E}^4. \tag{II}
$$

### Two and three leaves

We have $D_2=|d_1|^2/3\ge1/3$. If $D_3<1$, then $|d_i|^2\le3D_3$ and (I) imply that $d_1,d_2$ are units.

$$
2D_3=2+\tfrac23\Re\{(2-z)d_1\overline{d_2}\}.
$$

The correction term is negative only for $d_2/d_1=-1,z^2$, and in those cases the roots $(1,1),(1,\bar z)$, respectively, violate (I). Hence $D_3\ge1$.

<a name="sec-5"></a>

## 5. A four-coordinate model and a lemma on three numbers

[Contents](#contents) · [日本語で読む](lower-bound.md#sec-5)

Set $\omega=z^2,\ \eta=1+2\omega=\mathrm{i}\sqrt3$. Then $\mathcal{E}=\mathbb{Z}[\omega]$, and in $\mathcal{E}/(\eta)=\mathbb{F}_3$ we have $\omega=1$. Use the first $n$ of the following four columns to form a matrix $B_n$.

$$
b_1=\eta e_1,\qquad b_2=\bar z(1,1,1,0)^T,\qquad
b_3=z\eta e_2,\qquad b_4=(0,1,-1,1)^T .
$$

The identity $B_n^*B_n=3G_n$ follows because each column has squared length 3, adjacent columns have inner product $-(1+z)$ in the indicated order, and all other pairs are orthogonal. Writing $x=B_np,\ b=B_nc$, we have

$$
D_{n+1}=\tfrac13\left\lVert {x}\right\rVert ^2,\qquad c^*d=-\tfrac{\bar z}{\eta}\,b^*x,\qquad
c\text{ is a root}\ \Longleftrightarrow\ \left\lVert b\right\rVert ^2=3\quad(c\in\mathcal{E}^n).
$$

From now on take $n=3,4$. Let $C\subset\mathbb{F}_3^4$ be spanned by $(1,1,1,0),(0,1,-1,1)$. The inner products of the generators show that $C=C^\perp$. Up to sign, the eight nonzero codewords fall into four classes, each with a single zero in a different position.

$$
\begin{array}{c|l|l}
n & B_n\mathcal{E}^n & \text{For }d\in\mathcal{E}^n\text{, all possible }x\\\hline
3&x_4=0,\quad x_1\equiv x_2\equiv x_3&x_4=0,\quad x_1+x_2+x_3\equiv0\\
4&x\bmod\eta\in C&x\bmod\eta\in C
\end{array}
$$

In both columns $x\in\mathcal{E}^4$, and all congruences are modulo $\eta$. The middle column follows because in the first $n$ coordinates the given columns generate all the vectors $\eta e_i$. The right column is equivalent to $B_n^*x\in\eta\mathcal{E}^n$. The columns $b_1,b_3$ force $x_1,x_2$ to be integral, and the remaining columns yield the other integrality and congruence conditions in turn. Denote the lattice for four coordinates by $\Lambda$. The vectors $d$ correspond bijectively to the vectors $x$ in the right column.

**Lemma on three numbers.** Suppose nonzero $a_1,a_2,a_3\in\mathcal{E}$ satisfy $a_1+a_2+a_3\equiv0$ and
$\sum\mathrm{N}(a_j)<9$. Then we can make their sum zero by multiplying each term by one of $1,\omega,\omega^2$.

By $\mathrm{N}(m+n\omega)=m^2-mn+n^2$, the only norms from 1 through 6 are $1,3,4$. Every element of norm 3 is a unit multiple of $\eta$. Up to multiplication by a cube root of unity, the only elements of norm 1 or 4 with residue $+1$ are $1,-2$. If all three residues agree, a common choice of sign gives $(1,1,1)$ or $(1,1,-2)$ up to these factors and ordering, and the conclusion follows immediately. Otherwise the residues are $0,1,-1$. Up to an overall sign and cube roots of unity, the two terms with nonzero residues are $(1,-1)$ or $(1,2)$. In the first case we can form $1-\omega,1-\omega^2$, and in the second $1+2\omega,1+2\omega^2$. Each pair gives both signs of $\pm\eta$ up to cube roots of unity. We can therefore cancel the remaining term. $\square$

<a name="sec-6"></a>

## 6. Lower bounds for four and five leaves

[Contents](#contents) · [日本語で読む](lower-bound.md#sec-6)

### Four leaves

When $n=3$, each $b=\eta e_j$ for the first three coordinates is the image of a root, so (I) forces $x_1,x_2,x_3$ to be nonzero. If $D_4<3$, the sum of their norms is less than 9. By the lemma in the preceding section, we can multiply them by cube roots of unity to make their sum zero. The column formed by the conjugates of these cube roots, with a zero appended in the fourth coordinate, is also the image of a root. This would give $b^*x=0$, so

$$
\boxed{D_4\ge3}.
$$

### Making the residue zero with one reflection

When $n=4$, the root images in $\Lambda$, up to multiplication by units, consist of the four vectors $\eta e_j$ and the directions obtained from each nonzero codeword of $C$ by multiplying its three signs independently by cube roots of unity. There are $4\cdot 3^2=36$ directions of the latter kind. Indeed, the only ways for the norms to sum to 3 are $3$ and $1+1+1$.

For a root image $b$, use the unitary transformation

$$
R_b(x)=x+\frac{\omega-1}{3}\,b(b^*x)
=x- z b\,\frac{b^*x}{\eta}
$$

It multiplies the direction of $b$ by $\omega$ and fixes its orthogonal complement. Since $C=C^\perp$, we have $b^*x\in\eta\mathcal{E}$, so $R_b$ preserves $\Lambda$. Its cube is the identity, so it permutes the roots. Both (I) and (II) are preserved.

If $x\bmod\eta\ne0$, choose a root image with three nonzero coordinates such that $b\equiv x$. Choose an entry $b_j\ne0$, replace it by $\omega^t b_j$, and vary $t=0,1,2$. The residue of $b^*x/\eta$ takes all three values. Indeed, the residues of $(\omega^{-t}-1)/\eta$ are $0,1,-1$, respectively, and $\overline b_j x_j$ has nonzero residue. We can therefore arrange that $R_b(x)\equiv0$. If the residue was zero to begin with, no transformation is needed.

### Selecting three of the four coordinates

We may now assume $x=\eta y,\ y\in\mathcal{E}^4$. Each $y_j$ is nonzero, and $D_5=\sum_j\mathrm{N}(y_j)$.
In the two-dimensional space $C$, the single equation $s\cdot y=0\bmod\eta$ has a nonzero solution $s$. This $s$ has exactly three nonzero coordinates.

Lift the nonzero coordinates of $s$ to $\pm1$. If we could multiply the three corresponding terms $s_jy_j$ by cube roots of unity to obtain a zero sum, we would violate (I). By the lemma on three numbers, the sum of the norms of these three coordinates is at least 9. The remaining coordinate has norm at least 1, so

$$
\boxed{D_5\ge9+1=10}.
$$

<a name="sec-7"></a>

## 7. A direct proof of the rounding bound in eight dimensions

[Contents](#contents) · [日本語で読む](lower-bound.md#sec-7)

To study the period of six leaves, equip $\mathbb{C}^4$ with the real quadratic form

$$
Q(x)=\tfrac23\left\lVert {x}\right\rVert ^2
$$

With this normalization, $\Lambda$ from Section 5 is a model of $E_8$. We prove the property we need by a change of coordinates alone.

**Covering lemma.** For every $t\in\mathbb{C}^4$, we have $Q(t-\ell)\le1$ for some $\ell\in\Lambda$.

### Two classes of points with integer and half-integer coordinates

The columns of the following real matrix $T$ represent the four directions in $C$.

$$
T=\begin{pmatrix}
0&1&1&1\\
1&0&-1&1\\
-1&-1&0&1\\
1&-1&1&0
\end{pmatrix},\qquad T^TT=3I.
$$

For any $x$, choose real vectors $\alpha,\delta\in\mathbb{R}^4$ such that $x=(T\alpha+\eta\delta)/2$. Then

$$
x\in\Lambda\quad\Longleftrightarrow\quad
\alpha,\delta\in\mathbb{Z}^4,\qquad T\alpha\equiv\delta\pmod2 .
$$

Indeed, for $x=m+n\omega$ we have $\delta=n,\ \alpha=T^T(2m-n)/3$. If $x\in\Lambda$, then
$2m-n\equiv-(m+n)\bmod 3$ belongs to $C$, so self-orthogonality implies that $\alpha$ is integral. Conversely, the conditions on the right give an integral $m=(T\alpha+\delta)/2$, and $2(m+\delta)\equiv T\alpha\bmod3$ belongs to $C$.

For each $i$, take the two real coordinates $(\alpha_i+\delta_i)/2,(\alpha_i-\delta_i)/2$. The sum of the squares of these eight coordinates is $(|\alpha|^2+|\delta|^2)/2=Q(x)$. Modulo 2, every off-diagonal entry of $T$ is 1, so $\delta_i\equiv\sum\alpha_j-\alpha_i$. Thus the image of $\Lambda$ is the union of the following two sets.

- Points with integer coordinates whose sum is even.
- Points with half-integer coordinates ($\mathbb{Z}+1/2$) whose sum is odd.

For the converse, recover $\alpha_i,\delta_i$ by taking the sum and difference of each pair. Reversing the sign of one coordinate converts the second parity condition to the usual even-sum convention.

### Keeping the squared distance at most 1

Denote the distances from the coordinates of a point to the nearest integers by $r_i\le1/2$, and let $M=\max r_i$. If $\sum r_i\le2$, round to the nearest integers. If their sum is odd, round just one coordinate with maximal distance the other way. The squared distance is at most

$$
\sum r_i^2+1-2M\ \le\ M\sum r_i+1-2M\ \le\ 1
$$

If $\sum r_i>2$, the distances $1/2-r_i$ to the nearest half-integers sum to less than 2. The same procedure gives an odd sum. $\square$

<a name="sec-8"></a>

## 8. Ruling out short periods and settling the boundary case of norm 21

[Contents](#contents) · [日本語で読む](lower-bound.md#sec-8)

**Period lemma.** Every nonzero $v\in\mathcal{E}$ satisfying (II) has $|v|\ge5$.

### Reducing the sum of norms to 10

Use the model for $n=4$ in Section 5. Replacing $x$ by $x+v\ell$ with $\ell\in\Lambda$ changes $-\bar z b^*x/\eta$ by a multiple of $v$ for every root. Applying Section 7 to $-x/v$ gives

$$
Q(x+v\ell)\le\mathrm{N}(v).
$$

The new point still satisfies (II), hence also (I). Suppose $\mathrm{N}(v)<25$. Because $Q$ takes even integer values on $\Lambda$, Section 6 gives $20\le Q(x+v\ell)\le24$. On the other hand, the only value of
$\mathrm{N}(m+n\omega)=m^2-mn+n^2$ at least 20 and less than 25 is 21. Indeed, after multiplying by a unit, write $v=a+bz,\ a,b\ge0$. Then $a,b\le4$, and the only possibilities in this range are $(1,4),(4,1)$. Thus $Q=20$.

### Producing both classes of divisors

The transformations of Section 6 also preserve (II). Transform $x+v\ell$ into $\eta y$. Then $\sum\mathrm{N}(y_j)=10$. The three signed coordinates of Section 6 have norms summing to 9, and the remaining coordinate has norm 1. Up to a unit, the value tested by a root is $b^*y$. We can obtain sums of the three signed coordinates multiplied independently by cube roots of unity, as well as $\eta$ times any one coordinate.

$$
\begin{array}{ccc}
\text{Three norms}& \text{Signed representative}& \text{Two values from roots}\\\hline
(1,1,7)& (1,1,3+\omega)& 5+\omega,\quad\eta(3+\omega)=1+5\omega\\
(1,4,4)& (1,-2,-2)&1-4\omega,\quad 1-4\omega^2\\
(3,3,3)& \eta(1,1,-1)&\eta(2-\omega),\quad\eta(2-\omega^2)\\
\end{array}
$$

The table is exhaustive up to permutation, overall sign, multiplication of individual terms by cube roots of unity, and simultaneous conjugation. Indeed, in each of the first two rows the residues all agree. Up to multiplication by a cube root of unity, an element of residue 1 and norm 7 is $3+\omega$ or its conjugate. In the last row, three equal signs would allow a zero sum after multiplication by cube roots of unity, contrary to (I).

The two values in each row have norm 21 and are not unit multiples of one another. For example, we can identify which value belongs to the class of $1+4z$ and which to that of $4+z$ by multiplying by $z^j\ (0\le j<6)$. One must therefore be a unit multiple of $v$, contradicting (II). This proves $|v|\ge5$. $\square$

> Continue the proof with [Part B, §6](containers.en.md#sec-6). Section 9 below counts the equality cases independently of the geometric conclusion.

<a name="sec-9"></a>

## 9. Counting the equality cases without enumeration tables

[Contents](#contents) · [日本語で読む](lower-bound.md#sec-9)

This section counts sequences of differences $d$ satisfying (I). These counts do not enumerate actual nets. We count unit multiples separately.

### The 648 cases for four leaves

When $D_4=3$, the three coordinates in Section 5 have norms summing to 9. The same three rows as in Section 8 apply. In the first row, the term of norm 7 has length greater than 2, ruling out a zero sum. In the second row, the sum of the two terms of length 2 has length 2 or 4, again ruling out a zero sum. In the third row with mixed signs, the residues after division by $\eta$ have nonzero sum.

$$
\begin{array}{ccl}
\text{Norms}&\text{Count}&\text{Factors}\\\hline
(1,1,7)&3\cdot2\cdot2\cdot3^3=324&\text{Position of }7\text{, common sign, conjugate choice, phases}\\
(1,4,4)&3\cdot2\cdot3^3=162&\text{Position of }1\text{, common sign, phases}\\
(3,3,3)&6\cdot3^3=162&\text{Mixed sign patterns, phases}\\
\end{array}
$$

The total is $648$. This check suffices because the root images lie either along a single coordinate axis or in the directions obtained by multiplying the three entries above by cube roots of unity.

### The 155,520 cases for five leaves

Among the solutions with $D_5=10$, denote the number with $x\equiv0\bmod\eta$ by $A$ and the number of remaining solutions by $B$. When $x=\eta y$, the number of nonzero coordinates of $y\bmod\eta$ is either 4 or 1. Thus $y\bmod\eta\notin C=C^\perp$, so the equation $s\cdot y\equiv0$ determines exactly one direction of solutions $s\in C$. Conversely, choose one of the four directions, assign one of the 648 triples above to the corresponding three coordinates with signs adjusted accordingly, and take the remaining coordinate to be a unit. The residues rule out a zero sum in any other direction. Hence

$$
A=4\cdot648\cdot6=15552 .
$$

Choose one reflection $R_b$ from Section 6 for each of the 36 root directions with three nonzero coordinates. Starting at $x=\eta y$, all but the nine belonging to the unique direction just identified take the point to a nonzero residue, giving 27 choices. Conversely, starting from a point with nonzero residue, only the nine directions matching that residue can take it to zero residue under $R_b^{-1}$. Exactly three of them do so. Indeed, fixing the phase of one coordinate and varying that of another makes the coefficient take all three values modulo $\eta$, just as in Section 6.

$$
27A=3B,\qquad A+B=155520 .
$$

This calculation recovers both counts in the review without using the free action of the reflection group on regular points or a classification of its orbits.

<a name="sec-10"></a>

## 10. From the bounds to the smallest enclosing disk and square

[Contents](#contents) · [日本語で読む](lower-bound.md#sec-10)

By Section 1 of B, we can study the lower bounds by treating the cuts as a trivalent tree with 12 leaves. In the approximation argument we enlarge the container slightly, fix the tree type, and take limits of the marked points. By Section 6 of B, if no edge divides the leaves into two sets of six, only the following three types of central branching are possible. Writing $\mathcal Q$ for the area term, we reproduce the table from that section.

$$
\begin{array}{cccc}
\text{Type}&\text{Lower bound on }\mathcal Q& \text{Upper bound on }\mathcal Q/R^2&\text{Upper bound on }\mathcal Q/S^2\\\hline
(4,4,4)&19&3&2/3+1/\sqrt3\\
(5,4,3)&24&2+\sqrt3&7/6+1/\sqrt3\\
(5,5,2)&91/3&(1+2/\sqrt3)^2&2\\
\end{array}
$$

The lower bounds in the first numerical column follow from Sections 4 and 6 of this paper. Every row gives $R>5/2,\ S>\sqrt{13}$.

### Where the length bound of 5 enters

If there is a central edge dividing the leaves into two sets of six, the distance between its two copies is at least 5 by Section 8. This implies $R\ge5/2$. Now set $L=(5+3\sqrt3)/(2\sqrt2)$ and assume $S\le L$.
Since $25\le\mathrm{N}(v)\le 2L^2<26$, we have $\mathrm{N}(v)=25$. The congruence $a^2+ab+b^2\equiv0\bmod5$ forces both $a,b$ to be multiples of 5, so we can rotate to make $v=5$.

In the projection estimate in Section 7 of B, the contributions $J_1,J_2$ from the two ends sum to 10. At each end, the three possible splits $1+5,2+4,3+3$ of the six leaves give the respective bounds $J_j<3.43,4.36,5.57$. Both ends must therefore have a $3+3$ split. Denote two of the marked points at each end by $X_j\pm5/2$ and the third by $B_j$. The second end has been rotated by a half-turn.

### Rounding up from 14 to 15

A loop around three leaves induces a half-turn. As in Section 8 of B, $W=X_1+B_1+X_2+B_2\in\mathcal{E}$. We have

$$
-5\,\Im W/\sqrt3=10+\sum_{i=1}^4D_3^{(i)}\ge14 .
$$

The left-hand side is an integer multiple of $5/2$, so it is at least 15. Moreover, $|W|<\sqrt{28}$ implies $W=-3\sqrt3\,\mathrm{i}$.
Taking the axes of the square to be $(c,s),(-s,c)$ with $c\ge s\ge0$, we get $2S\ge 5s+3\sqrt3 c$.
On $1/\sqrt2\le c\le L/5$, the right-hand side is a strictly concave function of $c$. Comparing the endpoint values gives $S\ge L$.

Together with the geometric reduction in B, this proves both lower bounds. For explicit cuts attaining equality, see Sections 9 and 10 of B. The earlier checks, no longer needed for the lower bounds, can serve as independent cross-checks.
