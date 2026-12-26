[日本語](period-five.md) · **English**

# Equality conditions for period five

[Research overview](../README.en.md) · [Sections 5–8 of the revised proof](../manuscripts/lower-bound.en.md#sec-5) · [Independent check of the regular classes](../checks/independent/verify_ico_period5.py)

Supplement to the revised proof for nets of the regular icosahedron · December 26, 2026

## Main result

When the period of six leaves has minimum length, we can rotate to make $v=5$. In this case every congruence class satisfying condition (II) of the revised proof has **exactly five representatives** attaining the lower bound on the five-leaf correction $D_5=10$. These five points form a regular 4-simplex with centroid at the origin. Doubling the class gives a second regular 4-simplex in a four-dimensional subspace orthogonal to the first.

The proof requires neither the order of a group nor an exhaustive enumeration of lattice points. Only the final counting corollary uses the count of 155,520 from the revised proof.

Here a representative is a lattice vector corresponding to a sequence of differences. We make no assumption that changing representatives amounts to deforming the same cut or passing from one nonoverlapping net to another.

## 1. Formulating the problem in lattice terms

As in Sections 5–8 of the revised proof, set

$$
\omega=e^{2\pi i/3},\quad \eta=1+2\omega,\quad
E=\mathbb Z[\omega],\quad
C=\langle (1,1,1,0),(0,1,-1,1)\rangle_{\mathbb F_3},
$$

$$
\Lambda=\{x\in E^4:x\bmod\eta\in C\},\qquad
Q(x)=\tfrac23 x^*x,\qquad
(x,y)=\tfrac23\operatorname{Re}(x^*y)
$$

Here $(x,y)$ is a real inner product, and $D_5=Q(x)/2$. The roots are the solutions of $Q(b)=2$ with $b\in\Lambda$. Since $C=C^\perp$, we have $b^*x/\eta\in E$.

- Condition (I) requires $b^*x/\eta\ne0$ for every root.
- Condition (II) requires $b^*x/\eta\not\equiv0\pmod{5E}$ for every root.

The latter depends only on $a=[x]\in\Lambda/5\Lambda$. We call a class satisfying this condition regular. Multiplication by any integer nonzero modulo 5 preserves regularity.

We use three facts from the revised proof.

1. Condition (I) implies $Q(x)\ge20$. In the equality case, the transformations of Section 6 allow us to write $x=\eta y$. The norms of three suitably chosen signed coordinates then form one of the triples $(1,1,7),(1,4,4),(3,3,3)$, and the remaining coordinate has norm 1.
2. The lattice $\Lambda$ is even with respect to $Q$, and every point in the ambient real space lies within distance 1 of a lattice point.
3. In the real coordinates of Section 7, $\Lambda$ is the union of the integer vectors with even coordinate sum and the half-integer vectors with odd coordinate sum. The form $Q$ becomes the ordinary sum of squares.

## 2. Rounding a class and its double simultaneously

**Lemma.** In any regular class $a$, the minimum value of $Q$ is 20.

Applying the covering lemma to $-x/5$ gives a point in $a$ with $Q\le25$. Every representative satisfies (I), so the minimum $m(a)$ is one of $20,22,24$. We now use the fact that $2a$ is also regular. Since inner products in the lattice are integral, we have

$$
Q(x+5\ell)=Q(x)+10(x,\ell)+25Q(\ell),\qquad
m(2a)\equiv4m(a)\pmod5.
$$

The candidate residues are $\{0,2,4\}$, and multiplying them by 4 gives $\{0,3,1\}$. Only 0 occurs in both sets, so $m(a)=m(2a)=20$. $\square$

Thus every representative of a regular class satisfies $D_5\equiv 0\pmod5$. In particular, if the five-leaf correction exceeds 10, it must be at least 15. This congruence applies only when condition (II) holds for the same six-leaf period.

## 3. There are five shortest vectors

Let the set of shortest vectors in $a$ be $P(a)$. For distinct $x,x'\in P(a)$, the value $Q(x-x')$ is a positive multiple of 50 and is at most 80 by the triangle inequality. Hence

$$
Q(x-x')=50,\qquad (x,x')=-5.
$$

The sum of $m$ such vectors has squared length $20m-5m(m-1)=5m(5-m)$, so there are at most five.

**Attaining the bound of five.** Fix one shortest vector $x$. Every other shortest vector has the form $x-5r$, where $r$ is a root satisfying $(x,r)=5$, and the converse holds. Moreover, every root must satisfy $(x,r)\le5$. Otherwise $Q(x-5r)=70-10(x,r)<20$.

Pass to the eight real coordinates. An integer root has two nonzero coordinates, each equal to $\pm1$. A half-integer root has all coordinates equal to $\pm1/2$ with an odd number of minus signs.

If $x$ has half-integer coordinates, we can choose a half-integer root $r$ for which $(x,r)$ is odd. Indeed, start with any half-integer root $(\epsilon_i/2)$ and choose two of the $\epsilon_i x_i$ that are congruent modulo 2. There are only two possible residues, $1/2,3/2$. Reversing the two corresponding signs changes the inner product by an odd integer. Use the root giving the odd inner product to apply the reflection $t\mapsto t-(t,r)r$. This takes $x$ to an integer vector. Since the reflection is a lattice isometry, we may use it to count roots with a given real inner product. It need not preserve the complex structure.

In integer coordinates we have $Q(x)=20$, and the two largest absolute values sum to at most 5. The latter follows from the bound on inner products with integer roots supported on those two coordinates. In particular, $(4,2)$ and $(3,3,1,1)$ are excluded. The table lists the absolute values in decreasing order, omitting zeros. If the largest is 4, all the others are at most 1. If it is 3, they are at most 2. If it is 2, the sum of squares and the number of coordinates leave only the last two rows.

| Absolute values | Integer roots with inner product 5 | Half-integer roots with inner product 5 |
|---|---:|---:|
| $4,1,1,1,1$ | 4 | 0 |
| $3,2,2,1,1,1$ | 2 | 2 |
| $2,2,2,2,2$ | 0 | 4 |
| $2,2,2,2,1,1,1,1$ | 0 | 4 |

In the second and third rows, match the signs on the nonzero coordinates and use the signs on the zero coordinates to obtain the required parity. In the last row, a half-integer root matching all the signs would give inner product 6, contradicting minimality. Thus a complete match has the wrong parity. Reversing just one sign at any coordinate of absolute value 1 then gives a root with inner product 5.

Every row gives four roots. Together with $x$, the corresponding shortest vectors give five points with sum zero. Writing $J$ for the all-ones matrix, their Gram matrix is $25I-5J$. It has rank 4, so these points form a regular 4-simplex. $\square$

## 4. Orthogonality to the doubled class

For $x\in P(a), y\in P(2a)$, we have $y-2x\in5\Lambda$, so

$$
100-4(x,y)=Q(y-2x)\in50\mathbb Z.
$$

Thus $(x,y)$ is a multiple of 25. Its absolute value is at most 20, so it vanishes. The two four-dimensional subspaces are orthogonal and together span the full eight-dimensional real space.

This also determines a sublattice. Write $P(a)=\{x_0,\ldots,x_4\}$ and take the vectors $(x_i-x_0)/5$ for $1\le i\le4$. Their Gram matrix has diagonal entries 2 and off-diagonal entries 1, just as for a standard basis of $A_4$. From $P(2a)$ we similarly obtain a second copy of $A_4$. Their direct sum equals

$$
M_a=\{\ell\in\Lambda:(x_0,\ell)\equiv0\pmod5\}
$$

Indeed, the inner product of each generator with $x_0$ is $-5$ or 0. The Gram determinant of the direct sum is $5^2$. The covolume of $\Lambda$ is 1, since the lattice of integer vectors with even sum has covolume 2 and the remaining points form one coset of it. Thus the direct sum has index 5. Moreover, $\Lambda$ is self-dual because it is integral and has covolume 1. Since $a\ne0$, it follows that $M_a$ also has index 5.

## 5. The converse and the counting corollary

**Lemma.** Every point satisfying (I) with $Q=20$ is regular modulo 5.

For the three types in Section 1, write $x=\eta y$. The quantity to test is $b^*y$. By Cauchy–Schwarz, $|b^*y|^2\le3\cdot10=30$, so under (I) a multiple of 5 must have absolute value 5. For a coordinate root, the squared absolute value is at most 21. It remains to consider roots with three nonzero coordinates.

- For $(1,1,7,1)$ the sum of the lengths is at most $2+\sqrt7<5$.
- For $(3,3,3,1)$ a sum involving a term of length 1 has absolute value at most $1+2\sqrt3<5$. Otherwise all terms are multiples of $\eta$, so the sum cannot have norm 25.
- For $(1,4,4,1)$ the absolute value can reach 5 only if both terms of length 2 occur and all three terms point in the same direction. Let $s$ be the codeword chosen in Section 6 of the revised proof. On the support of $s$, the three terms have the same nonzero residue modulo $\eta$, so their sum is a multiple of $\eta$. Let $t$ be a codeword with a different support containing both terms of length 2. Then $s\cdot t=0$, and the supports intersect in precisely those two positions. Thus the signs agree in one position and differ in the other, so the two terms of length 2 have different residues modulo $\eta$. Multiplication by cube roots of unity preserves these residues. Two terms of equal length pointing in the same direction would have to be equal, which is impossible.

This proves the converse. $\square$

Using the count in Section 9 of the revised proof, we find that the number of regular classes is

$$
155\,520/5=31\,104.
$$

Furthermore, $M_a$ is the same for the four integer multiples $a,2a,3a,4a$ modulo 5. By nondegeneracy of the inner product, only these four classes give the same kernel. We therefore obtain **7,776 distinct sublattices**.

These are precisely the sublattices of $\Lambda$ isometric to $A_4\oplus A_4$ with the following property. For every root $b$, at least one of $b,\omega b$ lies outside the sublattice. Indeed, any sublattice of this type has index 5, so it is the preimage $M_a$ of a hyperplane modulo 5. Put $u=b^*x_0$. The real inner products with $b,\omega b$ are $\tfrac13\operatorname{Tr}(u),\tfrac13\operatorname{Tr}(\bar\omega u)$. In the basis $1,\omega$, the coefficient matrix is $\tfrac13\left(\begin{smallmatrix}2&-1\\-1&2\end{smallmatrix}\right)$, which is invertible modulo 5. Hence both roots lie in the kernel if and only if $u\equiv0\bmod5$, precisely a violation of (II).

This count is for the fixed lattice and complex structure. We make no claim here to classify geometrically realizable nets or to establish priority for a result in lattice theory.
