[日本語](README.md) · **English**

# Running the checks

[Project overview](../README.en.md) · [Sources and scope](../docs/provenance.en.md)

Run any of the following commands from the repository root. The checks were tested with Python 3.10.10. The standard verification mode uses only the standard library and requires neither external services nor numerical optimization.

~~~sh
python checks/run.py core
python checks/run.py lattice
python checks/run.py jumps
python checks/run.py
python checks/run.py --compare
~~~

With no arguments the runner executes all 15 checks. The `--compare` option also compares standard output with the saved logs. If output formatting differs between Python versions, inspect the diff separately from the checks themselves. When running individual scripts, leave assertions enabled by omitting `-O` and `-OO`.

## Lower bounds and constructions · core

[Reference output](reference/core.txt)

| Check | What it tests |
|---|---|
| [check_hand](supplied/check_hand.py) | Configurations of the five incident faces, matrices, reflections, both classes of norm 21 and the counts at equality |
| [verify_ico_two_faces](independent/verify_ico_two_faces.py) | The 48 local configurations allowing zero edge vectors, and the projection formulas for two faces |
| [check_icosa_net](supplied/check_icosa_net.py) | The 22 pieces of the disk construction, their correspondence to the 20 faces, disjoint interiors, connectivity and containment |
| [verify_ico_diamond](independent/verify_ico_diamond.py) | The 819 pairs of nonadjacent sides of the 42-gon, area, containment in the square, lattice points and 21 side pairings |

The last check concerns the optimal square. The conclusion that the surface covers the icosahedron exactly once uses the geometric argument in [Part B, §10](../manuscripts/containers.en.md).

## Branches and lattice vectors · lattice

[Reference output](reference/lattice.txt)

| Check | What it tests |
|---|---|
| [verify_ico_shells](independent/verify_ico_shells.py) | Direct counts of the vectors satisfying (I) at equality, giving 648 and 155,520 |
| [verify_ico_period5](independent/verify_ico_period5.py) | All regular classes modulo 5, the regular 4-simplex in each class, orthogonality to the doubled class, and the 7,776 lines over the field with five elements |
| [check_ico_branches](supplied/check_ico_branches.py) | The earlier checks of short branches and periods from Part B, retained for comparison with the revised proof |

## Two jumps · jumps

[Reference output](reference/jumps.txt) · [Supplement D](../manuscripts/jumps.en.md)

| Check | What it tests |
|---|---|
| [check_left](supplied/check_left.py) | The construction from the minimum radius up to the first jump |
| [check_mix](supplied/check_mix.py) | Constants and inequalities for the mixed case in §§M1–M2 |
| [check_prune](supplied/check_prune.py) | Elimination of candidates in §B2 using the saved [integer certificates](supplied/pruning.json) |
| [check_corner](supplied/check_corner.py) | The construction and deformation used for the left-hand limit at the second jump |
| [check_first](supplied/check_first.py) | The 42-gon at the first jump |
| [check_support](supplied/check_support.py) | Width bounds on three angular intervals |
| [check_germ](supplied/check_germ.py) | Identities and the derivative just to the left of the second jump |
| [check_right](supplied/check_right.py) | The two families from the second jump onward and the transition between them |

Each script checks a finite set of conditions. See the manuscripts for the reduction to these candidates, the limiting arguments and the covering argument. The standard run uses existing certificates and skips the optional drawing routines in the original scripts.

## Reproduce the comparison figure

~~~sh
python -B tools/draw_containers.py
~~~

The [drawing script](../tools/draw_containers.py) checks both constructions and draws the [comparison figure](../figures/containers.svg) from the same coordinates. The geometric checks use exact values before rounding for SVG display.

## Check the two language editions

~~~sh
python tools/check_docs.py
~~~

The [documentation check](../tools/check_docs.py) checks that each page has a translation, verifies local links and section switches, and compares mathematical expressions and their multiplicities. It skips translated labels inside formulas. The meaning of the prose and the validity of the proofs require separate review.
