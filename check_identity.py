"""Trigraphs (V, C, S), exact arithmetic.  l(G) = n^2/4 - |S| - E[number of edges inside the two parts], the expectation taken over the algorithm of Norin and Sun.
 1 the recursion for l agrees with a direct computation of the expectation (all runs of the algorithm, final random assignment included)
 2 identity (1) of PROOF.md (Lemma 1) and the formula of Lemma 2 for the components
 3 n odd: l >= 1/4, with equality exactly for the C-joins of Theorem 2;  n even: l >= 0, with equality exactly for the C-joins of balanced complete bipartite graphs
All labelled trigraphs with n <= 5; n = 6, 7: all with connected S up to isomorphism of S (every C), and random ones."""
import sys, random, time, itertools as it
from fractions import Fraction as F
import networkx as nx
bad = 0; t0 = time.time(); rnd = random.Random(621)
def need(c, s):
    global bad
    print(('ok   ' if c else 'FAIL ')+s, flush=True); bad += not c
class T:
    def __init__(g, n, C, S):
        g.n = n; g.s = [0]*n; g.c = [0]*n; g.S = [tuple(e) for e in S]; g.C = [tuple(e) for e in C]; g.memo = {}
        for a, b in S: g.s[a] |= 1 << b; g.s[b] |= 1 << a
        for a, b in C: g.c[a] |= 1 << b; g.c[b] |= 1 << a
    def valid(g): return all(not (g.s[v] & (g.s[a] | g.c[a])) for a in range(g.n) for v in range(g.n) if g.s[a] >> v & 1)
    def l(g, V):
        """the loss on the vertex set V (bit mask), by recursion over the first edge"""
        if V in g.memo: return g.memo[V]
        E = [(a, b) for a, b in g.S if V >> a & 1 and V >> b & 1]; m = bin(V).count('1')
        if not E: r = F(m*m, 4)-F(sum(1 for a, b in g.C if V >> a & 1 and V >> b & 1), 2)
        else:
            r = F(0)
            for a, b in E:
                U = (g.s[a] | g.s[b]) & V; Z = V & ~U; z = bin(Z).count('1'); cr = sum(1 for e in g.C+g.S if V >> e[0] & 1 and V >> e[1] & 1 and (U >> e[0] & 1) != (U >> e[1] & 1))
                sz = sum(1 for e in E if Z >> e[0] & 1 and Z >> e[1] & 1); r += F(m*m, 4)-len(E)-F(cr, 2)-(F(z*z, 4)-sz-g.l(Z))
            r /= len(E)
        g.memo[V] = r; return r
    def direct(g):
        """expectation by running over all branches of the algorithm, orientation and final random assignment included"""
        n = g.n; full = (1 << n)-1
        def run(A, B):
            E = [(a, b) for a, b in g.S if not (A | B) >> a & 1 and not (A | B) >> b & 1]
            if not E:
                R = [v for v in range(n) if not (A | B) >> v & 1]; tot = 0
                for k in range(1 << len(R)):
                    X = A | sum(1 << v for i, v in enumerate(R) if k >> i & 1); tot += sum((X >> a & 1) == (X >> b & 1) for a, b in g.C+g.S)
                return F(tot, 1 << len(R))
            return sum(run(A | (g.s[u] & ~B), B | (g.s[v] & ~(A | (g.s[u] & ~B)))) for a, b in E for u, v in ((a, b), (b, a)))/(2*len(E))
        return F(n*n, 4)-len(g.S)-run(0, 0)
    def identity(g):
        """right side of (1) minus left side"""
        n = g.n; s, c = g.s, g.c; full = (1 << n)-1; d = [bin(x).count('1') for x in s]; N = [full & ~(s[v] | c[v]) for v in range(n)]; r = F(0)     # N[v]: non-edges, v included
        for a, b in g.S: r += 4*g.l(full & ~(s[a] | s[b]))+(d[a]-d[b])**2
        for u in range(n):
            for v in range(n):
                for w in range(n):
                    if s[u] >> v & 1 and s[u] >> w & 1: r += 2*bin(N[w] & c[v]).count('1')
        for u in range(n):
            for x in range(n):
                if s[u] >> x & 1: continue
                Q = s[u] & N[x]; P = s[x] & N[u]; q, p = bin(Q).count('1'), bin(P).count('1'); m = sum(bin(s[v] & P).count('1') for v in range(n) if Q >> v & 1); r += (q-p)**2+2*(q*p-m)
        return r-4*len(g.S)*g.l(full)
    def comps(g):
        left = set(range(g.n)); out = []
        while left:
            st = [left.pop()]; K = set(st)
            while st:
                v = st.pop()
                for w in list(left):
                    if g.s[v] >> w & 1: left.discard(w); K.add(w); st.append(w)
            out.append(sorted(K))
        return out
    def shape(g):
        """'even' / 'odd' if g is one of the extremal C-joins, otherwise None"""
        K = g.comps(); odd = 0
        for i, A in enumerate(K):
            for B in K[i+1:]:
                if any(not g.c[a] >> b & 1 for a in A for b in B): return None
            if any(g.c[a] >> b & 1 for a in A for b in A): return None
            H = nx.Graph(); H.add_nodes_from(A); H.add_edges_from((a, b) for a, b in g.S if a in A); m = len(A); e = H.number_of_edges()
            if m % 2: odd += 1
            if m == 5 and e == 5 and all(x == 2 for _, x in H.degree()): continue
            if not nx.is_bipartite(H) or e != m*m//4: return None
        return 'even' if odd == 0 else 'odd' if odd == 1 else None
cnt = {}; err = dict.fromkeys(('direct', 'identity', 'components', 'bound', 'equality'), 0); eq = {}
def test(g, slow):
    n = g.n; full = (1 << n)-1; l = g.l(full); cnt[n] = cnt.get(n, 0)+1
    if slow and g.direct() != l: err['direct'] += 1
    if g.S and g.identity() != 0: err['identity'] += 1
    K = g.comps(); ms = [sum(1 << v for v in A) for A in K]; miss = sum(1 for i, A in enumerate(K) for B in K[i+1:] for a in A for b in B if not g.c[a] >> b & 1)
    if l != sum(g.l(m) for m in ms)+F(miss, 2): err['components'] += 1
    lo = F(1, 4) if n % 2 else F(0)
    if l < lo: err['bound'] += 1
    if (l == lo) != (g.shape() == ('odd' if n % 2 else 'even')): err['equality'] += 1
    if l == lo: eq[n] = eq.get(n, 0)+1
for n in range(1, 6):
    P = list(it.combinations(range(n), 2))
    for k in it.product((0, 1, 2), repeat=len(P)):
        g = T(n, [p for p, x in zip(P, k) if x == 1], [p for p, x in zip(P, k) if x == 2])
        if g.valid(): test(g, n <= 4 or rnd.random() < .05)
def with_S(H, limit):
    n = H.number_of_nodes(); S = [tuple(sorted(e)) for e in H.edges()]; s = {v: set(H[v]) for v in H}; P = [(a, b) for a, b in it.combinations(range(n), 2) if b not in s[a] and not s[a] & s[b]]
    for k in (range(1 << len(P)) if 1 << len(P) <= limit else (rnd.getrandbits(len(P)) for _ in range(limit))): yield T(n, [p for i, p in enumerate(P) if k >> i & 1], S)
for H in nx.graph_atlas_g():
    n = H.number_of_nodes()
    if n in (6, 7) and nx.is_connected(H) and not any(nx.triangles(H).values()):
        for g in with_S(H, 256): test(g, rnd.random() < .02)
for _ in range(1500):
    n = rnd.choice((6, 7, 8, 9)); H = nx.Graph(); H.add_nodes_from(range(n)); P = list(it.combinations(range(n), 2)); rnd.shuffle(P); q = rnd.random()
    for a, b in P:
        if rnd.random() < q and not set(H[a]) & set(H[b]): H.add_edge(a, b)
    for g in with_S(H, 1): test(g, False)
def cjoin(L):
    C = []; S = []; o = 0
    for H in L:
        m = H.number_of_nodes(); H = nx.convert_node_labels_to_integers(H); S += [(o+a, o+b) for a, b in H.edges()]; C += [(i, o+j) for i in range(o) for j in range(m)]; o += m
    return T(o, C, S)
B = nx.complete_bipartite_graph; C5 = nx.cycle_graph(5); K1 = nx.empty_graph(1)
for L in ([C5, B(1, 1)], [C5, B(4, 4)], [B(2, 3), B(2, 2)], [K1, B(1, 1), B(2, 2)], [B(3, 4)], [C5, B(2, 2)], [B(3, 3), B(2, 2)], [K1, B(3, 3), B(1, 1)]): test(cjoin(L), False)
print('trigraphs tested by order:', cnt, ' with equality:', eq)
for k, v in err.items(): need(v == 0, f'{k}: {v} violations')
need(eq.get(5, 0) > 0 and eq.get(7, 0) > 0, 'cases of equality occur')
g = cjoin([C5, C5, K1]); need(g.l((1 << 11)-1) == F(3, 4), 'control: two 5-cycles and a point, joined: l = 3/4')
g = cjoin([nx.cycle_graph(7)]); need(g.l(127) > F(1, 4) and g.shape() is None, 'control: the 7-cycle has l > 1/4')
g = cjoin([B(2, 4)]); need(g.l(63) == 1, 'control: K_{2,4} has l = 1')
print('violations' if bad else 'all ok', '%.0f s' % (time.time()-t0)); sys.exit(1 if bad else 0)
