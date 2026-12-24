# v8.1 method use on a real edit and finite pairing inputs

Scope is an integration exercise on the December worktree. No original search or full report verification was attempted.

## Routing

I started at `base/skills/mathrsi-research/SKILL.md` (lines 85, 99 and 203). The domain table in `docs/DOMAIN_ROUTING.md` sends a distance failure to `mathrsi-degree-diameter` and a marked cube path to `mathrsi-hypercube-hamilton`. The new route-loop section “When one repair keeps undoing another” requests a shared conflict. Prove §2 asks the solver to change the linked choices together and report regressions. Verify §1 “Checking a local edit” requires a difference from the verified graph and a reason that the complement survives.

## Degree–diameter

1. **Route.** Appendix F, `case-studies/degree-diameter/paper/sections/F_followup.tex`, records two pairs competing for the last edge of the inserted vertex. Following `dd-transfer-diagnosis` and `dd-construction` → `references/construction-mathematics.md` §10, I inspected old-to-old edits that let both routes avoid the new vertex. The historical failed trial is a description. The tests below remove edges from the actual delivered graph.
2. **Prove.** I read the supplied adjacency and final edge list and compared their exact difference with the recipe. The 3,783-vertex source has 20,796 edges. Removing 93 and adding 76, including 11 at vertex 3783, gives 20,779 edges, degree 10 at 66 vertices and 11 at 3,718. The paths 98–894–1586–3355–3562 and 761–1058–2864–1975–1987 each use exactly one new old-to-old edge, respectively 3355–3562 and 1975–2864. Both avoid vertex 3783.
3. **Verify.** `dd-obstruction-certificate` → `references/obstructions-and-certificates.md` §9 gives radius one for D=4. The 184 deleted-edge endpoints have 1,528 vertices in their closed source neighbourhood. Checking those plus the new vertex required 1,529 roots. All reached the whole graph by depth four. Separate bitset expansions on every source and final root gave diameter four in both cases. The final distance histogram 20,779 / 200,608 / 1,819,869 / 5,116,180 matches `followup/evidence/small/3784-distances.json`.
4. **What the choice changes.** Removing just the first repair breaks 2 old pairs, including 98–3562. Removing just the second breaks 6, including 761–1987. Removing both breaks 8. All three edits pass a new-root-only test. The same affected set catches every failure because these edits undo additions and leave the source deletions identical. The correct next action in these trials is to repair old paths, keeping the new vertex’s full degree budget fixed. Counts measure roots and pairs, without a runtime speedup claim.

For degree 15 I read `case-studies/degree-diameter/evidence/diameter_six/15-source-distances.json`, `15-distance.txt` and `15-edge-replay.txt`. The source report covers 1,020,106,858,980 unordered pairs at diameter six. The two deletions have four radius-two source balls of 226 vertices each and a union of 844. The archived report checks these and both new vertices, whose mutual distance is six. This consumes recorded evidence only. I did not reconstruct this million-vertex graph.

## Hamilton

The Hamilton SKILL §1 points to `references/mathematics.md` and `references/q7-closure-methods.md` §7. A prescribed path with free start and opposite-parity target (possibly covered) goes straight to Proposition 2 for n ≥ 2 and exactly 2 or 4 holes. For arbitrary Q7 cycle inputs, add available cube edges to maximality, then apply Propositions 3 and 4 to the entire maximal matching of size at least 47. Neither branch solves unrestricted P7.

I applied the survivor rule from `mathrsi-prove/references/actual-input-coverage.md` to finite test inputs. On labels 0–5, the cuts {0,1} and {2,3} leave three even cells. Direct enumeration of all 15 pairings found just (01)(23)(45) escaping both. The cut {0,2} crosses that survivor, gives four singleton cells and one doubleton, and leaves no survivor. Thus prefer the third cut over duplicate cuts. Actual use still needs universal blocks and all choices of one closed cut per partition.

For Lemma 14, the synthetic test uses α=β=1, h=2, Y and the B pool both {0,1,2}, Z and the A pool both {3,4,5}. A rejects only x+3 for each x. B accepts {3}, {4}, {3,5} respectively. The comparison gives 3>2 and direct evaluation yields just (x,t)=(2,3). In a proof require at least one side to have full reception and both to accept those same sets. With no strict surplus, keep unresolved relative positions. These test inputs exercise the combinatorics independently of any assertion that a cube realizes these pools.

## Reproduce the graph check

From the worktree root, with Python 3.10 or later, run the following in Python.

```python
from pathlib import Path
import json
from collections import Counter
from functools import reduce
from operator import or_
from itertools import pairwise
base=Path("case-studies/degree-diameter/followup")
d=base/"reproduce/small/inputs"
rows=[list(map(int,l.split())) for l in (d/"PUBLIC3783.adj").read_text().splitlines()]
assert [r[0] for r in rows]==list(range(3783))
assert all(len(r)==len(set(r)) for r in rows)
arc={(r[0],j) for r in rows for j in r[1:]}
assert {(j,i) for i,j in arc}==arc
G={(i,j) for i,j in arc if i<j}
L=(base/"graphs/graph_11_4_3784.edges").read_text().splitlines()
H={tuple(map(int,l.split())) for l in L[1:]}
assert all(0<=i<j<3784 for i,j in H) and len(H)==len(L)-1==20779
recipe=json.loads((d/"RECIPE_3784.json").read_text())
assert H-G==set(map(tuple,recipe["add"])) and G-H==set(map(tuple,recipe["remove"]))
def adj(n,E):
 a=[set() for _ in range(n)]
 for i,j in E:
  a[i].add(j)
  a[j].add(i)
 return a
def reach(a):
 r=[1<<i for i in range(len(a))]
 counts=[]
 for k in range(4):
  old=r
  r=[reduce(or_,(old[j] for j in row),old[i]) for i,row in enumerate(a)]
  counts.append(sum((x^y).bit_count() for x,y in zip(old,r))//2)
 return counts,r
g,h=adj(3783,G),adj(3784,H)
defects={v for e in G-H for v in e}
R=defects.union(*(g[i] for i in defects))
print('source/final edges, delete, add, add-new, touched endpoints, old roots, total roots:', len(G),len(H),len(G-H),len(H-G),len(h[-1]),len(defects),len(R),len(R)+1)
print('final degrees:',Counter(map(len,h)))
for a in [g,h]:
 counts,r=reach(a)
 assert all(x.bit_count()==len(a) for x in r)
 print('distance hist for',len(a),counts)
 if a is h:
  ref=json.loads((base/"evidence/small/3784-distances.json").read_text())
  assert counts==list(ref["pairs_by_distance"].values())
for i in R|{3783}:
 seen=frontier={i}
 for _ in range(4):
  frontier=set().union(*(h[j] for j in frontier))-seen
  seen=seen|frontier
 assert len(seen)==3784
for path in [[98,894,1586,3355,3562],[761,1058,2864,1975,1987]]:
 edges={tuple(sorted(e)) for e in pairwise(path)}
 assert edges<=H and max(path)<3783 and len(set(path))==5
 print('4-step paths valid',path,'new edges',edges-G)
for removed in [{(3355,3562)},{(1975,2864)},{(3355,3562),(1975,2864)}]:
 K=H-removed
 assert G-K==G-H
 count,r=reach(adj(3784,K))
 bad=[(i,j) for i,row in enumerate(r) if row.bit_count()<3784 for j in range(i+1,3784) if not row & (1<<j)]
 assert all(x in R or y in R for x,y in bad) and r[-1].bit_count()==3784
 print(removed,'bad pairs',len(bad),'includes 98/3562?',(98,3562) in bad,'761/1987?',(761,1987) in bad,'unreachable from new root',3784-r[-1].bit_count())
```
