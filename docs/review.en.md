[日本語](review.md) · **English**

# Nets of the regular icosahedron — A review and a shorter proof for §3 of the revision

[Project overview](../README.en.md) · [Revision](../manuscripts/lower-bound.en.md) · [Relevant sections of Part B](../manuscripts/containers.en.md)

Review notes, 26 December 2026. Section numbers follow the respective manuscripts.

## What the arguments establish

We consider nets that use the entire surface of a unit-edge regular icosahedron exactly once. Cuts across faces and boundary contacts are allowed. The interior must be connected and free of overlap. In our assessment, §§1–8 of the revision together with §§1 and 6–8 of Part B establish the following two **lower bounds** without the high-dimensional enumeration of integer points used in the earlier manuscript.

$$
R\ge\frac52,\qquad S\ge L_*=\frac{5+3\sqrt3}{2\sqrt2}.
$$

A net made from 22 pieces attains the disk bound, and a 42-gon attains the square bound. Both passed the coordinate and gluing checks. The first leaves 18 faces intact and bisects the other two. The topological identification of the second uses the covering argument in §10 of Part B.

A particularly strong conclusion is that **every** net attaining the square bound reaches two opposite corners of the square. If both corners belong to the closure of the net, the radius of any enclosing disk is at least half the diagonal, and the circumscribed disk of the square suffices. Thus

$$
S=L_*\quad\Longrightarrow\quad R=\frac{5+3\sqrt3}{4}>\frac52.
$$

Section 10A of Part B considers the converse question. In a disk of minimum radius, the closure of the net contains the endpoints of two diameters meeting at 60 degrees. The minimum square side length attainable under this disk constraint therefore rises to $5\sqrt3/2$.

**Structure at period 5.** The 155,520 sequences of differences counted in the revision fall into 31,104 regular classes of period 5, with five sequences per class. The five representatives form a regular 4-simplex. Doubling the class gives a second regular 4-simplex in an orthogonal subspace. Moreover, under (II), $D_5$ is a multiple of 5. The [addendum](period-five.en.md) gives a proof by hand and explains when it applies. The lower bounds themselves do not depend on the addendum.

## 1. Stars and endpoint differences along arcs

**An assumption worth stating explicitly.** Take the paths of a star to be simple polygonal arcs whose interiors contain no vertices and which meet only at the base point. The calculation takes place after the approximation by a finite tree in §1 of Part B. The original net need not have finitely many cuts.

**Choice of lift.** Fix an orientation of the arc and use the same lift to compare the endpoint differences for $f,\kappa$. The character giving the rotational part is the same for all shapes. Changing the lift multiplies both differences by the same unit, so their ratio is well defined whenever the difference for the actual shape is nonzero. The exposition should distinguish moving the base point by transport along a common path from replacing the star itself by a sequence of adjacent exchanges.

**Can a single star accommodate two edges?** For two edges of the icosahedron with no common vertex, route paths from the base point into two disjoint narrow strips. Within each strip, split the paths toward the two ends of the edge, giving paths 1 and 2 in one strip and 3 and 4 in the other. If the common vertex is $b$ and the edges are $ab,bc$, choose a point close to $b$ on one side of the polygonal chain as the base point $o$. Draw three paths so that $aob,boc$ are homotopic to the respective edges with endpoints fixed. If the order is reversed, interchange the roles of the two edges. In the disk obtained by cutting along this subtree, add the remaining paths from a single corner at the base point.

Since $G_n$ is tridiagonal, the representing vectors of disjoint edges have inner product zero. For edges sharing a vertex, their inner product is, up to a unit, $3/(1+z)=1+\bar z$, itself a unit multiple of $1+z$. The representing vector of the ratio is unique because the area form on the full space is nondegenerate.

## 2. Edges with zero image and the contradiction from two faces

Start with an edge whose image is nonzero and normalize so that $v_0=1$. Then $v_5=\bar z$. By the two detour conditions, deleting all zeros leaves a sequence of 1s followed by copies of $\bar z$. The transition between these two values gives one negatively oriented face precisely when the two entries are adjacent in the original sequence. A vertex at which all entries vanish has no incident nondegenerate face. Thus each vertex belongs to at most one nondegenerate face, and $A(f)=-1$ implies that there are exactly two such faces. They share no vertex.

The six-edge argument in the manuscript also works. On each face the three ratios form the set $\{1,z^2,z^4\}$ multiplied by a common unit, so $H\perp\kappa$. Equality holds in the negative definite space, and $\langle f,H\rangle=6$ gives the coefficient $-1/6$. The vanishing of the differences along the two outer edges leads to the claimed contradiction.

<a name="two-faces"></a>

### A shorter proof by projection onto two faces

The following argument can replace the entire passage on using all six edges at once. As in the manuscript, the inner product is linear in its first argument.

Take two negatively oriented faces with no common vertex. From a common base point outside both faces, draw two paths, disjoint except at the base point, into the respective face interiors, crossing edges at interior points. In each face, branch radially toward its three vertices. Separate any shared portions of the paths by running them parallel to one another in a narrow strip. Add the remaining paths through a single gap outside both groups. Paths 1–3 and 4–6 of the star now end at the vertices of the two respective faces in clockwise order. Within each group, the path endpoints correspond to the vertices of a single lift of the face.

Write $d_i(t)=q_{i+1}(t)-q_i(t)$. For $i=1,4$, the actual shape gives a clockwise equilateral triangle, whereas the image under $f$ is a unit equilateral triangle with the opposite orientation. Hence

$$
d_{i+1}(\kappa)=-z\,d_i(\kappa),\qquad
u_i=d_i(f),\quad |u_i|=1,\qquad d_{i+1}(f)=z^2u_i .
$$

Set

$$
w_i=\frac{u_i}{2}(g_i+z g_{i+1}).
$$

The three coordinates are $\tfrac{u_i}{2}(-z,2-z,z)$, so the consecutive differences are $u_i,z^2u_i$. Moreover,

$$
\langle t,w_i\rangle=
-\frac{\overline{u_i}}{2(1+z)}
  \bigl(d_i(t)+\bar z\,d_{i+1}(t)\bigr).
$$

Thus $w_i\perp\kappa$ and $A(w_i)=\langle f,w_i\rangle=-1/2$. The two blocks are orthogonal by the form of $G_{10}$. Hence

$$
h=f-w_1-w_4\in\kappa^\perp,\qquad
A(h)=-1+\tfrac12+\tfrac12=0.
$$

Negative definiteness gives $h=0$. But for $w_1+w_4$, subtracting the seventh coordinate from the first gives $-zu_1/2$. The triangular lattice has no element of absolute value $1/2$. Since translation leaves this coordinate difference unchanged, this contradicts the assumption that $f$ is an integral shape. $\square$

This proof dispenses with three steps in the original argument. It requires no estimate of the inner product for two edges sharing a vertex, no analysis of equality for all six edges at once, and no information about adjacency among the three opposite vertices.

## 3. Area corrections for branches, rounding and periods

The review found no invalid implication in §§4–9 of the revision that would overturn the conclusions. Making the following points explicit would clarify how the steps of the proof depend on one another.

| Section | Points checked |
|---|---|
| §4 | The first five differences of the six-leaf vector $u$ vanish, so it is isotropic. The fact that $u\ne0$ and the negative definiteness of $\kappa^\perp$ rule out a zero period. Adding $tu$ preserves integrality because $a_5=1$. |
| §5 | First deduce integrality of the coordinates from $B_n^*x\in\eta E^n$. In four coordinates, orthogonality to the two generating codewords characterizes the lattice itself because $C=C^\perp$. In the lemma on three numbers, if all residues vanish, the sum of the norms is at least 9, outside the range of the lemma. |
| §6 | Choose $b\equiv x$. Since $-z\equiv1\bmod\eta$, choosing $b^*x/\eta\equiv-1$ makes the residue vanish in one step. The reflection preserves regularity because it permutes the roots. |
| §7 | The half-integer coordinates have odd sum. If the sum of the distances to the nearest integers exceeds 2, the sum of the distances to the nearest half-integers is less than 2. In either case, rounding the coordinate with the largest error in the opposite direction has the same upper bound on cost. |
| §8 | We have $20\le Q\le N(v)<25$, and $Q$ is even. The only triangular lattice norm in this range is 21, so $Q=20$. Each row of the table gives representatives of both classes of norm 21 up to multiplication by units. Conjugation can interchange the classes without affecting the argument. |
| §9 | The inverse is $R_b^{-1}x=x+\bar z b(b^*x/\eta)$. For $b\equiv x$, choose $+1$ as the residue of the coefficient. The freedom to vary the phases gives exactly three of the nine directions, so $27A=3B$. |

The independent integer enumeration first generated candidates with all coordinates nonzero and then tested each candidate against every root direction. It did not use double counting via reflections.

| Condition | Candidates checked | Satisfying (I) |
|---|---:|---:|
| $D_4=3$ | 702 | 648 |
| $D_5=10$ | 252,720 | 155,520 |

Of the sequences passing (I) in the second row, 15,552 had zero residue modulo $\eta$. For each of the 155,520 sequences, inner products with roots realized both classes of norm 21 up to multiplication by units. The counts distinguish the order of the differences and count unit multiples separately.

## 4. How the argument connects to Part B and what was checked

**Approximation and limits.** Section 1 of Part B requires a single-valued local isometry on $U$. Even if an approximation overlaps itself, the lower bounds use only the marked points and the signed area. When treating the two containers simultaneously, take limits of the marked points along a single subsequence. The contact points obtained in the equality case belong to the closure of the net.

**Projection bounds for the containers.** The table in §6 of Part B excludes the three types without a central edge. When a central edge exists, $|v|\ge5$ gives the disk bound. For the square, the additional assumption $S\le L_*$ forces $|v|=5$. The numerical bound in §7 of Part B follows from the single estimate

$$
|X|\le|X_a|+|X_b|\le\frac{2L-5(c+s)}{2}
  <\frac{2\cdot3.605-5\cdot1.413}{2}<0.073.
$$

Both ends must have a $3+3$ split. The lattice condition in §8 rounds the lower bound of 14 up to 15. The comparison at the right endpoint for the concave function reduces to

$$
25-\{25+(10-3\sqrt3)^2\}(L_*/5)^2
=\frac{12}{25(26+15\sqrt3)}>0
$$

**Attaining the bounds.** The code section of the supplied compilation did not include the file named in Part B for checking the square construction. An independent check using integer arithmetic was therefore developed from the coordinate table. It verified that all 819 pairs of nonadjacent edges are disjoint. It also checked the area $5\sqrt3$, containment in the square, the positions of the 16 lattice points in the square, the 21 edge pairings, the 12 leaves and the 10 triples. Around each triple the product of the rotations is the identity. Since the angle sums across all triples total $3600^\circ$, each triple contributes $360^\circ$. To explain why paired edges continue to coincide all the way to their endpoints, it would help to state that the open edges contain no lattice points and that a geodesic is uniquely determined by its starting point and initial direction. The conclusion that the covering has one sheet depends on this geometric argument.

**Supplement D.** The supplied checks were rerun and their output reviewed, including the results for M1 and M2, pruning certificates, endpoints, bounds on width from supporting lines, and local deformations. This review did not independently rederive the proofs by hand for all intervals in Supplement D. In particular, part of $r_{\rm A}<r<r_0$ remains unresolved outside a left neighborhood of $r_0$. The qualification “at least two jumps” is therefore important.

## 5. Prospects for a paper

The regular icosahedron alone appears to warrant a separate paper. Its central results would be the two exact optima when cuts may run freely across faces, the impossibility of attaining both with the same net, and the equality conditions in both directions. The proof by hand shows how the local orientations of triangles rule out certain lattice configurations, forcing the six-leaf period to have length at least 5. The equality counts and the addendum on reduction modulo 5 could go in an appendix. Once verification is complete, the jumps and local minima of Supplement D could form a second topic.

The literature examined in this review yielded no earlier proof of both optima and the equality conditions under the same assumptions on unrestricted cuts. The search may be incomplete. The review cannot establish priority for the individual lattice lemmas or predict the outcome of peer review.

- In [*柏拉圖送禮*](https://twsf.ntsec.gov.tw/activity/race-1/47/pdf/030412.pdf#page=30), 陳柏勳, 趙千嫣, 劉威傑 and 刁珮茹 study the smallest square that can wrap a regular polyhedron. Their approach restricts how the surface may be partitioned. In their closing discussion of results and future work, they list partitions of the regular icosahedron, extension to arbitrary partitions, and other paper shapes including disks as topics for further investigation. Their motivation is close to that of the present problem.
- Akiyama, Chen, Nakamura and Ruiz discuss the connection between perimeter-minimizing cuts and Steiner trees in [*Minimum Perimeter Developments of the Platonic Solids*](https://thaijmath.com/index.php/thaijmath/article/view/278). Stating the difference in objective functions would clarify how the two problems relate.
- Cousin and Moussard discuss $G_{32}$ and classify intersections of reflecting hyperplanes in [Propositions 5.4.2 and 5.4.7](https://arxiv.org/pdf/1604.04234#page=34). In those propositions, *lattice* refers to the lattice of intersections. The revision is therefore right to identify its integral lattice explicitly in coordinates.

## Reproducibility

The [instructions, scope and reference output](../checks/README.en.md) cover the 11 supplied checks and the four independent checks. For Supplement D, see the [results and remaining open interval](tradeoff.en.md) and the [full proofs](../manuscripts/jumps.en.md).
