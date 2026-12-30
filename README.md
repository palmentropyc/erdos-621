# Equality in the Norin–Sun inequality for graphs of odd order (on Erdős Problem 621)

Problem 621 (Erdős, Gallai, Tuza): is α₁(G) + τ₁(G) ≤ n²/4 for every graph on n vertices? Here α₁ is the largest number of edges with at most one in every triangle, τ₁ the least number of edges that meet every triangle. Norin and Sun (arXiv 1602.04370) proved it, also with τ_B in place of τ₁
(τ_B: edges to delete to make G bipartite), with equality exactly for the joins of balanced complete bipartite graphs. These have even order.

Here: all graphs of odd order with α₁ + τ_B = (n² − 1)/4, the largest value possible for odd n. They are the joins of balanced complete bipartite graphs K_{t,t} with one K_{a,a+1}, and the joins of K_{t₁,t₁}, …, K_{t_m,t_m} with one 5-cycle, under a condition on the t_i (no sum of some ±t_i is 2 or 3).
For α₁ + τ₁ the list is the same without the 5-cycle itself, so the smallest new graph there is C₅ ∨ K_{1,1} (7 vertices).
The identity behind the proof is contained in the computation of Norin and Sun and is written out in the public notes plasma-ai/erdos (October 2026); see `PROOF.md` for this and for older examples of odd order.

- `PROOF.md` – statements and complete proofs (by hand).
- `check_identity.py` – the identity, the inequality and the cases of equality for trigraphs, exact arithmetic; with controls.
- `check_graphs.py` – the lists for graphs from the definitions (n ≤ 7 directly; n = 9 from the output of extremal.cpp), the condition on the t_i; with controls.
- `extremal.cpp`, `data/n9.txt` – the search over all 274668 graphs on 9 vertices and its output.
- `run_all.sh` – runs everything (Python 3 with networkx and python-sat; geng and a C++ compiler to repeat the case n = 9; about 5 seconds). Output in `logs/`.

## Use of AI
Claude Opus 5.6 in Claude Code wrote the proof, the code and the text at the request of Daniel Seijo. No human mathematician has checked it.
