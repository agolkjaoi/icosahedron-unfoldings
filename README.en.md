[日本語](README.md) · **English**

# The smallest disk and square that can hold a net of a regular icosahedron

Take a regular icosahedron with unit edges. Cut it open into one flat piece, allowing cuts across the faces. How small can a circular or square sheet of paper be and still hold the entire net?

**The smallest disk has radius 2.5. The smallest square has side length about 3.605. No single net attains both minima.**

![Two optimal nets at the same scale. The net on the left touches its circle at four points. The net on the right reaches opposite corners of its square.](figures/containers.svg)

The net on the left keeps 18 faces intact and bisects the other two. The boundary on the right has 42 sides. Solid lines mark cuts, dashed green lines mark folds, and orange dots mark the endpoints of diameters. [Code for the figure](tools/draw_containers.py)

> **Research notes, 26 December 2026. Not peer reviewed.** A net covers the entire surface exactly once. Its interior must be connected and free of overlap. Boundary contacts are allowed. The net may be translated and rotated independently in each container.

## What happens if we put the same net in the other container?

For a net $N$, let $R(N)$ denote the radius of its smallest enclosing disk and $S(N)$ the side length of its smallest enclosing square.

| Quantity minimized first | Minimum | What the other container must accommodate |
|---|---|---|
| Disk radius $R$ | $5/2$ | $S\ge 5\sqrt3/2\approx4.330127$, with equality on the left |
| Square side length $S$ | $(5+3\sqrt3)/(2\sqrt2)$ | Every optimal net has $R=(5+3\sqrt3)/4\approx2.549038$ |

When the disk is optimal, the closure of the net contains the endpoints of two diameters that meet at 60°. When the square is optimal, the closure reaches two opposite corners. These contact conditions explain why the two minima are incompatible.

## How to read the proof

1. Start with §§1–2 of [From a cut tree to the two optima](manuscripts/containers.en.md#sec-1). A tree with 12 leaves and a signed area formula let us handle cuts that cross faces.
2. Read §§1–8 of [A proof of the lower bounds by hand](manuscripts/lower-bound.en.md#sec-1). The five faces around each vertex impose constraints on a lattice. If an edge of the tree separates the leaves into two groups of six, the two copies of that edge are at least 5 units apart. There is also a [shorter proof of §3 by projection onto two faces](docs/review.en.md#two-faces).
3. Return to §§6–10A of [From a cut tree to the two optima](manuscripts/containers.en.md#sec-6) for the remaining tree types, the two minima and the equality conditions. The coordinates and edge identifications of the two constructions can be checked directly.

### Two further questions

**What if the disk is slightly larger?** Let $\Phi(r)$ be the infimum of the square side length over nets that fit in a disk of radius $r$. Supplement D reports at least two downward jumps in $2.5\le r<2.502$. Part of the interval between them remains open. [Results and open questions](docs/tradeoff.en.md) · [Proof in Supplement D](manuscripts/jumps.en.md)

**What happens at period 5?** The 155,520 difference vectors attaining equality fall into 31,104 classes modulo 5. The five shortest representatives of each class form a regular 4-simplex. The doubled class gives a second simplex in an orthogonal subspace. These counts refer to lattice vectors. The number of realizable nets remains unknown. [Period 5 and the two simplices](docs/period-five.en.md)

## Run the checks

The checks use the Python 3.10+ standard library. From the repository root, run

~~~sh
python checks/run.py core
python checks/run.py --compare
~~~

The first command checks the local calculations in the lower-bound argument and both constructions. The second runs all 15 checks and compares their output with the saved logs. [Check descriptions, commands and limitations](checks/README.en.md)

The proof of the lower bounds avoids large-scale enumeration of lattice points. The scripts verify finite conditions for the constructions and supplementary results. The reduction from continuous configurations to those conditions requires a mathematical argument. Independent verification of the analysis in Supplement D and a comprehensive literature review are still pending.

[Sources and editorial decisions](docs/provenance.en.md) · [Review notes and related work](docs/review.en.md)
