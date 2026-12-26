[日本語](jumps.md) · **English**

# Two jumps in the disk–square tradeoff for nets of the regular icosahedron

[Overview](../README.en.md) · [Results and the unresolved interval](../docs/tradeoff.en.md) · [Geometric reduction in Part B](containers.en.md)

<a name="contents"></a>

<details>
<summary>Contents</summary>

- [0  Solved and unresolved intervals](#sec-0)
- [1  Results from the earlier paper and the lattice condition](#sec-1)
- [L1  A one-to-five split at one end](#sec-l1)
- [L2  Two-to-four splits with the same orientation at both ends](#sec-l2)
- [L3  Recutting just two triangles](#sec-l3)
- [M1  A lower bound for a two-to-four split paired with a three-to-three split](#sec-m1)
- [M2  Combining two lower bounds from projections](#sec-m2)
- [B1  The first radius allowing oppositely oriented two-to-four splits](#sec-b1)
- [B2  Examining the first split of a four-leaf branch](#sec-b2)
- [C1  A quadratic equation for the candidate left-hand limit](#sec-c1)
- [C2  Assembling the four branches and moving them inside the disk](#sec-c2)
- [A1  The size of the first jump](#sec-a1)
- [D1  A lower bound for the left-hand limit at the second jump](#sec-d1)
- [D2  Completing the proof by splitting the orientations into three intervals](#sec-d2)
- [G1  An exact formula immediately to the left of the jump](#sec-g1)
- [R1  The optimal square reverses its direction of rotation once as the radius increases](#sec-r1)
- [R2  Constraints that hold even when the disk and square have different centers](#sec-r2)
- [R3  Minimizing the maximum of three projections](#sec-r3)
- [R4  The remaining slopes and two constructions attaining the bound](#sec-r4)
- [2  Two local minima and a switch at which the value is continuous](#sec-2)

</details>

This version brings together the text and formulas of Supplement D section by section. For references to Sections 4–5 of Part B, use [Sections 4–8 of the revised proof](lower-bound.en.md#sec-4). Captions that depend on figures in the original manuscript have been omitted. The verification scripts cited throughout are in [checks/supplied](../checks/supplied).

Unfold a regular icosahedron of unit edge length into a single piece. Cuts may pass through the interiors of faces. The interior of the net must be connected and free of overlap, though the cut edges may touch. For a given net $N$, let $R(N)$ be the radius of the smallest enclosing disk and $S(N)$ the side length of the smallest enclosing square. The two containers can be positioned and oriented independently.

**Main theorem.** To measure how much smaller a square will suffice when we relax the bound on the radius slightly, define

$$
\Phi(r)=\inf\{S(N):R(N)\le r\}
$$

The function $\Phi$ has at least two jumps. At each of the two radii in the table, we determine both the left-hand limit and the function value exactly. In each case a net attains the value at the jump.

$$
\begin{array}{ccrrr}
& r &\Phi(r^-)& \Phi(r)&\text{Drop}\\\hline
r_{\mathrm{A}} & 2.500373109 & 4.308023644 & 4.123543725 & 0.184479919\\
r_0 & 2.501851166 & 4.085171367 & 3.671616669 & 0.413554698\\
\end{array}
$$

The table gives values to nine decimal places. Sections L2, C1, A1 and R1 give exact formulas.

### What changes at a jump?

View the cuts as a tree. The central edge divides the 12 vertices into two groups of six. The possible configurations change discretely with the way the six leaves at each end split between the two branches. At the first jump, the split is $2+4$ at one end and $4+2$ at the other. At the second jump, both ends split as $3+3$.

The earlier paper gave a lower bound of $0.078$ for the size of the second jump. Here we determine the left-hand limit by tracking the six central marked points and the first point at which a branch enclosing four leaves splits. We also determine the location and size of the earlier jump.

This is a supplement to *The Smallest Disks and Squares Containing Nets of the Regular Icosahedron and the Right Square Prism*. We retain the section numbering of the earlier paper and sharpen the estimate it gave in Section 10B for the second jump. This research draft includes proofs and data for verification and has yet to undergo peer review.

<a name="sec-0"></a>

## 0. Solved and unresolved intervals

[Contents](#contents) · [日本語で読む](jumps.md#sec-0)

Let $a=5/2,\ H=3\sqrt3/2$ and introduce the constants

$$
\begin{aligned}
T_{\mathrm{A}}&=\tfrac12\sqrt{303}-5\sqrt3,\quad
r_{\mathrm{A}}=\sqrt{a^2+T_{\mathrm{A}}^2},&
r_0&=\frac{13}{3\sqrt3},\quad t_0=\frac{\sqrt3}{18},\\
r_1&=\sqrt{1013/52-15\sqrt3/2},&
R_*&=\frac{a+H}2 .
\end{aligned}
$$

The function $\Phi$ is nonincreasing. The smallest possible radius is $a$, and $R_*$ is the radius required by a net that fits in the smallest possible square. We have $r_0+t_0=H$ and $r_0^2=a^2+t_0^2$.

### Exact results

- For $a\le r<r_{\mathrm{A}}$, the function equals $S_{22}(\sqrt{r^2-a^2})$ from Section L2. Section B1 locates the first jump, and Section A1 gives the value there.
- For $r_{\mathrm{A}}<r<r_0$, we have $4.085171367\ldots\le\Phi(r)\le4.123543725\ldots$. The analytic formula in Section G1 holds immediately to the left of the second jump. We have no formula covering this entire intermediate interval.
- For $r_0\le r\le R_*$, the two formulas in Section R1 determine the function throughout. At $r_1\simeq2.547624025$, we have $\Phi(r_1)=\sqrt{13}$, and the optimal angle of the square begins to change in the opposite direction.
- For $r\ge R_*$, the earlier paper shows that $\Phi(r)=\sqrt2 R_*=(5+3\sqrt3)/(2\sqrt2)$ is constant.

**Open question.** Are there other discontinuities between these two jumps? By monotonicity, the sum of the sizes of all intervening jumps is at most $4.123543725\ldots-4.085171367\ldots<0.03838$.

<a name="sec-1"></a>

## 1. Results from the earlier paper and the lattice condition

[Contents](#contents) · [日本語で読む](jumps.md#sec-1)

### Six marked points in both containers

Let $z=(1+\mathrm{i}\sqrt3)/2,\ \mathcal{E}=\mathbb{Z}[z]$. References such as “Section 7” use the section numbers of the earlier paper.
By the approximation argument in Section 1, it suffices to track 42 marked points on the boundary, the images of the branch points and leaves of the cut tree. They may coincide in the limit, but they remain in both containers. The planar coordinates of the leaves corresponding to vertices lie in a common lattice $o+\mathcal{E}$.

Assume either $r\le r_0$ or $r\le R_*,\ S\le L_0:=\sqrt2(a+t_0)$. In each row of the table in Section 6, both $Mr_0^2$ and $TL_0^2$ are strictly below the lower bound for $Q$ in that row. Thus there is a central edge dividing the leaves into two groups of six. The period $v$ from Sections 4–8 of the revised proof satisfies $25\le |v|^2\le4R_*^2<26$. As in Section 7, we may rotate the lattice so that $v=5$.

$$
A_j=X_j-a,\qquad C_j=X_j+a,\qquad
\text{Boundary order}\quad A_1,\ B_1,\ C_1,\ -A_2,\ -B_2,\ -C_2 .
$$

We have rotated the second half by a half-turn to use the same notation for both halves. The branch from $A_j$ to $B_j$ encloses $k_j$ leaves, and the branch from $B_j$ to $C_j$ encloses $6-k_j$ leaves. Exchanging the ends and reflecting allow us to interchange the entries of $(k_1,k_2)$ or apply $k_j\mapsto6-k_j$ to both entries simultaneously.

### Area and the two centers of rotation

Put $\tau_j=\cot(k_j\pi/6),\ \beta_j=3/(1-z^{k_j})=3(1+\mathrm{i}\tau_j)/2$. We use the area identity of Section 7 in the form

$$
\begin{aligned}
F_j&=-(X_j)_y-(B_j)_y+\tau_j\{(X_j)_x-(B_j)_x\},\\
J_j&=5F_j/\sqrt3-D^{(j)},\qquad J_1+J_2=10,\\
K&=\sum_{j=1}^2\beta_j(B_j-z^{k_j}X_j),\qquad
-\Im K=\tfrac32\sum F_j=\tfrac{3\sqrt3}{10}(10+D^{(1)}+D^{(2)}).
\end{aligned}
$$

The lower bounds on $D^{(j)}=D_{k_j}+D_{6-k_j}$ corresponding to $k_j=1,2,3,4,5$ are $10,10/3,2,10/3,10$, respectively. Composing the rotations $w\mapsto zw+(1-z)p$ about the leaves shows that $B_j-z^{k_j}A_j$ belongs to $(-1)^{j-1}(1-z^{k_j})o+\mathcal{E}$. Hence

$$
\boxed{\quad K\in a(6-\beta_1-\beta_2)+\beta_1\mathcal{E}+\beta_2\mathcal{E} .\quad}
$$

This discrete condition persists in the limit of the marked points. When we take the center of the disk as the origin, we write $T=\sqrt{r^2-a^2}$.

**Type $(3,3)$.** Section 8 gives $W=2K/3=X_1+B_1+X_2+B_2\in\mathcal{E},\ -W_y\ge2H$.
On the other hand, $|W|\le 2(r+T)$. For this upper bound to reach $2H$, we must have $r\ge r_0$.

<a name="sec-l1"></a>

## L1. A one-to-five split at one end

[Contents](#contents) · [日本語で読む](jumps.md#sec-l1)

By exchanging the ends and reflecting, we may assume $k_1=1$. Let $D^{(j)}$ denote the correction term for one end in Section 7.
With the center of the disk at the origin, we have $|X_j\pm a|\le r$. Hence

$$
|X_j|^2+5|(X_j)_x|\le T^2,\qquad
-(X_j)_y\le T-25|(X_j)_x|.
$$

Indeed, $5/(2T)>25$ whenever the denominator is positive, and $T=0$ implies $X_j=0$. Since $\beta_j=3/(1-z^{k_j})$, we have
$\beta_j z^{k_j}=\beta_j-3$. Thus the downward component of the part of $K$ coming from $X_j$ is at most $3T/2$. Consequently

$$
\frac{3\sqrt3}{10}(10+D^{(1)}+D^{(2)})=-K_y
\le 3T+(|\beta_1|+|\beta_2|)r .
$$

### Three cases excluded by the lattice condition

If $k_2=1,5$, the left-hand side is at least $9\sqrt3$, whereas the right-hand side is at most $3t_0+6r_0<9\sqrt3$.
If $k_2=3$, the left-hand side is at least $33\sqrt3/5$. Since $K_y\in(3\sqrt3/4)\mathbb{Z}$, this lower bound improves to $27\sqrt3/4$, which exceeds $3t_0+9r_0/2$.

For $k_2=2,4$ we obtain $-K_y\ge7\sqrt3$. The gap to the upper bound is

$$
\varepsilon=3t_0+(3+\sqrt3)r_0-7\sqrt3<0.00321 .
$$

In coordinates, the lattice condition takes the following form for some $m,n\in\mathbb{Z}$.

$$
K=\frac{15}2-\mathrm{i}\sqrt3\,b+\frac32m+\mathrm{i}\frac{\sqrt3}2(m+2n),\qquad
b=5\ (k_2=2),\quad b=5/2\ (k_2=4).
$$

Thus $K_y=-7\sqrt3$. Writing $V=\sum_j\beta_j B_j$, we have

$$
|V_x|\le\sqrt{(3+\sqrt3)^2 r_0^2-(7\sqrt3-3t_0)^2}<0.276,
\qquad |K_x|\le |V_x|+(3+\sqrt3)t_0<0.74.
$$

It follows that $K_x=0$ and $m=-5$. If $k_2=2$, then $m+2n=-4$, a contradiction.

### The remaining type $(1,4)$ requires a large square

We have $T\ge t_0-\varepsilon/3>0.09515$. Each of the four terms contributing to $-K_y$ falls short of its own upper bound by at most $\varepsilon$. Thus $\frac32(25-\sqrt3)|(X_j)_x|\le\varepsilon$ and
$-(X_j)_y\ge t_0-2\varepsilon/3-\sqrt3|(X_j)_x|$, giving

$$
|(X_j)_x|<0.0001,\qquad -(X_j)_y>0.0939 .
$$

The components of $B_1,-B_2$ in the directions $210^\circ,120^\circ$, respectively, are at least $r_0-\varepsilon/\sqrt3>2.4999$. The absolute values of the perpendicular components are at most $\sqrt{2r_0\varepsilon/\sqrt3}<0.097$.

Suppose that the square side length satisfies $S\le4.22$. The horizontal chord of length 5 forces the angle $\theta\in[0^\circ,90^\circ]$ of a square axis to satisfy $30^\circ\le\theta\le60^\circ$. For $\theta\le45^\circ$, project $-A_2-B_1$ in direction $\theta$. For $\theta\ge45^\circ$, project $-B_2-C_1$ in direction $\theta+90^\circ$. Putting $\phi=\min(\theta,90^\circ-\theta)$, we obtain

$$
S\ge 2.4999\cos\phi+0.0939\sin\phi+
2.4999\cos(\theta-30^\circ)-0.097\sin(\theta-30^\circ).
$$

The right-hand side is concave on each subinterval, and its values at $30^\circ,45^\circ,60^\circ$ all exceed $4.223$. Thus $S>4.22$.

<a name="sec-l2"></a>

## L2. Two-to-four splits with the same orientation at both ends

[Contents](#contents) · [日本語で読む](jumps.md#sec-l2)

**Minimum square side length for type $(2,2)$.**
For $0\le T\le t_0$, define

$$
\tan\alpha=\frac{3T}{5-\sqrt3 T},\qquad
\theta_* =30^\circ+\alpha,\qquad
S_{22}(T)=2(a\cos\theta_*+T\sin\theta_*),
$$

where $0\le\alpha<4^\circ$. For this type, if $K=-5\sqrt3\,\mathrm{i}$, then $S\ge S_{22}(T)$, and a single net attains equality.

### Averaging the two ends

Given $K=-5\sqrt3\,\mathrm{i}$, put $X=(X_1+X_2)/2$ and $B=(B_1+B_2)/2$. Then

$$
B=-az+z^2 X,\qquad A=X-a,\qquad C=X+a.
$$

Suppose a square centered at $p$ contains the six marked points. The square centered at $-p$ obtained by a half-turn contains their images under that rotation. Taking midpoints of corresponding pairs of marked points shows that a square centered at the origin with the same orientation and side length contains $\pm A,\pm B,\pm C$. The same argument for the disk gives $|X\pm a|\le r$.

Let $0^\circ\le\theta\le90^\circ$ be the angle of a square axis and write

$$
P(\theta)=a\cos\theta+T\sin\theta,\qquad
Q(\theta)=a\cos(60^\circ-\theta)-T\sin(120^\circ-\theta)
$$

When $X=-\mathrm{i} T$, the projections of $-A,-B$ in direction $\theta$ are precisely $P,Q$. The angle addition formulas give

$$
P(\theta_*)=Q(\theta_*)=
\cos\alpha\left(\frac{a\sqrt3}2-\frac{T(a-2\sqrt3 T)}{2(2a-\sqrt3 T)}\right)\le\frac{a\sqrt3}2 .
$$

Since $S\ge 5\max(\cos\theta,\sin\theta)$, it suffices to consider $30^\circ\le\theta\le60^\circ$.

### The angle at which the two projections agree

Putting $\Delta=T+X_y\ge0$, we obtain $|X_x|\le0.04\Delta$. Projecting $-B$ gives

$$
S/2\ge Q(\theta)+\Delta\sin(120^\circ-\theta)-X_x\cos(120^\circ-\theta).
$$

The sum of the last two terms is nonnegative, and $Q$ is increasing on this interval. Thus $\theta\ge\theta_*$ implies $S/2\ge Q(\theta_*)$.

In the remaining range $30^\circ\le\theta\le\theta_*<45^\circ$, the projections of $-A$ and $-B$ give

$$
S/2\ge P(\theta)-0.75\Delta,\qquad S/2\ge Q(\theta)+0.95\Delta .
$$

Indeed, $\sin\theta+0.04\cos\theta<0.75$ and $\sin(120^\circ-\theta)-0.04\cos(120^\circ-\theta)>0.95$. Combining the two inequalities with weights $0.55,0.45$ gives a positive coefficient of $\Delta$, so

$$
S/2\ge 0.55P(\theta)+0.45Q(\theta).
$$

With angles measured in radians, the derivative of the right-hand side is at most $0.55(-a/2+t_0)+0.45(a/2+t_0)<0$. The right-hand side therefore takes its minimum at the right endpoint, giving the lower bound $P(\theta_*)$. $\square$

<a name="sec-l3"></a>

## L3. Recutting just two triangles

[Contents](#contents) · [日本語で読む](jumps.md#sec-l3)

Start with the net constructed for the disk in Section 10. Remove the four half-triangles that make up the two faces incident to edge $7$–$8$ of the icosahedron. Rotate the remaining 18 faces clockwise by $60^\circ$. The face numbering is the same as in the verification code for the earlier paper. Unfold the two faces along their shared edge into a rhombus and use the local coordinates

$$
u=\tfrac34-\tfrac{\sqrt3}4\mathrm{i},\quad v=\tfrac14+\tfrac{\sqrt3}4\mathrm{i},\quad
(11,8,3,7)=(u,v,-u,-v),\qquad X=-\mathrm{i} T .
$$

Using $X$ and $-X$ in these coordinates, divide the rhombus into four pieces and reattach them as follows.

$$
\begin{array}{ccc}
\text{Vertices of piece}&\text{Placement in the plane}&\text{Attachment edge on the 18 faces}\\\hline
(u,X,-X,v)&w\mapsto w-a&11\text{--}8\\
(u,X,-v)&w\mapsto z^2w-az&11\text{--}7\\
(-u,-X,X,-v)&w\mapsto w+a&3\text{--}7\\
(-u,-X,v)&w\mapsto z^2w+az&3\text{--}8\\
\end{array}
$$

For $T=0$, identify the two coincident vertices. The only vertex positions of the four pieces other than those of the original 18 faces are $\pm A,\pm B,\pm C$.

### Checking for overlap and containment

`check_left.py` uses `check_icosa_net.py` from the earlier paper to verify that the 18 faces are connected and that the attachment edges match. For any pair of pieces in the rhombus, a line through two vertices separates them. Since the moving points lie on a common vertical axis, the signed triangle areas are affine functions of $T$, so it suffices to check the two endpoints. The areas of the pieces also sum to the area of the rhombus.

After placement, the 18 faces lie in the strip $|\sqrt3 x+y|\le 2\sqrt3$. The new pieces lie outside its interior. On the left, one piece lies in $x\le-7/4$ and the other in $x\ge-5/4$. The two pieces on the right are their images under a half-turn. Thus the interiors in the plane are disjoint.

All vertices of the 18 faces are at distance less than $a$ from the origin. We have $|A|=|C|=r$ and $|B|^2=a^2-\sqrt3 a T+T^2\le r^2$. At angle $30^\circ$, the absolute values of the projections of the 18 faces onto the two axes are bounded by $\sqrt3,2$, respectively. Since $\tan\alpha<0.06$, at $\theta_*$ both projections have absolute value at most $2+0.06\sqrt3<2.105$. This suffices because $P(\theta_*)>2.13$. For the new points, the absolute values of the projections in the perpendicular direction are also below $1.6$. The construction thus attains the lower bound of Section L2. $\square$

<a name="sec-m1"></a>

## M1. A lower bound for a two-to-four split paired with a three-to-three split

[Contents](#contents) · [日本語で読む](jumps.md#sec-m1)

**Proposition.** Suppose there is a central edge as in Section 7, and the leaves at its two ends split as $2+4$ and $3+3$.
If $R\le r_0$, then $S\ge L_{23}=4.105853638\ldots$.
This bound applies to the six central marked points. We make no assumption here that a complete net attains it.

### Coordinates and lattice condition

By reflecting and exchanging ends, take $k_1=2,k_2=3$.
Put $u=\sqrt3,\ a=5/2,\ h=u/18,\ r=r_0=13/(3u),\ w=r-a$.
Take the center of the disk as the origin. In the notation of Section 7, write

$$
X_1=x-\mathrm{i}\alpha,\quad X_2=y-\mathrm{i}\gamma,\qquad
B_1=-p-\mathrm{i} q,\quad B_2=\ell-\mathrm{i} m
$$

Since $|X_j\pm a|\le r$, we have $|x|,|y|\le w<0.002$ and $|\alpha|,|\gamma|\le h$. Moreover,

$$
|x|\le(h^2-\alpha^2)/5\le 0.04(h-\alpha),\qquad
|y|\le 0.04(h-\gamma).                                      \tag{M1}
$$

Denote the quantity $T$ of Section 10B by $K=(1+z)(B_1-z^2X_1)+3(B_2+X_2)/2$.
The lower bounds on the branch area corrections and the bound $|X_j|\le h$ give

$$
4.6\le-\Im K/u\le (u+3/2)(r+h)/u<5,\qquad -\Im K/u\in\tfrac14\mathbb{Z} .
$$

Hence $-\Im K/u=19/4$. The lattice condition of Section 10A also gives
$K=(1+z)e+3f/2+15/2-5\mathrm{i} u/4$ with $e,f\in\mathcal{E}$.
Writing $e=e_0+e_1z,\ f=f_0+f_1z$, we obtain
$2e_0+4e_1+3f_1=-14$, so $f_1$ is even and $2\Re K/3\in\mathbb{Z}$.
Setting $2K/3=t-\mathrm{i} M$ with $M=19u/6$ gives

$$
\ell=p-q/u-x+\alpha/u-y+t,\qquad m=M-q-p/u-\alpha-x/u-\gamma . \tag{M2}
$$

If $t\ge1$, the two equations and $|B_j|\le r$ imply

$$
(1+\alpha/u-2w)^2+(M-\alpha-h-w/u)^2\le (1+2/u)^2r^2.
$$

The left-hand side decreases on $[-h,h]$, and even at $\alpha=h$ its square root exceeds $5.394$. The square root of the right-hand side is less than $5.391$, so $t\le0$.

### Three sets of coordinates for comparison

In (M2) set $x=y=t=0,\ \alpha=\gamma=h$ and solve $p^2+q^2=\ell^2+m^2=r^2$.
Label the solution with the larger $p$ by $+$ and the other by $-$. Imposing only $\ell=0,m=r$ in place of the two circle equations gives the tuple labeled $0$.

$$
\begin{array}{c|rrrr}
i&p_i&q_i&\ell_i&m_i\\\hline
- &0.82367568&2.36237542&-0.48468685&2.45445267\\
0 &1.16666667&2.11695099&0&2.50185117\\
+ &1.59390916&1.92839644&0.53610451&2.44373714
\end{array}
$$

The error in each entry is less than $10^{-8}$. Explicitly, put $v=(-h/u,M-2h)$,
$D=|v|^2$ and $b=(D+r^2/3)/(2D)$. Then
$(p-q/u,q+p/u)=bv\pm\sqrt{4r^2/(3D)-b^2}\,(-v_2,v_1)$ gives the first and last rows.

$$
\xi_* =\frac{a+\ell_+}{m_+-h}=1.29332859\ldots,\qquad
L_{23}=\frac{a+p_++(q_++h)\xi_*}{\sqrt{1+\xi_*^2}} .
$$

<a name="sec-m2"></a>

## M2. Combining two lower bounds from projections

[Contents](#contents) · [日本語で読む](jumps.md#sec-m2)

We may assume $S\le4.106$. Let $(1,\xi)/\sqrt{1+\xi^2}$ be the unit vector along the square axis pointing into the first quadrant.
Projecting the horizontal segment of length 5 onto both axes gives $0.65\le\xi\le1.5$.
The projections of the vectors from $B_1$ to $-X_2+a$ and $-B_2$ give

$$
S\sqrt{1+\xi^2}\ge\max(U,V),\quad
U=p+a-y+(q+\gamma)\xi,\quad V=p-\ell+(q+m)\xi .
$$

For comparison, put $U_i=p_i+a+(q_i+h)\xi,\ V_i=p_i-\ell_i+(q_i+m_i)\xi$.
The last two columns give the endpoint values of $(fU_i+gV_i)/((f+g)\sqrt{1+\xi^2})$. In each row let $j=\ell_i/m_i,\ A=1/u-j,\ B=1+j/u$ and use the weights $f,g$ in the table.

$$
\begin{array}{c|c|cc|cc}
\xi\text{ interval}&i& f &g&
\text{Left endpoint}&\text{Right endpoint}\\\hline
{[0.65,0.9]}&-&1&0&>4.126&>4.115\\
{[0.9,1.1]}&0&A+\xi B&u(B-\xi A)&>4.116&>4.130\\
{[1.1,\xi_*]}&+&A+\xi B&u(B-\xi A)&>4.116&L_{23}\\
{[\xi_*,1.5]}&+&0&1&L_{23}&>4.224
\end{array}
$$

### Bounds from tangents to the disk

We show that $fU+gV\ge fU_i+gV_i$ in each row. The two disk constraints give

$$
m+j\ell\le m_i+j\ell_i,\qquad
p_i p+q_i q\le r^2=p_i^2+q_i^2\quad(i=\pm\text{ only})
$$

Substituting (M2) into the first inequality and writing $H=h-\alpha,\ G=h-\gamma$, we obtain

$$
A(p-p_i)+B(q-q_i)\ge (1-j/u)H+G-(j+1/u)x-jy+jt .
$$

Write $(f-\xi g/u,\xi f+g/u)=d(A,B)-e(p_i/r,q_i/r)$. For the two middle rows,
we can take $d=1+\xi^2,\ e=0$. For the first and last rows, solve this pair of linear equations for $d,e$.
This gives

$$
\begin{aligned}
f(U-U_i)+g(V-V_i)\ \ge\ &(g-dj)(-t)+\{g(1/u+\xi)+d(1-j/u)\}H
+\{d-(f-g)\xi\}G\\
&+\{g(1-\xi/u)-d(j+1/u)\}x+(g-f-dj)y .
\end{aligned}
$$

Indeed, $f,g,d,e\ge0$, and on the right the first three coefficients are each at least $0.2$, while the last two have absolute value less than 3.
For the first and last rows, the coefficients are affine, so it suffices to check both endpoints. For the two middle rows, use $j=0$ or $0.2193<j<0.2194$ and evaluate each expression by interval arithmetic. The bounds hold even if we enlarge the third interval to $[1.1,1.294]$.
Thus (M1) and $t\le0$ imply that the right-hand side is nonnegative.

### Comparison at the endpoints

On each interval, $fU_i+gV_i-L_{23}(f+g)\sqrt{1+\xi^2}$ is concave.
Indeed, in the two middle rows, $fU_i+gV_i$ is a quadratic with leading coefficient $B(q_i+h)-uA(q_i+m_i)<0$, and $f+g$ is a positive affine function with slope $4j/u\ge0$.
Concavity follows directly in the first and last rows. The endpoint values in the table and the equality $U_+(\xi_*)=V_+(\xi_*)$ therefore show that the difference is nonnegative throughout each interval, proving the claim. $\square$

<a name="sec-b1"></a>

## B1. The first radius allowing oppositely oriented two-to-four splits

[Contents](#contents) · [日本語で読む](jumps.md#sec-b1)

Here $r\le r_0$. Suppose that each end splits as either $2+4$ or $4+2$. By reflection, we may take $k_1=2$. Then $\beta_1=1+z,\ \beta_2=1+z$ or $2-z$. We have

$$
-\Im K\ge5\sqrt3,\qquad |K|\le2\sqrt3(r+T)\le9.
$$

By the lattice condition in Section 1, $-\Im K\in(\sqrt3/2)\mathbb{Z}$, hence $-\Im K=5\sqrt3$. At both ends, $D_2,D_4$ attain their respective lower bounds $1/3,3$. Each element of $\beta_1\mathcal{E}=\beta_2\mathcal{E}$ has the form $3m/2+\mathrm{i}\sqrt3(m+2n)/2$.

$$
\begin{array}{ccc}
(k_1,k_2)& a(6-\beta_1-\beta_2)&\Re K\\\hline
(2,2)&15/2-5\sqrt3\,\mathrm{i}/2&0\\
(2,4)&15/2&\pm3/2\\
\end{array}
$$

This follows from $|\Re K|\le\sqrt6$ and the parity of $m$. For the type with opposite orientations, combining a reflection with an exchange of ends allows us to take $\Re K=3/2$. Write $K/3=k_0=1/2-5\mathrm{i}/\sqrt3$.

### A small horizontal offset determines the threshold radius

Let $U=X_1,V=X_2$. The terms of $K$ involving $U,V$ sum to $(2-z)U+(1+z)V$. When $U=V=-\mathrm{i} T$, this sum is $-3\mathrm{i} T$.
Consider the inner product with $d=3/2-\mathrm{i}(5\sqrt3-3T)$. This configuration maximizes the sum of the inner products of the two terms with this vector.
Indeed, multiplying $d$ by the complex conjugate of either coefficient gives a vector pointing downward, with horizontal component less than twice the vertical component in absolute value. By the bound $-(X_j)_y\le T-25|(X_j)_x|$ of Section L1, equality requires $U=V=-\mathrm{i} T$.

The other two terms each have length at most $\sqrt3 r$. Since $K+3\mathrm{i} T=d$, we obtain

$$
|d|^2\le 2\sqrt3 r |d|,\qquad
9/4+(5\sqrt3-3T)^2\le12(a^2+T^2)
\quad\Longrightarrow\quad T\ge T_{\mathrm{A}}.
$$

Equality implies $(1+z)B_1=(2-z)B_2=d/2$. This determines all six marked points of the net attaining the optimum at the first jump.

### Determining the function on the first interval

For $r\le r_{\mathrm{A}}$, Section L1 rules out a one-to-five split. The mixed type of Section M1 would give the contradiction
$19\sqrt3/4\le|K|\le(\sqrt3+3/2)(r_{\mathrm{A}}+T_{\mathrm{A}})<19\sqrt3/4$. Hence for $r<r_{\mathrm{A}}$ only the type with the same orientation at both ends remains. Sections L2 and L3 give

$$
\boxed{\Phi(r)=S_{22}(T)\quad(a\le r<r_{\mathrm{A}}),\qquad
\Phi(r_{\mathrm{A}}^-)=S_{22}(T_{\mathrm{A}}).}
$$

<a name="sec-b2"></a>

## B2. Examining the first split of a four-leaf branch

[Contents](#contents) · [日本語で読む](jumps.md#sec-b2)

**Lemma.** Assume type $(2,4)$, with $K=3k_0,\ r\le r_0,\ S\le4.130$.
Denote the center of rotation of the four-leaf branch from $P=B_1$ to $F=C_1$ by $O$.
The only possible first split is $1+3$, and the first leaf lies at $O-2$. The slope $b$ of the square axis pointing into the first quadrant satisfies $0.65\le b\le0.945$.

### Generating the candidates

Put $F=a+U,\ G=a-V,\ Q=-B_2$. From $F=O+z^4(P-O)$ and $K=3k_0$ we obtain

$$
P=(2-z)O-(1-z)F,\qquad Q=(1+z)(O-k_0)+zV-a .
$$

In the enumeration of Sections 4 and 5, impose $18D_4=54$ and $|d_i|^2\le9$ and retain all triples $d$ that pass the root test of Section 5. The leaves $p_i$ on the boundary satisfy $p_{i+1}-p_i=z^i d_i$. Indeed, composing the preceding $i$ rotations multiplies the difference of the direct leaf coordinates by $z^i$. Translating so that the composite rotation has center $O$ gives 648 ordered sequences of offsets $p_i-O$, with 19 distinct positions among them.

### Linear inequalities from the containers

Take the center of the disk as the origin and let $l$ be the center of the square. From $5\max(1,b)\le4.130\sqrt{1+b^2}$ we obtain $0.38\le b/\sqrt3\le0.86$. Restrict $b/\sqrt3$ to an interval $[\eta-\delta,\eta+\delta]$ and put $n=(1,\sqrt3\eta)$. Every marked point $W$ must satisfy

$$
|n\cdot(W-l)|,\ |n^\perp\cdot(W-l)|\ \le\
2.065(|n|+\sqrt3\delta),\qquad v\cdot W\le r_0|v|
$$

Indeed, the component of the deviation perpendicular to the actual axis is at most $\sqrt3\delta$. In the inequality on the right we use finitely many integer pairs $i,j$ to form the vectors $v=(i,\sqrt3 j)$.

### Certificates of infeasibility

`check_prune.py` first uses the six marked points to rule out $b/\sqrt3\ge0.545$. Adding each leaf in turn restricts
$p_i-O$ to the five possibilities $-2,-2+z,-2+2z,-1+z,-1+2z$. Five sequences remain, all starting with $-2$. If the first split is $m+(4-m)$, its three marked points are some point $X$, the result of applying the rotations about the first $m$ leaves in order to $X$, and $O+z^4(X-O)$. Adding these points rules out all cases with $m=2,3$.

The variables are the ten coordinates of $U,V,O,l,X$ in the basis $(1,\mathrm{i}\sqrt3)$. Each has absolute value at most 6. Indeed, $|O|\le2r_0/\sqrt3,\ |l|\le r_0+4.130/\sqrt2$. We round the right-hand sides upward, clear denominators and sum the inequalities using the nonnegative integer weights in `pruning.json`. On each interval the result is $c+\sum a_i x_i\le0$ with $c>6\sum|a_i|$. The interval bisections and all 111 contradictions can be verified using integer arithmetic alone. $\square$

<a name="sec-c1"></a>

## C1. A quadratic equation for the candidate left-hand limit

[Contents](#contents) · [日本語で読む](jumps.md#sec-c1)

We construct nets as $r$ approaches $r_0$ from below. Set $z=(1+\mathrm{i}\sqrt3)/2,\ a=5/2,\ t_0=\sqrt3/18,\ k_0=1/2-5\mathrm{i}/\sqrt3$. In boundary order, denote the marked points at the two ends of the central edge by

$$
F-5,\quad P,\quad F,\quad G,\quad Q,\quad G-5
$$

Here we write $X_1,X_2$ of Section 7 as $U,V$ and set $F=C_1,\ G=-A_2,\ P=B_1,\ Q=-B_2$. Introduce two more complex numbers $O,X$ and consider the configuration

$$
\begin{aligned}
F&=a+U, &G&=a-V,\\
P&=(2-z)O-(1-z)F, &Q&=(1+z)(O-k_0)+zV-a,\\
Y&=zX+(1-z)(O-2), &Z&=2O-2(1-z)-Y.
\end{aligned}
$$

The points $X,Y,Z$ will be the three copies of the first branch point on the four-leaf branch from $P$ to $F$.

### Two points on the circle and a side of the square

First take $U=V=-\mathrm{i} t_0$, so that $|F|=|G|=r_0$. Let the slope of one axis of the square be $b=\tan\theta>0$ and write $w=1-\mathrm{i} b$ and $T'=wT$. In these coordinates the sides are horizontal and vertical, and lengths are multiplied by $\sqrt{1+b^2}$. Require $Y,F$ to be distinct points on the same circle and the same horizontal line, and place $Z$ on that line as well. This gives

$$
Y'=-\Re F'+\mathrm{i}\Im F',\qquad \Im O'=\Im\{F'+(1-z)w\}.
$$

The condition $\Re(G'-P')=\Im(Q'-F')$ uniquely determines $\Re O'$. Indeed, subtracting the right-hand side from the left gives a coefficient of $\Re O'$ equal to $-(3+\sqrt3)/2$. Setting $X'=(Y'-(1-z)(O'-2w))/z$ then makes the transformed coordinates of all the marked points affine functions of $b$.

**The value just before the switch.** Impose $|X|=r_0$. Substituting the expressions above, we find that $162\{|X'|^2-r_0^2(1+b^2)\}$ is the quadratic

$$
f(b)=(1535-284\sqrt3)b^2+(4170\sqrt3-7168)b+7685-4876\sqrt3.
$$

Let $b_0$ be its unique positive root. The corresponding square side length is

$$
S_c=\frac{\Re(G'-P')}{\sqrt{1+b_0^2}}
=\frac{\Im(Q'-F')}{\sqrt{1+b_0^2}}
\simeq 4.08517136704571,\qquad b_0\simeq0.82805442324966 .
$$

The script `check_corner.py` computes each quantity in the form $\alpha+\beta b_0$ with $\alpha,\beta\in\mathbb Q(\sqrt3)$. To compare $b_0$ with a nonnegative $v\in\mathbb Q(\sqrt3)$, it suffices to determine the sign of $f(v)$. Thus rational arithmetic suffices for the four basic operations and all sign tests. This gives $4.0851713670457<S_c<4.0851713670458$.

<a name="sec-c2"></a>

## C2. Assembling the four branches and moving them inside the disk

[Contents](#contents) · [日本語で読む](jumps.md#sec-c2)

### Coordinates of the branches

Write $[i,j]=O-2+i+jz$ and $\langle i,j\rangle=(i+\mathrm{i} j)/5$. Specify a polygonal chain from $J$ to $K$ by an ordered list of leaves $p_1,\ldots,p_m$ and auxiliary points $D_1,\ldots,D_{m-1}$. For one leaf, take $J,p_1,K$. For two or more leaves, begin with $J,D_1,p_1$. Define

$$
\widehat J=zD_1+(1-z)p_1,\qquad \widehat K=K+z^m(D_1-J)
$$

and append the chain between these two endpoints, constructed recursively from the remaining leaves and auxiliary points. Finally append $K$. The data for the four branches are

$$
\begin{array}{ccc}
J\to K &p_1,\ldots,p_m&D_1,\ldots,D_{m-1}\\\hline
F-5\to P&[-2,2],[-1,2]&\langle-6,-5\rangle\\
P\to F &[0,0],[0,1],[0,2],[1,2]& X,\ Y+\tfrac25(Z-Y),\ \langle4,-3\rangle\\
G\to Q &[1,3],[0,3],[-1,4],[-1,3]&\langle8,5\rangle,\langle6,2\rangle,\langle3,7\rangle\\
Q\to G-5&[-3,4],[-2,3]&\langle-9,5\rangle\\
\end{array}
$$

Close the boundary by joining $F$ to $G$ and $G-5$ to $F-5$. The isometry pairing $JD_1$ with $K\widehat K$ has rotational part $z^m$, while $D_1p_1$ and $\widehat Jp_1$ correspond under a rotation of 60 degrees about the leaf. The two closing edges correspond by translation.

### Checking the boundary

The script `check_corner.py` numbers the 42 points in order, starting at $F-5$ and using the indices $0,\ldots,41$. For each disk or square constraint, the table lists the indices at which equality holds.

$$
\begin{array}{c|ccccc}
& |T|=r_0 & \Re T'=\Re P' &\Re T'=\Re G'&\Im T'=\Im F' &\Im T'=\Im Q'\\\hline
&0,7,9,20,21,41 &6&21&9,10,18,19,20&35
\end{array}
$$

All 819 pairs of nonadjacent edges are disjoint, and at each vertex the two incident edges lie on distinct rays from that vertex. Only $Z$, point 19, has an interior angle of 180 degrees. The area is $5\sqrt3$. Of the points of the lattice $O-2+\mathcal{E}$ in the disk, the 11 that are not leaves lie off the boundary and have winding number zero. The 21 edge pairings yield 12 leaves and 10 triples. By the proof in Section 10, gluing recovers the regular icosahedron.

### Making the radius strictly smaller

Let $0<\lambda<1$. Multiply each of $U,V,X,O-2$ by $\lambda$ and reconstruct all the points. This also multiplies $Y$ by $\lambda$. Each coordinate is affine in $\lambda$, so the vector identities for paired edges and the area identity have degree at most two. We therefore verified these identities at the three values $\lambda=0,1/2,1$. For $\lambda$ sufficiently close to 1, continuity preserves nonintersection and the exclusion of extra lattice points. The six points originally on the circle now have distances $\lambda r_0$ or $\sqrt{a^2+\lambda^2t_0^2}$ from the origin. Thus we can reduce the radius below $r_0$. Meanwhile, the minimum square side length at the original orientation converges to $S_c$. Hence $\lim_{r\uparrow r_0}\Phi(r)\le S_c$. $\square$

<a name="sec-a1"></a>

## A1. The size of the first jump

[Contents](#contents) · [日本語で読む](jumps.md#sec-a1)

Take $r=r_{\mathrm{A}}$. For type $(2,2)$ the lower bound is $S_{22}(T_{\mathrm{A}})>4.30$. By Section B1, the only type that can improve on this bound is $(2,4)$, for which the six marked points are fixed. Assume henceforth that $S\le4.130$. In the notation of Section C1, Section B2 gives $Y+Z=2O-2(1-z)$.

$$
\begin{aligned}
U=V&=-\mathrm{i} T_{\mathrm{A}},\quad F=a+U,\quad G=a-V,\quad
d=\tfrac32-\mathrm{i}(5\sqrt3-3T_{\mathrm{A}}),\\
P&=\frac{d}{2(1+z)},\qquad Q=-\frac{d}{2(2-z)},\qquad
O=F+\frac{P-F}{2-z}.
\end{aligned}
$$

Set $D=G-F+5,\ L=Q-O+(1-z)$. Then $L$ is the vector from the midpoint of $Y,Z$ to $Q$.

**The first jump.** The two projections agree at the slope

$$
b_{\mathrm{A}}=\frac{L_y-D_x}{L_x+D_y}=0.711801461\ldots
$$

At this slope we obtain

$$
\Phi(r_{\mathrm{A}})=S_{\mathrm{A}}=\frac{D_x+b_{\mathrm{A}}D_y}{\sqrt{1+b_{\mathrm{A}}^2}}
=4.123543725\ldots,\qquad S_{22}(T_{\mathrm{A}})-S_{\mathrm{A}}=0.184479918\ldots .
$$

### A lower bound from three projections

For each range of $b$, the square side length $S$ is bounded below by the expression in the last column.

$$
\begin{array}{ccc}
b&\text{Pair of points}&S\text{ lower bound}\\\hline
{[0.65,b_{\mathrm{A}}]}& F-5,\ G &(D_x+bD_y)/\sqrt{1+b^2}\\
{[b_{\mathrm{A}},0.84]}& (Y+Z)/2,\ Q &(L_y-bL_x)/\sqrt{1+b^2}\\
{[0.84,0.945]}& F,\ Q &((Q-F)_y-b(Q-F)_x)/\sqrt{1+b^2}\\
\end{array}
$$

Each expression is a positive concave function of $\theta=\arctan b$. Evaluating at both endpoints of each interval gives values at least $S_{\mathrm{A}}$ in every case. This covers the entire range of angles.

### A net attaining the bound

Use the four polygonal chains of Section C2 with the values given above, and set $X_x=-61/100$ and $w=1-\mathrm{i} b_{\mathrm{A}}$. Determine $X_y$ by requiring $\Im(wY)=\Im(wZ)$. On taking the difference, the coefficient of $X_y$ is $2\Re(wz)>0$.

The script `check_first.py` uses exact arithmetic in $\mathbb Q(\sqrt3,\sqrt{303})$ to check the endpoints in the table and all the vertices. The six points with indices $0,6,20,21,35,41$ lie on the circle. The vertices on the four sides of the square have index sets $\{0\},\{21\},\{9,10,18,19\},\{35\}$, respectively. No two adjacent edges are collinear, and all the checks for nonintersection, lattice points, area and gluing pass as in Section C2. Thus the net attains the lower bound. $\square$

<a name="sec-d1"></a>

## D1. A lower bound for the left-hand limit at the second jump

[Contents](#contents) · [日本語で読む](jumps.md#sec-d1)

Suppose $r<r_0$. By Sections L1–L3 and M1–M2, if $S\le4.086$, the only possible type is $(2,4)$. By Sections B1 and B2 we may take $K=3k_0$, and every such net must satisfy the equations of Section C1. In particular, the four complex variables $O,X,U,V$ determine $F,G,P,Q,Y,Z$. At this stage we have yet to impose the equality conditions of Section C1.

**The second jump.** We have $\displaystyle\lim_{r\uparrow r_0}\Phi(r)=S_c=4.085171367\ldots$, so the size of the jump is given by $\displaystyle S_c-\Phi(r_0)=S_c-\sqrt2(a+t_0)=0.413554697\ldots$.

### Widths of the square and tangents to the disk

Use the subscript $*$ for the points of the equality configuration in Section C1. Let $b$ be the slope of an axis of the square and set $w=1-\mathrm{i} b,\ w_*=1-\mathrm{i} b_0,\ n=|w|,\ n_*=|w_*|$. We have $0.65\le b\le0.945$. Consider the following seven real affine forms.

$$
\begin{array}{ll}
g_1=\Re\{w(G-P)\},&g_2=\Im\{w(Q-F)\},\\
g_3=\Im\{w(Q-Y)\},&g_4=\Im\{w(Q-Z)\},\\
g_5=\Re\{\overline{X_*}(w/w_*)X\},&
g_6=\Re\{\overline{Y_*}(w/w_*)Y\},\\
g_7=\Re\{w(G-F+5)\}.&
\end{array}
$$

The inequalities $g_1,\ldots,g_4,g_7\le nS$ are width constraints. The inequalities $g_5,g_6\le r_0^2 n/n_*$ come from tangents to the disk. At $b=b_0$ they hold with equality at the points $X_*,Y_*$ of Section C1.

### Weights that eliminate two variables

Choose nonnegative weights $p=(p_1,\ldots,p_7)$ satisfying $p_1+\cdots+p_4+p_7=1$. We use the following three weight vectors, with $u=\sqrt3$.

$$
l=\left(\frac{u-1}2,0,\frac{3-u}4,\frac{3-u}4,0,0,0\right),
\quad m=(m_1,m_2,0,m_4,m_5,m_6,0),\quad e_7=(0,\ldots,0,1).
$$

The vector $m$ is determined by a linear system in five unknowns. At $b=b_0$, we require that in $\sum m_i g_i$ the coefficients of $O_x,O_y,X_x,X_y$ all vanish and that $m_1+m_2+m_4=1$. Exact arithmetic confirms that the system is nonsingular. The five nonzero components, in order, are approximately

$$
0.06623723,\quad0.09436418,\quad0.83939859,\quad0.40719762,\quad0.04463500
$$

with an error of less than $10^{-7}$ in each case. Each of $l,m,e_7$ makes the coefficients of $O,X$ vanish for every $b$. Indeed, the variations of $O,X$ carry the same factor $w$ in every term. Since the two weight vectors $l,m$ omit $g_7$, all terms used in these two bounds attain equality at the candidate configuration for $b=b_0$.

<a name="sec-d2"></a>

## D2. Completing the proof by splitting the orientations into three intervals

[Contents](#contents) · [日本語で読む](jumps.md#sec-d2)

Write $g=(g_i)$. In $p\cdot g$, denote the coefficients of $U_x,U_y$ by $d_x,d_y$ and use the same notation for $V$. In every row of the table below, both pairs satisfy

$$
d_y-|d_x|/25>0.1
$$

This amounts to comparing affine functions of $b$, so it suffices to check the endpoints. Since $|U_x|\le (t_0+U_y)/25$ and $|V_x|\le(t_0+V_y)/25$, the value of $p\cdot g$ is at least its value at $U=V=-\mathrm{i} t_0$. As $O,X$ have already been eliminated, we may also substitute the candidate values $O_*,X_*$.

### Checking only the endpoints of the angular intervals

Evaluate at the candidate points, leaving only $b$ free, and write $p\cdot g$ as $A_p+B_p b$. Then

$$
S\ \ge\ H_p(b):=\frac{A_p+B_p b}{\sqrt{1+b^2}}-\frac{(p_5+p_6)r_0^2}{n_*}.
$$

For the three weight vectors used below, $A_p,B_p>0$, so $H_p$ is concave in $\theta=\arctan b$. The smaller endpoint value on each interval therefore gives a lower bound.

$$
\begin{array}{cccc}
b & p & H_p\text{ at left endpoint}& H_p\text{ at right endpoint}\\\hline
{[0.65,0.735]} &(3l+e_7)/4 &>4.117&>4.100\\
{[0.735,b_0]}&l &>4.086&S_c\\
{[b_0,0.945]} &(l+m)/2&S_c&>4.110\\
\end{array}
$$

The script `check_support.py` verifies the comparisons in the table and the linear system in five unknowns from Section D1. For example, at a rational endpoint $b$, to prove $H_p(b)>v>0$ we may set $c=(p_5+p_6)r_0^2$ and check

$$
h=\frac{(A_p+B_pb)^2}{1+b^2}-v^2-\frac{c^2}{1+b_0^2}>0,\qquad
h^2>\frac{4v^2c^2}{1+b_0^2}
$$

Both inequalities can be decided in the same field as in Section C1.

### Passing to the limit

Since $S\ge S_c$ for every orientation, we have $\Phi(r)\ge S_c$ whenever $r<r_0$. Combining this with the reverse bound from the deformation in Section C2 gives the left-hand limit. At $r=r_0$, type $(3,3)$ first becomes feasible, and Section 10B gives $\Phi(r_0)=L_0$. Sections R1–R4 determine the optimum over the entire range to the right. $\square$

<a name="sec-g1"></a>

## G1. An exact formula immediately to the left of the jump

[Contents](#contents) · [日本語で読む](jumps.md#sec-g1)

Set $h=\sqrt{r^2-a^2}$. In the configuration of Section C1, take $U=V=-\mathrm{i} h$ and follow the same procedure to define $O',X'$ as functions of $h,b$. We use the two expressions

$$
p(h,b)=|X'|^2-(a^2+h^2)(1+b^2),\qquad L(h,b)=\Re(G'-P').
$$

Since $162p(t_0,b)=f(b)$ and $b_0$ is a simple root, the equation $p(h,b)=0$ with the initial condition $b(t_0)=b_0$ has a real analytic solution $b=b(h)$.

**Corollary.** There exists $\varepsilon>0$ such that

$$
r_0-\varepsilon<r<r_0\quad\Longrightarrow\quad
\Phi(r)=\Psi(r):=\frac{L(h,b(h))}{\sqrt{1+b(h)^2}} .
$$

The minimum is attained at every radius in this interval. Extending the formula from the left gives $\Psi(r_0)=S_c$ and $-19.048<\Psi'(r_0)<-19.047$.

### All contacts persist

Construct the 42 points of Section C2 from the new values of $O,X,U,V$. Each coordinate is affine in the eight real variables representing these four complex numbers, so the edge pairing and area equations can be checked as polynomial identities of total degree at most two. The script `check_germ.py` checks them at 45 points in all, namely the origin, the standard basis vectors $e_i$, the points $2e_i$ and the sums $e_i+e_j\ (i<j)$. These evaluations determine, in turn, the constant term, the linear and quadratic terms in each variable, and the mixed terms.

By the definition of $h$ and the equation $p(h,b)=0$, the six points identified in the table of Section C2 as lying on the circle remain on it. Three sides of the square contain the points $P,G,Q$, respectively, while the fourth contains $Y,Z,F$. Points 10 and 18 lie in the interior of the segment with endpoints $Y,Z$ and thus remain on that same side. All other containment inequalities are strict. By continuity, nonadjacent edges remain disjoint, the rays of adjacent edges remain distinct, and extra lattice points stay outside. This proves $\Phi(r)\le\Psi(r)$.

### The weights in the lower bound can also be chosen continuously

We may restrict attention to $\Psi(r)<4.086$. The arguments excluding other types and restricting the orientations apply throughout $r\le r_0$. In the remaining projection bounds, take the tangents at the new points $X,Y$ and move the angular breakpoint from $b_0$ to $b(h)$. At $h=t_0$, the linear system in five unknowns is nonsingular and all five components of the solution are positive. Thus the same five terms admit positive weights throughout a neighborhood. The elimination of $O,X$ remains valid for every angle. Indeed, as the trial angle varies, the coefficients of the two variables undergo a common rotation and scaling.

At the breakpoint $b(h)$, both bounds equal $\Psi(r)$ because the four width constraints and the two tangent constraints hold with equality. The comparisons at the other endpoints and the signs of the coefficients follow from strict inequalities verified by `check_support.py`, so they persist in a neighborhood. The same endpoint comparisons therefore give $\Phi(r)\ge\Psi(r)$.

Finally, use $b'(h)=-p_h/p_b$ and $dh/dr=r/h$. Since $p,L$ have degree at most two in each variable, centered differences with step size 1 give the partial derivatives exactly. The script `check_germ.py` yields the bounds on $\Psi'(r_0)$ stated above. $\square$

<a name="sec-r1"></a>

## R1. The optimal square reverses its direction of rotation once as the radius increases

[Contents](#contents) · [日本語で読む](jumps.md#sec-r1)

Set $a=5/2,\ H=3\sqrt3/2,\ D=H-a,\ t_0=H-r_0,\ R_\ast=(a+H)/2$. Let $\theta\in[0,\pi/4]$ be the angle between an axis of the square and the horizontal, and use $e=\tan(\pi/4-\theta)$ to parametrize the slope of a diagonal. In what follows, write $n=\sqrt{1+e^2}$.

**Theorem.** Let $e_\ast=D/(H+a)=26-15\sqrt3$. Over the entire interval $r_0\le r\le R_\ast$, the graph $(r,\Phi(r))$ is given by the following two formulas, taken in order.

$$
\begin{array}{c c c}
&e\text{ (direction of change)}&t\\ \hline
\mathrm I &0\ \longrightarrow\ e_\ast &(Ht_0-a^2e)/(H-ae)\\
\mathrm {II}&e_\ast\ \longrightarrow\ 0 &[D(1+e)+2ae^2]/(2n^2)\\
\end{array}
$$

$$
\boxed{\quad x=e(a-t),\qquad r=\sqrt{x^2+(H-t)^2},\qquad
\Phi(r)=\frac{\sqrt2}{n}(a+t-ex).\quad}
$$

The switch occurs at $r_1=\sqrt{1013/52-15\sqrt3/2}\simeq2.547624$, where $\Phi(r_1)=\sqrt{13}$. The minimum is attained throughout the entire range.

At $e=e_\ast$ both formulas give $t=5/4-9\sqrt3/13$. At the endpoints $e=0$ they give $(r_0,L_0),(R_\ast,L_{\ast})$, respectively. On interval I, three boundary points lie on the circle. On interval II, two points lie on one side of the square. These two contact conditions determine the optimal slope.

### Excluding all types except a 3–3 split at both ends

To prove the lower bound we may assume $S\le L_0$. In the notation of Section 7, take $u=(c,s),\ w=(-s,c)$ with $c\ge s\ge0$ and set $d=c-s$. From $5c\le S\le L_0<3.672$ we obtain $s>0.678,\ d<0.057,\ c+s>1.413$. With the center of the square at the origin, write $\alpha=(S-5c)/2,\ \gamma=(S-5s)/2$. Then $|X_u|\le\alpha,\ |X_w|\le\gamma$, and both components of $B$ have absolute value at most $S/2$. With $\tau=\cot(k\pi/6)$, substitute these bounds into

$$
F=(\tau c-s)X_u-(c+\tau s)X_w-(s+\tau c)B_u+(\tau s-c)B_w
$$

Writing $P=S(c+s)-5cs\le\sqrt2 L_0-5/2+5d^2/2<2.702$, we obtain

$$
\begin{array}{ccc}
k& F\text{ upper bound}&J\text{ upper bound}\\\hline
1,5&\sqrt3\{S(c+s)-5/2\}&3.47\\
2,4&P+(5\tau/2)(c^2-s^2)&4.81\\
3&P&5.81\\
\end{array}
$$

The bounds on $J$ use the lower bound for the area correction from Section 7. Since $J_1+J_2=10$, there are only two possibilities. Either $k=3$ at both ends, or $k=2,4$ at one end and $k=3$ at the other.

<a name="sec-r2"></a>

## R2. Constraints that hold even when the disk and square have different centers

[Contents](#contents) · [日本語で読む](jumps.md#sec-r2)

### Horizontal displacement in the mixed case

For the mixed type, the lattice condition of Section 10B holds for every radius. Specifically, $\sqrt3(F_1+F_2)/2\in\tfrac14\mathbb{Z}$, and the area correction bounds this quantity below by $4.6$. Hence

$$
F_1+F_2\ge19\sqrt3/6.
$$

If $k_1=4$, then $F_1+F_2\le2P$, a contradiction. Take $k_1=2,\ k_2=3$ and put $\delta_j=(X_j)_w+\gamma\ge0$. In the expression for $F$ in Section R1, the coefficient of $X_w$ is at most $-s$ at both ends. Thus

$$
F_1+F_2\le2P+2.042d-s(\delta_1+\delta_2).
$$

On the other hand, $(X_j)_x=c(X_j)_u-s(X_j)_w\ge-c\alpha+s\gamma-s\delta_j$ gives

$$
(X_1+X_2)_x\ge d\{5(c+s)-S\}-s(\delta_1+\delta_2).
$$

Since $C_1$ and $-C_2$ lie in the same disk, their horizontal separation is at most $2r$, so $(X_1+X_2)_x\le2r-5\le D<0.099$. Consequently

$$
F_1+F_2\le5.404+2.042d-\max(0,3.38d-0.099)
\le 5.404+\frac{2.042\cdot0.099}{3.38}<5.464 .
$$

This rules out the mixed type as well.

### Half the difference of two points on opposite sides

Since $k=3$ at both ends, we have $W=X_1+B_1+X_2+B_2\in\mathcal{E},\ -W_y\ge2H$. But $-W_y=F_1+F_2\le2P<5.404$ forces $W_y=-2H$, so $W_x$ is an integer. We have $|W_u|\le2S-5c,\ |W_w|\le2S-5s$. If $W_x\le-1$, then $|W_u|\ge c+2Hs$, whereas if $W_x\ge1$, then $|W_w|\ge s+2Hc$. Both contradict the preceding bounds. Hence $W=-2H\mathrm{i}$.

Setting $X=(X_1+X_2)/2=x-\mathrm{i} t$ gives

$$
A=X-a,\qquad B=(B_1+B_2)/2=-x-\mathrm{i}(H-t),\qquad C=X+a .
$$

Each of these points is half the difference of two actual marked points, such as $A_1,-A_2$. Translate the disk and the square independently to center each at the origin. Both then contain all three points and their negatives. It follows that

$$
(a+|x|)^2+t^2\le r^2,\qquad x^2+(H-t)^2\le r^2.
$$

Set $e=d/(c+s)<0.041$ and $q=S/\sqrt2$. Estimating the projections $-A\cdot u,\ -C\cdot w,\ -(C+B)\cdot w$ gives

$$
\boxed{\quad q\ge\max\{f,g,h\},\qquad
\begin{aligned}
nf&=(a-x)(1+e)+(1-e)t,\\
ng&=(a+x)(1-e)+(1+e)t,\\
2nh&=a+H+De .
\end{aligned}\quad}
$$

The third bound holds with equality when $B,C$ both lie on the same side of the square.

<a name="sec-r3"></a>

## R3. Minimizing the maximum of three projections

[Contents](#contents) · [日本語で読む](jumps.md#sec-r3)

### The optimal three points at a fixed slope

We have $|x|\le r-a<0.05$. Since $f,g$ increase with $t$, we minimize the lower bound by taking the smallest value allowed by the disk constraints, namely

$$
t=T(x):=H-\sqrt{r^2-x^2}
$$

For $|x|\le0.05$, we have $0<T<0.1$ and $|T'|<0.021$. The remaining condition is $|x|\le m$, where $m\ge0$ is determined by

$$
(a+m)^2+T(m)^2=r^2,\qquad T(m)=t_0-am/H
$$

Indeed, the left-hand side of the first equation increases with $m$. At $m=0$ it is at most $r^2$, and at $m=r-a$ it exceeds $r^2$. The second equation follows by subtracting the two circle equations.

With $t=T(x)$, the function $f$ decreases with $x$ and $g$ increases. They coincide when $e=x/(a-T(x))$, whose right-hand side is strictly increasing for $x\ge0$. Put $e_m=m/(a-T(m))$. For $0\le e\le e_m$, the minimum of $\max(f,g)$ occurs at this intersection and equals

$$
Q_r(e)=\frac{a+t-ex}{n}
=\frac{a^2-T(x)^2-x^2}{\sqrt{(a-T(x))^2+x^2}} .
$$

The numerator decreases, and the derivative of the squared denominator is $2xD/(H-T(x))$. Thus $Q_r$ is strictly decreasing. For $e\ge e_m$ the optimum occurs at $x=m$ and the minimum is $F_r(e)=f(e,m,T(m))$.

$$
\frac{\partial F_r}{\partial e}
=\frac{a-m-T(m)-e\{a-m+T(m)\}}{n^3}>2 .
$$

Thus if we consider $\max(f,g)$ alone, the optimal slope is $e_m$.

### When the third projection becomes active

As $r$ increases, both $m$ and $e_m$ increase. Solving $e=e_m$ gives the expression for $t$ on interval I, and at $r=r_1$ we have $e_m=e_\ast$. This already proves the lower bound in the theorem for $r\le r_1$.

For $r_1\le r\le R_\ast$, choose $e_2\in[0,e_\ast]$ from the formula for interval II. Denote the radius given by that formula by $\rho(e)$. Then

$$
4n^2\rho^2=(a+H)^2-e+5D^2e^2,\qquad
4n^4(\rho^2)'=e^2+(104-90\sqrt3)e-1.
$$

Thus $-1/5<\rho'<0$, so $\rho(e_2)=r$ has a unique solution. We have $e_2\le e_\ast\le e_m$, and the formula for interval II gives $Q_r(e_2)=h(e_2)$. For $e\le e_2$ we use the decrease of $Q_r$, and for $e_2\le e\le e_\ast$ we use the increase of $h$. Both cases give $q\ge h(e_2)$. Section R4 treats the remaining slopes.

<a name="sec-r4"></a>

## R4. The remaining slopes and two constructions attaining the bound

[Contents](#contents) · [日本語で読む](jumps.md#sec-r4)

### A larger slope gives no improvement

Suppose $e\ge e_\ast$. Writing $\psi=\arctan e$, we have

$$
h(e)=\frac{\sqrt{26}}2\cos(\psi-\arctan e_\ast).
$$

Since $\arctan$ is concave on the positive real axis, $0\le e-e_\ast\le e_\ast-e_2$ implies $h(e)\ge h(e_2)$.

In the remaining case $e-e_\ast>e_\ast-e_2$, the inequality $x\le m$ always gives $q\ge F_r(e)$. From the equation for $m$ in Section R3 we obtain

$$
0<\frac{dm}{dr}=\frac{r}{a+m-(a/H)T(m)}<1.1,\quad
\left|\frac{\partial F_r(e)}{\partial r}\right|
=\frac{(1+e)+(1-e)a/H}{n}\frac{dm}{dr}<3.
$$

We have $F_{r_1}(e_\ast)=h(e_\ast)$ and $r-r_1=\rho(e_2)-\rho(e_\ast)\le(e_\ast-e_2)/5$. Hence

$$
q\ge F_r(e)\ge h(e_\ast)+2(e-e_\ast)-3(r-r_1)>h(e_\ast)\ge h(e_2).
$$

This proves the lower bound for every orientation.

### Continuously deforming a single 42-gon

In the construction of Section 9, for each choice of $e,x,t$ in the theorem, set

$$
A=x-a-\mathrm{i} t,\qquad B=-x-\mathrm{i}(H-t),\qquad C=x+a-\mathrm{i} t
$$

Since $A+B=-a-\mathrm{i} H,\ B+C=a-\mathrm{i} H$ are constant, we can use the tables for both polygonal chains and the edge pairings unchanged. Center both the disk and the square at the origin. For each vertex $p=(p_x,p_y)$ we must verify

$$
|p|^2\le r^2,\quad |(1+e)p_x+(1-e)p_y|\le a+t-ex,\quad
|(e-1)p_x+(1+e)p_y|\le a+t-ex .
$$

On both intervals the script `check_right.py` clears the positive denominator of $t$, reducing the calculation to arithmetic in $\mathbb Q(\sqrt3)[e]$. For a polynomial of degree $b$, say $P$, consider

$$
(1+u)^b P\bigl(e_\ast u/(1+u)\bigr)
$$

If all the coefficients are nonnegative, then throughout $0\le e\le e_\ast$ we have $P\ge0$. If the constant term and the coefficient of $u^b$ are both positive, strict positivity holds even at the endpoints. The signs of the coefficients are determined by comparing squares of rational numbers.

This test verifies the containment inequalities above, the noncollinearity of adjacent edges and the separation of all 819 pairs of nonadjacent edges. The shoelace formula gives area $5\sqrt3$, and the 21 edge pairings yield 12 leaves and 10 triples. The disk of radius $R_\ast$ contains 24 points of the triangular lattice of Section 9. The 12 that are not leaves stay off the boundary throughout both intervals, and their winding numbers are zero at $e=0$ on each interval. Thus no extra lattice points enter the net. The gluing argument of Section 10 applies, and every lower bound is attained. $\square$

<a name="sec-2"></a>

## 2. Two local minima and a switch at which the value is continuous

[Contents](#contents) · [日本語で読む](jumps.md#sec-2)

### Small deformations cannot reduce the disk radius

Regard the closure of each net as a compact set, and let $d$ be the infimum of the Hausdorff distance over all rigid motions. If $d(N,M)<\varepsilon$, then after a suitable rigid motion, moving each side of a square containing $N$ outward by $\varepsilon$ gives a square covering $M$. Interchanging the two nets gives

$$
|S(N)-S(M)|\le2d(N,M).
$$

Let $s\in\{r_{\mathrm{A}},r_0\}$ be one of the jump radii, and let $N_s$ be an optimal net at that radius. If $R(N_s)<s$, then $S(N_s)\ge\Phi(s^-)>\Phi(s)$, a contradiction. Thus $R(N_s)=s$.

**Corollary.** The radius $R$ has at least two local minima that are not global minima. Indeed,

$$
R(M)<s\quad\Longrightarrow\quad
d(M,N_s)\ \ge\ \frac{\Phi(s^-)-\Phi(s)}2\
>\begin{cases}0.09223 & (s=r_{\mathrm{A}}),\\ 0.20677 & (s=r_0).\end{cases}
$$

Both radii exceed the minimum radius $5/2$. Since the argument allows other nets of the same radius, we make no claim that the local minima are strict.

### A corner at a point of continuity

At $r_1$ of Section R1, the left derivative of $\Phi$ is negative and the right derivative is zero. On interval I, setting $x=m$ gives $t=t_0-am/H$ and

$$
\frac{\Phi}{\sqrt2}=\frac{a^2-t^2-m^2}{\sqrt{(a-t)^2+m^2}} .
$$

At $r_1$, we have $m=e_*(a-t)$. With respect to $m$, the derivative of the numerator is $2(at/H-m)$ and that of the squared denominator is $2(a-t)a/H+2m$. Here $0.05<t<0.051,\ 0.047<m<0.048$, so the derivative of the quotient is negative, and $dm/dr>0$. On interval II we have $\Phi=\sqrt2 h(e)$ with $h'(e_*)=0,\ \rho'(e_*)<0$, so the right derivative is zero.

### Scope of the verification

Run `python checks/run.py jumps` to perform all the checks for this paper using only the Python standard library. The checks require neither drawing the figures nor searching for weights by linear programming. They cover the elimination of finitely many candidates, the signs of projections, and containment and gluing for explicit nets, among other things.

The geometric reductions from the earlier paper and the analytic arguments in this paper rely on the proofs in the text. The results have not been formalized in a proof assistant or independently peer reviewed, and their novelty relative to earlier work has yet to be established.
