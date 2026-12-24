# MathRSI v8.1 · More effective search and verification

[Version history](../development/README.md) · [Fixed v8 notes](V8_CHANGES.md) · [Research results](../case-studies/README.md) · [Implementation and actual use](../development/evolution/v8-1-20261220/EVOLUTION.md)

v8.1 is the first numbered minor update on the v8 line. Integer versions mark substantial shared workflow or capability changes; minor versions collect concrete compatible Base/plugin improvements and new results. Each new release tag fixes a snapshot. Earlier tags and dated research provenance stay intact. Small corrections can land directly on main. This update retains five solving stages, six plugins and seven research cases.

## Base improvements

- **Escape competing repairs.** A concrete recurring conflict identifies the scarce shared resource and the earlier frozen choice forcing it. Reassign that choice and dependent variables together, compare the completed move on the same original objective, and retain failures and costs. [Route loop](../base/skills/mathrsi-route-loop/SKILL.md#when-one-repair-keeps-undoing-another)
- **Choose the next proof gate from surviving obstructions.** Keep real objects that escape all current tools. Try inexpensive structural gates before investing in expensive rank, enumeration or solver calls on the residual domain. [Actual input coverage](../base/skills/mathrsi-prove/references/actual-input-coverage.md#用存活障碍选择下一项工具)
- **Exact incremental checking.** Prove which inputs can fail after a cumulative edit to a certified object. If the affected set is fixed across repair candidates, calculate it once for the search. Compare the exact final difference to the source, check the affected set and all new inputs, and retain the proof of inheritance for the complement. [Verify](../base/skills/mathrsi-verify/SKILL.md#checking-a-local-edit)

## Degree–Diameter · 15 December

Twelve later constructions supplement the November catalog of 44 parameter pairs. Nine are recorded in the 8 December Comellas table history. The previous (12,5) construction grows from 42,433 to 42,438; (15,6) reaches 1,428,363. The new DD references teach joint clique-location/incidence moves, routing around competing last-edge demands, common anchors, and the exact source-distance-ball reduction after edge deletions. The 1,428,363-vertex example verifies 844 affected old roots and two new roots using the certified source distance bound. Original distance checks and Lean import logs have individual scope. The 42,438 extension has no complete Lean proof. [Preprint](../case-studies/degree-diameter/paper/main.pdf) · [Follow-ups](../case-studies/degree-diameter/followup/README.md) · [Construction](../plugins/degree-diameter/references/construction-mathematics.md#10-reassigning-scarce-connections) · [Certificate](../plugins/degree-diameter/references/obstructions-and-certificates.md#9-checking-distances-after-edge-deletions)

## Ruskey–Savage · 20 December

The new PDF proves the exact minimum 47 for inclusion-maximal Q7 matchings (combinatorial argument and attainment). Its ≥47 dense theorem and monotone completion supply a new route to full R7, already received in November. Proposition 2 gives the two/four-hole path theorem with an uncovered start and any opposite-parity target in any dimension n ≥ 2. The Hamilton plugin records these results plus the odd-cell partition test and two-sided clique comparisons. P7, seven-direction lifting and the general conjecture remain open. The report's computational classifications have no new replay package here; the earlier November E38 replay remains separate. [Report](../papers/ruskey-savage-q6-q7-20261220.pdf) · [Q7 scope](../case-studies/ruskey-savage-q7/README.md) · [Hamilton methods](../plugins/hypercube-hamilton/skills/mathrsi-hypercube-hamilton/references/q7-closure-methods.md#7-the-december-report)

## Other inherited main updates

The AJT preprint through dimension 13 (full Lean through 12, certificate implication conditional at 13) and ECC 251 improved lower bounds (191 standalone, 60 conditional) were received in earlier v8 main follow-ups. They are included in this cumulative snapshot, retaining their respective dates and evidence. [AJT](../case-studies/ajt/README.md) · [ECC report](../papers/ecc-251-lower-bounds-20261218.pdf) · [Earlier follow-ups](V8_CHANGES.md).

The version describes when the shared skills and results enter this repository. It does not establish that the contributing research ran on v8.1.

## Property B technical report · 21 December 2026 (main)

The 42-page December report presents the established eight finite lower bounds and the uniform Lean theorem for every k ≥ 12, including the explicit closed-form lower-order gain. The report and clean LaTeX source bundle are now linked from the research case, papers index and home page. [PDF](../case-studies/property-b/paper/paper-propertyb-mathrsi.pdf) · [Source ZIP](../case-studies/property-b/paper/PropertyB_MathRSI_Report.zip).
