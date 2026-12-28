Norin and Sun answered the question (arXiv 1602.04370) and described the graphs with equality; these have an even number of vertices. What is added here is the same description for odd n, where the largest possible value is (n² − 1)/4: besides the expected graphs there is a second family, built around a 5-cycle.

**Statement.** For a graph G on n vertices let α₁ be the largest number of edges with at most one in every triangle of G, τ₁ the least number of edges that meet every triangle, and τ_B ≥ τ₁ the least number of edges whose deletion makes G bipartite. Problem 621 (Erdős, Gallai, Tuza) asks whether α₁ + τ₁ ≤ n²/4.

**Known.** Norin and Sun proved α₁ + τ_B ≤ n²/4, with equality if and only if G is a join of balanced complete bipartite graphs K_{t,t}. For odd n this gives α₁ + τ_B ≤ (n² − 1)/4. Their paper does not treat which graphs of odd order attain this value. Erdős, Gallai and Tuza already named examples of equality, among them K_{m,m} with one more vertex joined to all others; it has odd order and attains (n² − 1)/4. The [plasma-ai/erdos page](https://github.com/plasma-ai/erdos/blob/main/wiki/problems/extremal_graph_theory/E0621/_index.md) of the problem mentions the classification for ⌊n²/4⌋ as a separate question that it does not answer.

**Result.** Let n be odd. Then α₁ + τ_B = (n² − 1)/4 if and only if G is

(I) the join of one K_{a,a+1}, a ≥ 0, and any number (possibly zero) of graphs K_{t,t}; or

(II) the join of one 5-cycle and graphs K_{t₁,t₁}, …, K_{t_m,t_m}, m ≥ 0, such that no sum k₁t₁ + … + k_m t_m with all k_i in {−1, 0, 1} equals 2 or 3.

For α₁ + τ₁ = (n² − 1)/4 the list is the same without the 5-cycle itself (m = 0).

So with one graph K_{t,t} the join with a 5-cycle attains the bound exactly for t = 1 and t ≥ 4, and any number of blocks is allowed if all t_i are multiples of one number q ≥ 4. A further consequence: if T is a set of edges with at most one in every triangle, and the graph formed by T on all vertices has o components of odd order, then |T| + τ_B ≤ (n² − o)/4.

**Method.** Norin and Sun colour the edges of G with two colours, the edges of a largest set T and the rest, and give a random algorithm that produces a cut; they prove that the loss ℓ = n²/4 − |T| − E[edges not in the cut] is never negative. For T ≠ ∅, 4|T|ℓ is a sum over the edges uv of T of (d_u − d_v)² + 4ℓ(Z_uv), plus non-negative terms; this identity is contained in their computation and is written out in the plasma-ai/erdos notes. Here d is the degree in T, and Z_uv is the rest after the first step, with n − d_u − d_v vertices. For odd n either d_u − d_v is odd or Z_uv has odd order, so ℓ ≥ 1/4 by induction. If ℓ = 1/4, all terms are as small as possible; this forces the components of T to be K_{t,t}, with one exception that is K_{a,a+1} or a regular triangle-free graph of degree d ≥ 1 on 2d + 1 vertices, which can only be a 5-cycle. The condition in (II) comes from the maximum cut of these joins.

**How to check.** The proof is by hand. One program checks the identity, the inequality and the cases of equality in exact arithmetic for all two-coloured graphs of the required kind with at most 5 vertices, and for many with 6 to 9. A second program computes α₁, τ₁ and τ_B from the definitions for all graphs with at most 7 vertices, and a third searches all 274668 graphs with 9 vertices for α₁ + τ_B ≥ 20. They find exactly the graphs of the theorem (for α₁ + τ_B: 2, 5, 8 and 12 graphs for n = 3, 5, 7, 9). The second program also compares the condition in (II) with the maximum cut for all 195 choices of the t_i with sum at most 11. `sh run_all.sh` takes about 5 seconds; the 9-vertex search is repeated only if geng and a C++ compiler are present, otherwise its stored output is used.

**What is not ours.** The inequality, the algorithm and the case of even order are due to Norin and Sun, and the beginning of the analysis of equality follows theirs. The exact identity for the loss and its splitting over components are also in the public notes plasma-ai/erdos (October 2026). That the graphs in (I) attain the value extends examples of Erdős, Gallai and Tuza and an observation of Puleo. New here, as far as our searches show: the complete list for odd n, with the second family, and the bound with the number of odd components.

**Status.** Complete for all odd n. Not treated here: the next smaller values of α₁ + τ₁, and stability. Proved by hand, written by an AI system (Claude Opus 5.6 in Claude Code) at the request of Daniel Seijo; no human mathematician has checked it.
