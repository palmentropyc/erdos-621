# Problem 621: the equality cases of the Norin–Sun inequality for graphs of odd order

Graphs are finite and simple. For a graph G on n vertices, a set of edges is *triangle-independent* if it contains at most one edge of every triangle of G. Let α₁(G) be the largest size of such a set,
τ₁(G) the least number of edges that meet every triangle, and τ_B(G) the least number of edges whose deletion leaves a bipartite graph; τ₁ ≤ τ_B. A ∨ B denotes the join (disjoint union plus all edges between A and B).

**What is known.** Erdős, Gallai and Tuza conjectured α₁ + τ₁ ≤ n²/4. Norin and Sun ("Triangle-independent sets vs. cuts", arXiv 1602.04370, cited below as [NS]) proved α₁ + τ_B ≤ n²/4, with equality if and only if G is a join of balanced complete bipartite graphs K_{t,t}.
Such a join has even order. For odd n the inequality gives α₁ + τ_B ≤ (n² − 1)/4. Erdős, Gallai and Tuza already named three examples of equality (as quoted on the page of Problem 621; their paper was not opened): the complete graph, the complete bipartite graph, and K_{m,m} with one more vertex joined to all others. The last one has odd order 2m + 1 and attains (n² − 1)/4; it is of type I below with a = 0.
Which graphs of odd order attain (n² − 1)/4 is not treated in [NS]. The page of [Problem 621](https://github.com/plasma-ai/erdos/blob/main/wiki/problems/extremal_graph_theory/E0621/_index.md) in the public notes plasma-ai/erdos (October 2026, cited below as [PA]) says: "Attaining ⌊n²/4⌋, including any informal odd-order examples, is a separate endpoint whose full classification is not asserted here."

## 1. Results

**Theorem 1.** Let n be odd and let G be a graph on n vertices. Then α₁(G) + τ_B(G) = (n² − 1)/4 if and only if G is one of the following graphs, where m ≥ 0 and t₁, …, t_m ≥ 1:

* (I) K_{a,a+1} ∨ K_{t₁,t₁} ∨ … ∨ K_{t_m,t_m}, with a ≥ 0 (K_{0,1} is a single vertex);
* (II) C₅ ∨ K_{t₁,t₁} ∨ … ∨ K_{t_m,t_m}, such that no sum k₁t₁ + … + k_m t_m with all k_i ∈ {−1, 0, 1} is equal to 2 or 3.

**Theorem 1′.** For α₁(G) + τ₁(G) = (n² − 1)/4 the list is the same, except that C₅ itself (type II with m = 0) is removed.

The smallest new graph: C₅ itself (5 vertices) has equality for τ_B, and the smallest graph of type II with equality for τ₁ as well is C₅ ∨ K_{1,1}, the 5-cycle joined to an edge, with 7 vertices.

Examples of type II: one block K_{t,t} is allowed exactly for t = 1 and t ≥ 4; any number of blocks is allowed if all t_i are multiples of one number q ≥ 4; blocks with t = 2 or t = 3, two blocks with t = 1, and two blocks whose t differ by 2 or 3 are not allowed.

Theorem 1 follows from a statement on trigraphs. A *trigraph* G = (V, C, S) is a vertex set with two disjoint sets C and S of pairs. S(v) and C(v) are the neighbourhoods of v in the two graphs, d_v = |S(v)|, and N[v] = V ∖ (S(v) ∪ C(v)), so v ∈ N[v].
The trigraph is *triangle-free* if there is no triangle with edges in C ∪ S and at least two edges in S; that is, for every v there is no pair of C ∪ S inside S(v). A *C-join* of trigraphs is their disjoint union with all pairs between different ones added to C.
A graph is regarded as a trigraph with C = ∅. If T is a triangle-independent set of a graph G, then (V, E(G) ∖ T, T) is a triangle-free trigraph.

**The algorithm of [NS].** Choose an edge uv of S uniformly at random and one of its two orientations, each with probability 1/2; put S(u) into A and S(v) into B (these sets are disjoint); delete S(u) ∪ S(v) and repeat with the trigraph induced on the rest.
When no edge of S is left, put every remaining vertex into A or B, independently, with probability 1/2 each. Let ē be the number of pairs of C ∪ S with both ends in A or both ends in B, and

  ℓ(G) = |V|²/4 − |S| − E[ē].

[NS, Theorem 5]: ℓ(G) ≥ 0 for every triangle-free trigraph, and if ℓ(G) = 0 then G is a C-join of balanced complete bipartite graphs.

**Theorem 2.** Let G be a triangle-free trigraph of odd order. Then ℓ(G) ≥ 1/4, with equality if and only if G is a C-join of any number (possibly zero) of balanced complete bipartite graphs and exactly one further graph, which is K_{a,a+1} with a ≥ 0 or C₅.

**Corollary 3.** If T is a triangle-independent set of a graph G on n vertices, and the graph (V(G), T) has exactly o components of odd order, then |T| + τ_B(G) ≤ (n² − o)/4.

## 2. An identity

For u, x ∈ V put α_{ux} = |S(u) ∩ N[x]| and β_{ux} = |S(u) ∩ C(x)|. For x ∉ S(u) let m_{ux} be the number of edges of S between S(u) ∩ N[x] and S(x) ∩ N[u]. These two sets are disjoint, so m_{ux} ≤ α_{ux}α_{xu}. For uv ∈ S let Z_{uv} = V ∖ (S(u) ∪ S(v)); it has n − d_u − d_v elements.

**Lemma 1.** If S ≠ ∅, then

  4|S| ℓ(G) = Σ_{uv∈S} [ (d_u − d_v)² + 4ℓ(G[Z_{uv}]) ] + 2 Σ_{(u,x)∈V²} α_{ux}β_{ux} + Σ_{(u,x): x∉S(u)} [ (α_{ux} − α_{xu})² + 2(α_{ux}α_{xu} − m_{ux}) ].  (1)

This is a rearrangement of the computation in [NS, section 2]. The same identity, in other notation, is formula (1) of [theorem_5_bound](https://github.com/plasma-ai/erdos/blob/main/library/extremal_graph_theory/norin_2016_triangle_independent_sets_vs_cuts/theorem_5_bound.md) in [PA]. Here is a direct proof.

*Proof.* Let uv be the first edge, U = S(u) ∪ S(v), Z = Z_{uv}, z = |Z|. There is no pair of C ∪ S inside S(u) or inside S(v). A pair between U and Z lies inside a part with probability 1/2, because the orientation of the first edge is independent of the rest. So, with s(X, Y) and c(X, Y) for the numbers of pairs of S and of C between disjoint sets X and Y, and S_Z for the edges of S inside Z,

  4ℓ(G) = average over uv of [ n² − z² − 4(|S| − |S_Z|) − 2s(U, Z) − 2c(U, Z) + 4ℓ(G[Z]) ].

Write e_{uv} = s(S(u), S(v)) and c_{uv} = c(S(u), S(v)). Then n² − z² = 2n(d_u + d_v) − (d_u + d_v)², |S| − |S_Z| = e_{uv} + s(U, Z), s(U, Z) = Σ_{w∈U} d_w − 2e_{uv} and c(U, Z) = Σ_{w∈U} |C(w)| − 2c_{uv}. Hence the bracket without 4ℓ(G[Z]) is

  2n(d_u + d_v) − (d_u + d_v)² − 6Σ_{w∈U} d_w + 8e_{uv} − 2Σ_{w∈U} |C(w)| + 4c_{uv}.

Sum over uv ∈ S. Let M = Σ_{uv∈S} d_u d_v, E₄ = Σ_{uv∈S} e_{uv}, C₄ = Σ_{uv∈S} c_{uv}, and K = Σ_u d_u Σ_{w∈S(u)} |C(w)|. We use Σ_{uv}(d_u + d_v) = Σ_u d_u², Σ_{uv}[(d_u + d_v)² + (d_u − d_v)²] = 2Σ_u d_u³, Σ_{uv}Σ_{w∈U} d_w = Σ_u d_u Σ_{w∈S(u)} d_w = 2M, and Σ_{uv}Σ_{w∈U}|C(w)| = K. The sum minus Σ_{uv}(d_u − d_v)² is

  L = 2nΣd_u² − 2Σd_u³ − 12M + 8E₄ − 2K + 4C₄.

Now the last two sums of (1). Let γ_{ux} = |S(u) ∩ S(x)|, so α_{ux} + β_{ux} + γ_{ux} = d_u. For x ∈ S(u) we have α_{ux} = d_u and β_{ux} = 0, since S(u) contains no pair of C ∪ S. The set of pairs (u, x) with x ∉ S(u) is symmetric, and (α_{ux} − α_{xu})² + 2α_{ux}α_{xu} = α_{ux}² + α_{xu}². So these two sums are together

  2Σ_{(u,x)} α_{ux}(α_{ux} + β_{ux}) − 2Σ_u d_u³ − 2Σ m_{ux} = 2Σ_u d_u Σ_x α_{ux} − 2Σ_{(u,x)} α_{ux}γ_{ux} − 2Σ_u d_u³ − 2Σ m_{ux}.

Here Σ_x α_{ux} = Σ_{w∈S(u)} |N[w]| = Σ_{w∈S(u)} (n − d_w − |C(w)|), so the first term is 2nΣd_u² − 4M − 2K.
For the second and the fourth term consider the ordered triples of S-edges yv, vw, wx, that is ordered pairs (v, w) with vw ∈ S and y ∈ S(v), x ∈ S(w). There are 2M of them; y ≠ x since S has no triangle. In 2E₄ of them yx ∈ S (this includes the cases y = w and x = v), and in 2C₄ of them yx ∈ C.
The number Σ_{(u,x)} α_{ux}γ_{ux} counts the choices of y ∈ S(u) ∩ N[x] and w ∈ S(u) ∩ S(x), that is the triples (with v = u) in which yx is neither in S nor in C (y = x is impossible, because then u, w, x would form a triangle in S); so it equals 2(M − E₄ − C₄).
The number Σ m_{ux} counts the triples u, y, w, x with uy, yw, wx ∈ S and ux ∉ S, since then y ∈ N[x] and w ∈ N[u] hold by triangle-freeness; so it equals 2(M − E₄). The total is

  2nΣd_u² − 4M − 2K − 4(M − E₄ − C₄) − 2Σd_u³ − 4(M − E₄) = L. ∎

All terms of (1) except possibly the ℓ(G[Z_{uv}]) are non-negative.

**Lemma 2.** Let K₁, …, K_r be the vertex sets of the components of the graph (V, S), and let μ be the number of pairs of vertices in different components that are not in C. Then ℓ(G) = Σ_i ℓ(G[K_i]) + μ/2.

The same formula is (1) of [component_law](https://github.com/plasma-ai/erdos/blob/main/library/extremal_graph_theory/norin_2016_triangle_independent_sets_vs_cuts/component_law.md) in [PA].

*Proof.* The choices of the algorithm inside K_i form a run of the algorithm on G[K_i]. All orientations and all final choices are independent and symmetric, so a pair between different components lies inside a part with probability 1/2.
Hence E[ē] = Σ_i E[ē(G[K_i])] + ½·(number of pairs of C between different components), and |V|²/4 = Σ|K_i|²/4 + ½·(number of all pairs between different components). ∎

## 3. Proof of Theorem 2

**The inequality.** Induction on n = |V|, n odd. If S = ∅, then ℓ(G) = n²/4 − |C|/2 ≥ n²/4 − n(n − 1)/4 = n/4 ≥ 1/4. Let S ≠ ∅ and uv ∈ S. If d_u − d_v is odd, then (d_u − d_v)² ≥ 1 and ℓ(G[Z_{uv}]) ≥ 0 by [NS]. If d_u − d_v is even, then |Z_{uv}| is odd and 4ℓ(G[Z_{uv}]) ≥ 1 by induction. So every edge contributes at least 1 to the first sum in (1), and ℓ(G) ≥ 1/4.

Corollary 3 follows: ℓ(V, E(G) ∖ T, T) ≥ o/4 by Lemma 2, Theorem 2 and [NS], and τ_B(G) ≤ E[ē].

**The graphs in the list have ℓ = 1/4.** By Lemma 2 it suffices to look at the single graphs. For K_{a,b} with a, b ≥ 1 the first step ends the algorithm with ē = 0, so ℓ = (a + b)²/4 − ab = (a − b)²/4; and ℓ(K₁) = 1/4. For C₅ the first step leaves one vertex, whose two neighbours are in different parts, so ē = 1 and ℓ = 25/4 − 5 − 1 = 1/4.

**Reduction to connected S.** Let ℓ(G) = 1/4, n odd. Some component of (V, S) has odd order and contributes at least 1/4 in Lemma 2. So there is exactly one odd component K, ℓ(G[K]) = 1/4, the other components have ℓ = 0 and are of the known form by [NS] (being connected in S, each is one K_{t,t}), and μ = 0, so G is the C-join of the parts. It remains to show:

**Lemma 3.** Let G be a triangle-free trigraph of odd order n with (V, S) connected and ℓ(G) = 1/4. Then C = ∅, and (V, S) is K_{a,a+1} with a ≥ 0 or C₅.

*Proof.* For n = 1 this is clear. Let n ≥ 3. Then S ≠ ∅, and by the proof of the inequality all estimates are equalities. So:

* (a) for uv ∈ S: either |d_u − d_v| = 1 and ℓ(G[Z_{uv}]) = 0, or d_u = d_v and ℓ(G[Z_{uv}]) = 1/4;
* (b) α_{ux}β_{ux} = 0 for all u, x: if some vertex of S(u) is in N[x], then no vertex of S(u) is in C(x);
* (c) for x ∉ S(u): α_{ux} = α_{xu}, and every vertex of S(u) ∩ N[x] is joined by S to every vertex of S(x) ∩ N[u].

*Step 1: C = ∅.* (The beginning is as in [NS, section 2.3].) Otherwise choose a path u₁u₂…u_k in S with u₁u_k ∈ C and k as small as possible. Since G is triangle-free, k ≥ 4. The path is a shortest path in S between its ends, because a shorter one would contradict the choice of k; so u₁u_i ∉ S for i ≥ 3, and u₁u_i ∉ C for 3 ≤ i < k by the choice of k.
If k ≥ 5, then u_{k−1} has the S-neighbours u_{k−2} ∈ N[u₁] and u_k ∈ C(u₁), against (b). So k = 4, and u₁u₃ and u₂u₄ are in neither C nor S, since G is triangle-free.
Let v ∈ S(u₁). Then vu₄ ∉ S since u₁u₄ ∈ C, and vu₄ ∉ C by (b) for the vertices u₁, u₄, because u₂ ∈ S(u₁) ∩ N[u₄]. So v ∈ N[u₄]. If v ∉ S(u₃), then (c) for the pair v, u₃ says that u₁ ∈ S(v) ∩ N[u₃] and u₄ ∈ S(u₃) ∩ N[v] are joined by S, which is false. Hence S(u₁) ⊆ S(u₃) ∖ {u₄}, and by symmetry S(u₄) ⊆ S(u₂) ∖ {u₁}.
So d₁ ≤ d₃ − 1 and d₄ ≤ d₂ − 1 (with d_i for the degree of u_i). By (a), d₂ ≤ d₁ + 1 ≤ d₃ ≤ d₄ + 1 ≤ d₂. All these are equalities, and d₂ = d₁ + 1. By (a) for the edge u₁u₂, ℓ(G[Z]) = 0 for Z = V ∖ (S(u₁) ∪ S(u₂)). Now u₄ ∈ Z, and S(u₄) ⊆ S(u₂) is disjoint from Z. So {u₄} is a component of the graph S on Z, and ℓ(G[Z]) ≥ 1/4 by Lemma 2 and ℓ ≥ 0. This is a contradiction.

*Step 2: (V, S) not regular.* Now C = ∅ and G is a connected triangle-free graph. For non-adjacent u, x condition (c) gives |S(u) ∖ S(x)| = |S(x) ∖ S(u)|, so d_u = d_x. So vertices of different degrees are adjacent. Three different degrees would give a triangle; so there are two degrees, the two classes are completely joined, and each class is an independent set, since there is no triangle. So the graph is K_{a,b} with a ≠ b, and |a − b| = 1 by (a).

*Step 3: (V, S) regular of degree d ≥ 1.* Let uv ∈ S. By (a), ℓ(G[Z_{uv}]) = 1/4. There is no edge wx inside Z = Z_{uv}: otherwise v ∈ S(u) ∩ N[w] and x ∈ S(w) ∩ N[u], so vx ∈ S by (c), against x ∈ Z. Hence ℓ(G[Z]) = |Z|²/4, |Z| = 1 and n = 2d + 1.
A regular bipartite graph with d ≥ 1 has even order, so there is an odd cycle. Take a shortest one, of length g; g ≥ 5. Every vertex has at most two neighbours on it: for the vertices of the cycle because it has no chord, for a vertex outside by the minimality of g (Andrásfai; three neighbours divide the cycle into three arcs with odd sum of lengths; if all three are odd, each arc of length p gives an odd cycle of length p + 2 ≥ g, so g ≥ 3(g − 2), g ≤ 3; if exactly one is odd, the two even arcs have length at least 2, the odd one has p ≤ g − 4, and p + 2 < g).
Counting the edges at the cycle, gd ≤ 2n = 4d + 2, so d ≤ 2. For d = 1 the order would be 3, which is impossible; for d = 2 we get n = 5 and the 5-cycle. ∎

## 4. Proof of Theorems 1 and 1′

**Necessity.** Let n be odd, α₁(G) + τ_B(G) = (n² − 1)/4, and let T be a triangle-independent set with α₁(G) elements. For the trigraph G_T = (V, E(G) ∖ T, T) we have τ_B(G) ≤ E[ē], so ℓ(G_T) ≤ n²/4 − (n² − 1)/4 = 1/4. By Theorem 2, G is the join of graphs K_{t_i,t_i} and one K_{a,a+1} or C₅, and T is the set of the edges of these graphs.

**Type I.** Let G = K_{a,a+1} ∨ K_{t₁,t₁} ∨ …, s = a(a + 1) + Σt_i². The edges of the given bipartite graphs are triangle-independent, so α₁(G) ≥ s. Further |E(G)| = [n² − (2a + 1)² − Σ4t_i²]/2 + s = (n² − 1)/2 − s. A triangle-free graph on n vertices has at most (n² − 1)/4 edges, so τ_B(G) ≥ τ₁(G) ≥ (n² − 1)/4 − s. So α₁ + τ_B ≥ α₁ + τ₁ ≥ (n² − 1)/4, and equality holds in both cases by [NS].

**Type II.** Let G = C₅ ∨ K_{t₁,t₁} ∨ … ∨ K_{t_m,t_m}, t = Σt_i, n = 2t + 5. Then (n² − 1)/4 = (t + 2)(t + 3) = t² + 5t + 6 and |E(G)| = [n² − 25 − 4Σt_i²]/2 + 5 + Σt_i² = 2t² + 10t + 5 − Σt_i². Let b(G) be the largest number of edges of a bipartite subgraph. We show

  α₁(G) + τ_B(G) = (n² − 1)/4 if and only if b(G) ≤ t² + 5t + 4.  (2)

If b(G) ≤ t² + 5t + 4, then, since α₁(G) ≥ 5 + Σt_i², the sum is at least 5 + Σt_i² + |E(G)| − (t² + 5t + 4) = t² + 5t + 6, and it is not larger by [NS]. Conversely let the sum be (n² − 1)/4, and let T be a largest triangle-independent set. By the proof of necessity, T is the edge set of the parts in some representation of G as in (I) or (II).
The complement of G has as components one 5-cycle and complete graphs with t₁, t₁, …, t_m, t_m vertices. So the representation is of type II with the same t_i, up to order, |T| = 5 + Σt_i², and b(G) = |E(G)| − τ_B(G) = t² + 5t + 4.

Now let V = A ∪ B be a partition. The number of edges between A and B is |A||B| − σ, where σ is the number of non-adjacent pairs that are separated. Let R be the set of the vertices outside the C₅; it is the union of 2m independent classes, with t₁, t₁, …, t_m, t_m elements.
If the vertices of the C₅ are divided into 1 + 4 or 2 + 3, at least 4 − 2 = 2, respectively 6 − 4 = 2, non-adjacent pairs of the C₅ are separated, so the number of edges is at most (t + 2)(t + 3) − 2 = t² + 5t + 4. Let the C₅ be contained in A. If {|A|, |B|} ≠ {t + 2, t + 3}, then |A||B| ≤ (t + 1)(t + 4) = t² + 5t + 4.
So b(G) > t² + 5t + 4 if and only if there is a partition with C₅ ⊆ A, |A| ∈ {t + 2, t + 3} and σ ≤ 1. A class with p elements that is divided contributes at least p − 1 to σ. So σ ≤ 1 means that no class is divided, or that exactly one class is divided and it has two elements.
If no class is divided, let k_i ∈ {−1, 0, 1} be one half of the number of classes of the i-th pair in B minus the number in A. Then |B ∩ R| − |A ∩ R| = 2Σk_i t_i, and |A| ∈ {t + 2, t + 3} means |A ∩ R| ∈ {t − 3, t − 2}, that is Σk_i t_i ∈ {3, 2}. All k ∈ {−1, 0, 1}^m occur. If a class with two elements is divided, then some t_i = 2, and k_i = 1 with all other k_j = 0 already has the sum 2.
So b(G) > t² + 5t + 4 if and only if some sum Σk_i t_i with k_i ∈ {−1, 0, 1} is 2 or 3. With (2) this proves Theorem 1.

**Theorem 1′.** Since τ₁ ≤ τ_B, equality for τ₁ implies equality for τ_B, so G is in the list of Theorem 1. For type I equality for τ₁ was shown above. Let G be of type II with the condition on the t_i and m ≥ 1, so t ≥ 1. A bipartite subgraph of G has at most t² + 5t + 4 edges.
A triangle-free graph H on n vertices that is not bipartite has at most (n − 1)²/4 + 1 edges. This is well known: let g ≥ 5 be the length of a shortest odd cycle; as in Step 3 at most g + 2(n − g) edges meet it, so |E(H)| ≤ (n − g)²/4 + 2n − g, which decreases in g and is (n − 1)²/4 + 1 for g = 5. Here this is (t + 2)² + 1 = t² + 4t + 5 ≤ t² + 5t + 4. So τ₁(G) ≥ |E(G)| − (t² + 5t + 4), and as in (2) the sum α₁ + τ₁ is (n² − 1)/4. For G = C₅ it is 5 + 0 < 6. ∎

## 5. What was checked by computer

The proof does not depend on these computations. check_identity.py (exact fractions) compares the recursion for ℓ with a direct run over all branches of the algorithm for all trigraphs with at most 4 vertices and for a random sample of those with 5 (about 5%) and of the connected ones with 6 and 7 (about 2%), checks (1) and Lemma 2, and checks Theorem 2 with its cases of equality (and the case ℓ = 0 for even order) for all labelled triangle-free trigraphs with at most 5 vertices, for trigraphs on 6 and 7 vertices with every connected triangle-free graph S (all C if there are at most 256, otherwise 256 random ones), for random trigraphs with 6 to 9 vertices, and for eight selected C-joins with up to 13 vertices.
check_graphs.py computes α₁, τ₁ and τ_B from the definitions for all graphs with at most 7 vertices and compares the graphs with equality with the lists of Theorems 1 and 1′; it does the same with the output of extremal.cpp for all 274668 graphs on 9 vertices, compares the condition of type II with the largest cut for all 195 multisets with t₁ + … + t_m ≤ 11, computes C₅ ∨ K_{4,4} (13 vertices) and C₅ ∨ K_{2,2}, and checks Corollary 3 for all triangle-independent sets of all graphs with at most 6 vertices.
