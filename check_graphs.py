"""Theorem 1 on graphs, from the definitions (no trigraphs, no code shared with check_identity.py).
 1 all graphs with n <= 7: alpha_1, tau_1, tau_B computed exactly; the graphs with alpha_1 + tau = floor(n^2/4) are compared with the list of Theorem 1
   (n even: joins of balanced complete bipartite graphs)
 2 the condition on t_1,...,t_m against the maximum cut of C_5 v K_{t_1,t_1} v ... for all multisets with t_1+...+t_m <= 11
 3 the graphs C_5 v K_{4,4} and C_5 v K_{2,2}: exact values
 4 Corollary 3 for all graphs with at most 6 vertices and all triangle-independent sets
 5 with argument FILE (output of extremal.cpp for all graphs on nine vertices): the same comparison for n = 9"""
import sys, time, itertools as it
import networkx as nx
from pysat.examples.rc2 import RC2
from pysat.formula import WCNF
bad = 0; t0 = time.time()
def need(c, s):
    global bad
    print(('ok   ' if c else 'FAIL ')+s, flush=True); bad += not c
def values(G):
    """(alpha_1, tau_1, tau_B)"""
    V = list(G); n = len(V); E = [frozenset(e) for e in G.edges()]; ix = {e: i+1 for i, e in enumerate(E)}
    T = [[ix[frozenset(p)] for p in it.combinations(t, 2)] for t in it.combinations(V, 3) if all(frozenset(p) in ix for p in it.combinations(t, 2))]
    def opt(hard, sign):
        w = WCNF(); [w.append(c) for c in hard]; [w.append([sign*i], weight=1) for i in range(1, len(E)+1)]
        with RC2(w) as r: r.compute(); return r.cost
    a1 = len(E)-opt([[-x, -y] for t in T for x, y in it.combinations(t, 2)], 1) if T else len(E); t1 = opt(T, -1) if T else 0
    b = {v: i for i, v in enumerate(V)}; ed = [(b[x], b[y]) for x, y in map(tuple, E)]
    cut = max(sum(((c >> x) ^ (c >> y)) & 1 for x, y in ed) for c in range(1 << max(n-1, 0))); return a1, t1, len(E)-cut
def join(L):
    G = nx.Graph()
    for H in L:
        o = G.number_of_nodes(); H = nx.convert_node_labels_to_integers(H, first_label=o); old = list(G); G = nx.union(G, H); G.add_edges_from((x, y) for x in old for y in H)
    return G
def parts(s, lo=1):
    if s == 0: yield (); return
    for x in range(lo, s+1):
        for r in parts(s-x, x): yield (x,)+r
def cond(t): return all(sum(e*x for e, x in zip(k, t)) not in (2, 3) for k in it.product((-1, 0, 1), repeat=len(t)))
B = nx.complete_bipartite_graph
def listed(n, tau1):
    """the graphs of Theorem 1 with n vertices"""
    if n % 2 == 0: return [join([B(x, x) for x in t]) for t in parts(n//2)]
    L = [join([B(a, a+1) if a else nx.empty_graph(1)]+[B(x, x) for x in t]) for a in range((n+1)//2) for t in parts((n-1)//2-a)]
    if n >= 5: L += [join([nx.cycle_graph(5)]+[B(x, x) for x in t]) for t in parts((n-5)//2) if cond(t) and (t or not tau1)]
    return L
def same(A, L):
    L = list(L)
    for G in A:
        i = next((i for i, H in enumerate(L) if H.number_of_edges() == G.number_of_edges() and nx.is_isomorphic(G, H)), None)
        if i is None: return False
        del L[i]
    return not L
got = {}
for G in nx.graph_atlas_g():
    n = G.number_of_nodes()
    if n == 0: continue
    a, t1, tb = values(G); f = n*n//4; got.setdefault(n, [[], [], 0]); got[n][2] += 1
    if a+tb > f: need(False, 'inequality of Norin and Sun')
    if a+tb == f: got[n][0].append(G)
    if a+t1 == f: got[n][1].append(G)
for n, (A, A1, N) in sorted(got.items()): need(same(A, listed(n, False)) and same(A1, listed(n, True)), f'n={n}: {N} graphs; equality for tau_B: {len(A)}, for tau_1: {len(A1)}; both lists as in Theorem 1')
def maxcut(t):
    """of C_5 v K_{t1,t1} v ...: a cut is given by the numbers x of vertices of each independent class and the number of vertices of the 5-cycle on one side"""
    T = sum(t); c5 = {0: 0, 1: 2, 2: 4, 3: 4, 4: 2, 5: 0}; st = {(0): 0}     # number of vertices on side A -> least number of separated non-adjacent pairs
    for x in t+t:
        new = {}
        for p, m in st.items():
            for y in range(x+1): new[p+y] = min(new.get(p+y, 10**9), m+y*(x-y))
        st = new
    n = 2*T+5; return max((p+i)*(n-p-i)-m-(i*(5-i)-c) for p, m in st.items() for i, c in c5.items())
ok = True; good = []; cntm = 0
for s in range(0, 12):
    for t in parts(s): cntm += 1; ok &= (maxcut(t) == s*s+5*s+4) == cond(t) and maxcut(t) >= s*s+5*s+4; good += [t]*cond(t)
need(ok, f'condition of Theorem 1 against the maximum cut: {cntm} multisets; extremal ones: {good}')
for t in ((), (1,), (2,), (3,), (4,), (1, 1), (1, 4), (5,), (2, 2)):
    G = join([nx.cycle_graph(5)]+[B(x, x) for x in t]); b = list(G); m = max(sum(((c >> x) ^ (c >> y)) & 1 for x, y in G.edges()) for c in range(1 << (len(b)-1))) 
    if m != maxcut(t): need(False, f'maxcut {t}')
for t, eq in (((4,), True), ((2,), False)):
    G = join([nx.cycle_graph(5)]+[B(x, x) for x in t]); n = len(G); v = values(G); need((v[0]+v[2] == n*n//4) == eq and (v[0]+v[1] == n*n//4) == eq, f'C_5 v K_{t[0]},{t[0]} (n={n}): alpha_1, tau_1, tau_B = {v}; floor(n^2/4) = {n*n//4}')
def corollary3(G, slack=0):
    """|T| + tau_B <= (n^2 - o)/4 for all triangle-independent T; returns (number of sets, violations, number with equality)"""
    n = len(G); E = list(G.edges()); tb = values(G)[2]; tri = [{frozenset(p) for p in it.combinations(t, 2)} for t in it.combinations(G, 3) if all(G.has_edge(*p) for p in it.combinations(t, 2))]
    idx = {frozenset(e): i for i, e in enumerate(E)}; tm = [sum(1 << idx[p] for p in t) for t in tri]; N = v = q = 0
    for T in range(1 << len(E)):
        if any(bin(T & t).count('1') > 1 for t in tm): continue
        N += 1; H = nx.Graph(); H.add_nodes_from(G); H.add_edges_from(e for i, e in enumerate(E) if T >> i & 1); o = sum(len(c) % 2 for c in nx.connected_components(H)); d = n*n-o-4*(bin(T).count('1')+tb)-slack; v += d < 0; q += d == 0
    return N, v, q
A = [corollary3(G) for G in nx.graph_atlas_g() if 0 < len(G) <= 6]; need(sum(a[1] for a in A) == 0, f'Corollary 3: {sum(a[0] for a in A)} pairs (graph, triangle-independent set), {sum(a[2] for a in A)} with equality')
A = [corollary3(G, 1) for G in nx.graph_atlas_g() if 0 < len(G) <= 5]; need(sum(a[1] for a in A) > 0, 'control: Corollary 3 with a bound smaller by 1/4 fails')
if len(sys.argv) > 1:
    A = [nx.from_graph6_bytes(l.split()[0].encode()) for l in open(sys.argv[1]) if l.strip()]; n = len(A[0]); need(same(A, listed(n, False)), f'n={n}: {len(A)} graphs with equality for tau_B (complete run of extremal.cpp), as in Theorem 1')
    need(same([G for G in A if (lambda v: v[0]+v[1])(values(G)) == n*n//4], listed(n, True)), '     and the same for tau_1')
need(not same(listed(7, False)[1:], listed(7, False)) and not same([nx.cycle_graph(7)], listed(7, False)), 'control: a missing or a wrong graph is noticed')
print('violations' if bad else 'all ok', '%.0f s' % (time.time()-t0)); sys.exit(1 if bad else 0)
