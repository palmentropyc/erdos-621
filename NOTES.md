# Notes on problem 621

Searches (28 December 2026), for equality in α₁ + τ_B ≤ n²/4 at odd order:
- Status lists: solved (Norin–Sun 2016); no partial result listed besides that.
- Titles on Zenodo with the number 621: nothing on equality. Zenodo 24883965 (Traverso Gianini, "A Robust Norin–Sun Inequality for Marked Graphs", December 2026) opened: another inequality for marked graphs, nothing on odd order. The author's public repositories were listed (first hundred by name); in norin-sun-robust (4 branches) and tuza-norin-sun-palomar a search for "odd order", "n odd", "equality case/holds", "extremal graph", "C_5", "n^2-1" gave nothing relevant.
- GitHub, repositories: triangle independent; Norin Sun; Gallai Tuza; erdos 621; triangle cover bipartite; triangle independent cut. GitHub, code: triangle-independent; Norin Sun; erdos gallai tuza; alpha1 tau1. Found: Lean proofs of the inequality (plby/lean-proofs, Jayyhk/erdos-lean) and the statement in formal-conjectures; nothing on odd order there. The repository searches were repeated after a fault in the search tool was corrected (it had looked for the exact phrase only): nothing new.
- Missed in the first searches, found by the referee, then opened: three pages of the public repository plasma-ai/erdos (October 2026). `library/extremal_graph_theory/norin_2016_triangle_independent_sets_vs_cuts/theorem_5_bound.md`, formula (1), is the identity of Lemma 1 in other notation; `component_law.md` in the same folder, formula (1), is Lemma 2; the page of Problem 621 (`wiki/problems/extremal_graph_theory/E0621/_index.md`) names the classification for ⌊n²/4⌋, "including any informal odd-order examples", as a separate question that it does not answer. All three are cited in PROOF.md.
- The page of the problem at erdosproblemaday.com quotes three examples of equality from Erdős, Gallai and Tuza; K_{m,m} plus a vertex joined to all others has odd order.
- arXiv through DataCite: "triangle-independent", "Norin" + "Sun" + bipartite, "triangle edge cover", "alpha_1" + "tau_1", triangle + bipartite + "extremal graphs" + odd, and others.
- Papers that cite Norin–Sun (Semantic Scholar list, 6 items). Read for "odd" and "equality": 1705.04745 (Puleo), 2608.15561 (Sharp asymptotics for triangle independence and covering numbers, 2026). 2103.14179 (Balogh, Clemen, Lidický, Max cuts in triangle-free graphs) seen through its abstract: another question.
- Older than Norin–Sun, read for the same words: 1311.5332 and 1408.5176 (Puleo). 1408.5176 names the joins of graphs K_{r,r} as examples of equality. Puleo 1311.5332 has the equality cases of another inequality, α₁ ≤ n²/2 − m. 1512.06202 (Xu) seen through its abstract.
- Web search: "triangle-independent" + equality + odd order + 5-cycle: nothing.
The thesis of Y. R. Sun (McGill, open file) was looked at by the referee, not by the author of this text: the end of its chapter 4 was read and the rest searched for "odd" and "equality"; it has the same theorem, and a remark on odd order only for another bound.
Not opened: the paper of Erdős, Gallai and Tuza (1996), Bujtás et al. 2025, T. B. Hughes, "Triangle Codes of Graphs" (Palomar Registry, November 2026; it cites Norin–Sun; seen only through a description, which speaks of families of graphs), MathSciNet, Google Scholar.

How it was found: the output for all graphs on 5 and 7 vertices contained the 5-cycle and its join with one edge, which are not of the expected form.

The condition on the t_i was first written with an extra case (a class of two vertices divided between the sides); this case is contained in the other one, since then some t_i = 2.

## Review before publication

A referee (a separate AI session) rederived every step and found no error. With own programs it confirmed the lists for all graphs with n ≤ 7 and for all graphs with 9 vertices, the graphs of type I for n = 9 and 11 and of type II up to n = 19 (all choices of the t_i up to n = 13), and Theorem 2 for all trigraphs with at most 5 vertices and a random sample with 6 to 11.
Changed after the review:
- Lemma 1 and Lemma 2 are now credited also to the notes of plasma-ai/erdos, and the example of odd order to Erdős, Gallai and Tuza.
- The description of the programs in body.md and in section 5 of PROOF.md was wrong in two places: the search over the graphs with 9 vertices is a third program that only tests α₁ + τ_B ≥ 20, and the direct run over all branches of the algorithm covers all trigraphs with at most 4 vertices and samples of larger ones.
- check_graphs.py: the brute-force comparison of the maximum cut now includes the two graphs with 15 vertices, which had been compared with themselves.
- run_all.sh says in its last line when the search over 9 vertices was not repeated.
No human mathematician has checked the text.
