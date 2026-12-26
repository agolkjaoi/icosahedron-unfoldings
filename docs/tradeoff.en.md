[日本語](tradeoff.md) · **English**

# How much smaller can the square be if we allow a slightly larger disk?

[Project overview](../README.en.md) · [Supplement D](../manuscripts/jumps.en.md)

Cut open a unit-edge regular icosahedron into one piece, allowing cuts across faces. The interior must be connected and free of overlap. Boundary contacts are allowed. Let $R(N)$ be the radius of the smallest disk containing the net $N$, and $S(N)$ the side length of its smallest enclosing square. The two containers may be positioned and oriented independently around **the same net**.

$$
\Phi(r)=\inf\{S(N)\mid R(N)\le r\}.
$$

Increasing the radius limit $r$ enlarges the feasible set, so $\Phi$ is nonincreasing. [Supplement D](../manuscripts/jumps.en.md) reports **at least two downward jumps** in the required side length as the radius increases by just $0.002$ from its minimum $a=5/2$. This note summarizes that unreviewed manuscript.

## Two jumps

| Radius limit | Radius | Left-hand limit $\Phi(r^-)$ | Value $\Phi(r)$ | Drop |
|---|---:|---:|---:|---:|
| $r_{\mathrm A}$ | 2.500373109 | 4.308023644 | 4.123543725 | 0.184479919 |
| $r_0$ | 2.501851166 | 4.085171367 | 3.671616669 | 0.413554698 |

The table gives nine decimal places. A net attains the stated value at each jump. The exact radii are

$$
r_{\mathrm A}=\sqrt{a^2+\left(\frac{\sqrt{303}}2-5\sqrt3\right)^2},
\qquad r_0=\frac{13}{3\sqrt3}.
$$

### Why does the function jump?

The cut tree has the 12 vertices as leaves. Near the two jumps, area bounds force a central edge separating the leaves into two groups of six. The two copies of this edge in the plane are 5 units apart. Let $k_1,k_2$ count the leaves on the first branch in boundary order at the two ends, respectively. This pair determines which configurations are possible.

1. **Up to the first jump.** Put $T=\sqrt{r^2-a^2}$. For type $(2,4)$, the two ends have opposite orientations. The horizontal offset imposed by the triangular lattice and the disk constraint require $\frac94+(5\sqrt3-3T)^2\le12r^2$. This first holds at $r_{\mathrm A}$. Until then, only type $(2,2)$ with matching orientations remains, up to symmetry. At the threshold a 42-gon attains the lower bound on the width for $(2,4)$ (§§L1–L3, M1–M2, B1–B2 and A1).
2. **Just before the second jump.** In addition to the six copies of the endpoints of the central edge, track the three copies of the first branching point on a four-leaf branch. Tangents to the disk and width constraints from the square give a lower bound. A family of nets with radii approaching $r_0$ from below establishes the left-hand limit (§§C1–C2 and D1–D2).
3. **At the second jump.** Type $(3,3)$ requires $r+T\ge3\sqrt3/2$. It becomes feasible when equality holds at $r_0$, and the value drops to $\Phi(r_0)=\sqrt2(a+\sqrt3/18)$ (§1 and §§R1–R4).

## Which intervals are settled?

- For $a\le r<r_{\mathrm A}$, set $\theta=\pi/6+\arctan(3T/(5-\sqrt3 T))$. Then $\Phi(r)=5\cos\theta+2T\sin\theta$. In particular $\Phi(a)=5\sqrt3/2$.
- **Part of the interval $r_{\mathrm A}<r<r_0$ remains unresolved.** An analytic formula holds sufficiently close to $r_0$ on the left (§G1). By monotonicity, the total size of any additional jumps is at most $\Phi(r_{\mathrm A})-\Phi(r_0^-)<0.03838$. Whether there are any remains open.
- Two formulas in §R1 cover $r_0\le r\le R_\ast=(5+3\sqrt3)/4$. The optimal square changes its direction of rotation at $r_1=\sqrt{1013/52-15\sqrt3/2}$. Here $\Phi(r_1)=\sqrt{13}$, and the function is continuous but not differentiable. For $r\ge R_\ast$, it is constant at $\Phi(r)=\sqrt2 R_\ast$.

## Local minima of the radius

Let $d$ be the infimum of the Hausdorff distance between the closures of the nets after rigid motions. Moving the four sides of a square outward gives $|S(N)-S(M)|\le2d(N,M)$. At a jump $s$, an optimal net $N_s$ satisfies $R(N_s)=s$ and

$$
R(M)<s\quad\Longrightarrow\quad
d(M,N_s)\ge\frac{\Phi(s^-)-\Phi(s)}2.
$$

Reducing the radius therefore requires moving more than $0.09223$ from the first net or more than $0.20677$ from the second in this metric. Both nets are local minima above the global minimum. Other nets of the same radius may lie arbitrarily close.

## What the checks establish

The [branch elimination check](../checks/supplied/check_prune.py) uses 111 supplied integer certificates. Separate checks cover [the first jump construction](../checks/supplied/check_first.py), [the lower bound on width at the left-hand limit](../checks/supplied/check_support.py), and [the interval from the second jump onward](../checks/supplied/check_right.py). The geometric reduction to finitely many candidates and the limiting arguments still depend on the proofs in the manuscript.
