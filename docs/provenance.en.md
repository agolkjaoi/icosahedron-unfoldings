[日本語](provenance.md) · **English**

# Sources and editorial decisions

[Project overview](../README.en.md) · [Checks](../checks/README.en.md)

This repository brings together the work on the regular icosahedron from the 26 December 2026 Japanese compilation *A proof by hand of the enclosure lower bounds for the regular icosahedron* and subsequent review notes. Claude, GPT and Codex contributed to drafting and review. The revision incorporates the $E_8$ approach and the formula for exchanging paths in a star suggested during a review by Claude. The work has not undergone independent peer review.

The English edition follows the Japanese text. Use the language links at the top of each page or next to a section heading in the three manuscripts to compare the two versions. Both editions share the same checks and data.

## How the files relate to the manuscripts

| File | Contents and editorial changes |
|---|---|
| [containers.en.md](../manuscripts/containers.en.md) | Part B, §§1–2, the vertex numbering from §3 and §§6–10A. The revised proof replaces the computational lower bounds in the original §§3–5. |
| [lower-bound.en.md](../manuscripts/lower-bound.en.md) | Introduction and §§1–10 of the revision. The assumptions on paths and choices of lifts are explicit. The symbol $\eta$ for the purely imaginary element of the triangular lattice follows the addendum. |
| [jumps.en.md](../manuscripts/jumps.en.md) | Supplement D, from the main theorem through the final §2. The order and section labels follow the manuscript. Commands refer to the checks in this repository. |
| [review.en.md](review.en.md) | Review of the revision, including an alternative proof of §3 using orthogonal projection onto two faces |
| [period-five.en.md](period-five.en.md) | Addendum on regular classes of period 5 and two orthogonal regular 4-simplices |
| [tradeoff.en.md](tradeoff.en.md) | Overview of the results in Supplement D and the interval that remains open |

The editors expanded the custom TeX macros and converted the formulas to GitHub Markdown. The original separate illustrations are omitted. The new comparison figure uses coordinates from the two verification scripts. Supplement D strengthens the jump estimate in §10B of Part B. The repository omits material on other solids, requests for review and duplicate logs.

## Where the checks came from

The [supplied checks](../checks/supplied) comprise 11 Python scripts and the pruning certificates extracted from the compilation. The [four independent checks](../checks/independent) use the formulas and coordinate tables. Part B mentions `check_icosa_diamond.py`, but the code section of the compilation did not include that file. The new `verify_ico_diamond.py` checks the 42-gon for the optimal square directly from the coordinate table. The [reference directory](../checks/reference) contains the output of all 15 checks, grouped by topic.

To identify the original compilation, use the following details.

- Original filename — `icosahedron_review_reply_ja.md`
- SHA-256 of the file as received — `7fe2c049f00743857956745cda6a21fb82ac04b3c75100f6cb44cc52a632b6a1`

Before public release, confirm the authorship, sources and distribution terms for each manuscript.
