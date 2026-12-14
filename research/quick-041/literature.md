[Problem 041](../../problems/041.md) · [Original attempt](README.md) · [Routing test and reproduction](routes.md)

# Which ideas could force one simple cycle?

**Literature review · 15 December 2026 · Open.** This is [Erdős problem 64](https://www.erdosproblems.com/64). The target is a single simple cycle of length $2^k$ for some $k\ge 2$ in every nonempty finite simple graph of minimum degree at least three. Neither the review nor the calculations here settle that question.

## What we rediscovered

The following sources predate the attempt that began on 14 December at about 22:36 UTC. They establish overlap at the level of the statements. We have not determined the earliest authorship of either result or replayed the external Lean projects.

| Result from our attempt | Earlier public evidence | Implication |
| --- | --- | --- |
| Edge-disjoint cycles with power-of-two total length | A [28 November Lean declaration](https://github.com/feixing-Aemeath/erdos-gyarfas-lean4/blob/2bf20e531e3d4551026ddd8cdda441042cfd6db3/ErdosGyarfas/Algebraic.lean#L1199) states the even-subgraph version. A [29 November declaration](https://github.com/Prixkuri/Erdos-64/blob/8d41cb4ca7a4570541980f94cfcc91fdd58533c6/lean/Erdos64/CycleDeletion.lean#L332) allows a specified edge to be avoided in a connected graph. [Michael Devine, 10 December](https://zenodo.org/records/25075222), also uses binary divisibility and connected deletion. | We should give up any claim of novelty for the theorem. Decomposing an even edge set into cycles is standard. |
| A simple power cycle given disjoint pentagons covering the vertices | The Prixkuri archive already had the [cubic argument with the same four-turn pattern](https://github.com/Prixkuri/Erdos-64/blob/a4b5e6d7df34ad1440168fab63345ff9bfca5c72/docs/notes/pentagon-factor.zh.md) and [the general minimum-degree result](https://github.com/Prixkuri/Erdos-64/blob/a4b5e6d7df34ad1440168fab63345ff9bfca5c72/docs/notes/pentagon-factor-min-degree.zh.md) at 06:09 UTC on 14 December. Its [English Theorem 2](https://github.com/Prixkuri/Erdos-64/blob/a4b5e6d7df34ad1440168fab63345ff9bfca5c72/docs/chapters/short-cycles.en.md) allows one uncovered vertex. | The higher-degree routines differ, but the statement was already covered. The archive describes partial formalization. |
| A fixed power selected from cycle rank can exceed the circumference | [Section 6.21 of the same archive](https://github.com/Prixkuri/Erdos-64/blob/55cfce1e997c45b630725a16569e40396530f357/docs/chapters/expansion.en.md) applies a [Bondy–Simonovits construction](https://users.renyi.hu/~miki/BondySimLongest.pdf#page=2) to 3-connected cubic graphs. | Even the number of cycles required at the selected scale can grow without bound. Smaller powers may still occur as single cycles. |

[Dogukan Arisan's 12 December collection](https://github.com/didikana/ErdosGyarfasResults/tree/f3d677a448a6836609ebf8d1a419c1fbc5f4e82a) provides further comparisons. Paper [10](https://github.com/didikana/ErdosGyarfasResults/blob/f3d677a448a6836609ebf8d1a419c1fbc5f4e82a/10-binary-weights/main.pdf) addresses total length. Paper [12](https://github.com/didikana/ErdosGyarfasResults/blob/f3d677a448a6836609ebf8d1a419c1fbc5f4e82a/12-pentagons/main.pdf) uses a matching on pentagons and allows vertices outside those pentagons. Its matching hypothesis matters.

## The most useful gap is between local choice and a common route

1. **Find many places where a route can change.** [Nostos, 29 November](https://zenodo.org/records/24635956), reports an absolute girth threshold and linearly many vertex-disjoint cycles of bounded length in any counterexample. The [Lean statements](https://github.com/Prixkuri/Erdos-64/blob/8d41cb4ca7a4570541980f94cfcc91fdd58533c6/lean/Erdos64/FixedGirthConclusion.lean#L24) have no upper degree restriction. This supplies candidate locations. A cycle visiting them may enter and leave at unhelpful vertices.
2. **Control which locations can be used together.** [Ahn, Jaffke, Kwon, de Lima and Park, October 2026](https://arxiv.org/abs/2610.22967), give a choice between mutually separated even cycles and a small set whose closed neighborhood meets all even cycles. [Ahn and Kwon](https://arxiv.org/abs/2608.22349) give a related result for long cycles meeting a marked set. One could mark useful exits and use the small-neighborhood outcome to locate possible separations. Neither theorem produces one cycle passing through many chosen exits. High-degree vertices can have very large neighborhoods.
3. **Keep the path simple while controlling its length.** [Liu and Montgomery](https://arxiv.org/abs/2010.15802) force intervals of even lengths at high average degree. [Draganić, October 2026](https://arxiv.org/abs/2610.16572), develops local tree embeddings that can undo earlier choices inside hybrid expanders. The extraction theorem requires growing average degree. A direct citation cannot justify the same step at degree three. A more focused target is to reroute inside a well-connected part while recording exactly which outer vertices must stay unused.
4. **Use arithmetic only after the routes are compatible.** [Chen, Mao and Zhang](https://arxiv.org/abs/2503.19299) give constructive results on arithmetic progressions in sumsets and subset sums. [Carpenter, Defant and Kravitz, May 2026](https://arxiv.org/abs/2605.05498), study what forces unusually few distinct subset sums. Repeated increments need care because a set theorem may require distinct elements. A long progression alone can miss all powers of two, as the multiples of three demonstrate.

The [common-cycle discussion in §6.49](https://github.com/Prixkuri/Erdos-64/blob/55cfce1e997c45b630725a16569e40396530f357/docs/chapters/ports.en.md) distinguishes simultaneous choices on one cycle from choices available only two at a time. This is the distinction a general argument must preserve.

## A testable obstruction to shortening

An [archive note on simultaneous reductions](https://github.com/Prixkuri/Erdos-64/blob/55cfce1e997c45b630725a16569e40396530f357/docs/notes/eg64-even-cycles-from-paired-degree-three-vertices.en.md) reports many simple even cycles just above powers in a hypothetical minimum-order counterexample of bounded maximum degree. Its method covers a grid of local reductions by affine hyperplanes and then uses a matching argument to assign distinct cycles. The statement concerns distinct cycles, which may have equal lengths. The archive labels it a written result.

Suppose a simple cycle has length $P+2s$, with $P$ a power of two at least four and $s\ge1$. Consider an arc of $a\le b$ edges that can be replaced by a simple path of $a-2$ edges between the same endpoints whose interior avoids the entire cycle. Include both routes and their endpoints in the support of the replacement.

- If $s$ replacements have disjoint supports, simultaneous replacement gives a simple $P$-cycle.
- Otherwise take any maximal packing. Its union meets every replacement and has at most $(2b-2)(s-1)$ vertices. Indeed each support has at most $2a-2$ vertices and the packing has size at most $s-1$.

This elementary observation suggests looking for concentrated obstructions to shortening. It does **not** make the union a graph separator. The [370-vertex test](routes.md) demonstrates why we should also try the next higher power. There are 488 cycles of length 34 and no 32-cycle. Every one of those 488 cycles admits a lift of length 64 along the same route through the pieces.

## Two other mathematical directions

**Coding theory and statistical mechanics.** For an even edge set $F$ let $r(F)$ be its binary cycle rank. Form the polynomial

$$
Z_G(t,q)=\sum_{F\text{ even}} t^{|F|} q^{r(F)}.
$$

The coefficient of $t^m q$ counts simple cycles of length $m$. Every nonempty even set decomposes into edge-disjoint cycles, which give independent vectors. Rank one therefore forces exactly one cycle. In a cubic graph the rank equals the number of nonempty loops. This is a finite loop-counting interpretation, related to [loop models](https://arxiv.org/abs/1412.8326). For general graphs the relevant quantity is rank, since two cycles can share a vertex.

[Arisan's paper 24](https://github.com/didikana/ErdosGyarfasResults/blob/f3d677a448a6836609ebf8d1a419c1fbc5f4e82a/24-even-codes/main.pdf) studies support-minimal words in short even projective binary codes. Its length and code hypotheses restrict the result. [Cooper and Okur](https://arxiv.org/abs/2502.00867) give an alternating cancellation for connected Eulerian digraphs. Their theorem has directed hypotheses. It is an idea for isolating the right term, with no automatic nonvanishing conclusion in our setting.

**Groups and graph covers.** [Burkhart, November 2026](https://arxiv.org/abs/2611.05060), proves the conjecture for Cayley graphs of odd order and for Cayley graphs of finite nilpotent groups. The [formalization](https://github.com/burkh4rt/Cayley-Erdos-Gyarfas-Formalized/blob/main/Challenge.lean) specifies the statements it covers. Any counterexample search among covers should check what group relations force and whether the lifted walk repeats vertices. A group identity alone gives closure.

## What the public discussion added

The [11 December X announcement](https://x.com/CircumjovialLLC/status/2131206358959820912) led directly to Devine's archived paper and Lean files. A [12 December thread on attempted constructions](https://x.com/Singularitycel5/status/2131859812056965615) suggested checking 370-vertex examples and counting 64-cycles. We used the cited graph data and our own counts. [Avery Carr's post](https://x.com/ATCarrMath/status/2132327099486687447) describes unsuccessful agent runs. Those reports carry no proof weight. The [specialist forum](https://www.erdosproblems.com/forum/thread/64) gives background on earlier partial results.

## Recommended next experiment

Track all attainable lengths between actual attachment vertices of a piece. For a piece that a cycle can enter more than once, also record the simultaneous vertex-disjoint paths and which boundary vertices they pair. Reject choices that close a separate cycle too soon. Try to prove that these data either allow a common simple route reaching a power in **either** direction, or identify a smaller graph to which minimality applies. The hard step is proving that arbitrary minimum-degree-three graphs admit enough compatible routes, including across sparse cuts and high-degree vertices.
