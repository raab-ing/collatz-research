"""gw_tree_test.py — test the conjectured sigma-chain <-> g-ary tree bijection.

Conjecture: sigma_v = (available slots) - 1 at the v-th INTERNAL node visit in
DFS pre-order of an ordered tree where internal node v has exactly g[v] ordered
children (child = leaf or internal subtree).  Between internal nodes v and v+1
there are L_v >= 0 leaves, giving
    sigma_{v+1} = sigma_v + g_v - 1 - L_v   =>   sigma_{v+1} <= sigma_v + g_v - 1,
    sigma_{v+1} in {0,...,sigma_v+g_v-1}  (L_v = sigma_v+g_v-1-sigma_{v+1} >= 0).
Number of successors of sigma_v = sigma_v + g_v  ==  number of sigma paths.

Test 1 (constant g=c): #trees == Fuss-Catalan; sigma-sequences multiset == DP paths.
Test 2 (varying g): same check on a small Sturmian-like word.
"""
import sys, math
from functools import lru_cache
sys.setrecursionlimit(1000000)

# ---------- tree counting DP (ordered trees, internal node v arity = g[v]) ----------
def count_g_ary(g):
    m = len(g)
    g = tuple(g)
    @lru_cache(None)
    def F(i, j, r):
        # forests of exactly r ordered subtrees covering internal nodes i..j-1
        if i == j:
            return 1 if r == 0 else 0
        if r == 0 or j - i < r:
            return 0
        tot = 0
        for k in range(i, j):          # first subtree covers i..k  (S(i,k+1))
            tot += S(i, k + 1) * F(k + 1, j, r - 1)
        return tot
    @lru_cache(None)
    def S(i, j):
        # single subtree rooted at internal node i covering internal nodes i..j-1
        gi = g[i]
        tot = 0
        for r in range(0, min(gi, j - i - 1) + 1):
            tot += math.comb(gi, r) * F(i + 1, j, r)
        return tot
    return S(0, m)

# ---------- tree generation (same recursion, yielding nested tuples) ----------
def gen_forests(g, i, j, r):
    """yield forests (tuples of subtrees) of r ordered subtrees on internal nodes i..j-1."""
    if i == j:
        if r == 0:
            yield ()
        return
    if r == 0 or j - i < r:
        return
    for k in range(i, j):
        for sub in gen_subtrees(g, i, k + 1):
            for rest in gen_forests(g, k + 1, j, r - 1):
                yield (sub,) + rest

def gen_subtrees(g, i, j):
    """yield single subtrees rooted at internal node i covering i..j-1.
    Node = tuple of g[i] children; each child = None (leaf) or subtree tuple."""
    gi = g[i]
    # choose r internal-child positions among gi, and a forest of r subtrees on i+1..j-1
    for r in range(0, min(gi, j - i - 1) + 1):
        for forest in gen_forests(g, i + 1, j, r):
            # choose positions: combinations of r slots out of gi
            for pos in combinations(range(gi), r):
                pos = set(pos)
                children = []
                fi = 0
                for p in range(gi):
                    if p in pos:
                        children.append(forest[fi]); fi += 1
                    else:
                        children.append(None)
                yield tuple(children)

def combinations(items, r):
    items = list(items)
    if r == 0:
        yield ()
        return
    if r == len(items):
        yield tuple(items)
        return
    # simple recursive
    def rec(start, k):
        if k == 0:
            yield ()
            return
        for idx in range(start, len(items) - k + 1):
            for rest in rec(idx + 1, k - 1):
                yield (items[idx],) + rest
    yield from rec(0, r)

def gen_trees(g):
    """yield all trees (rooted at internal node 0) covering all m internal nodes."""
    m = len(g)
    yield from gen_subtrees(tuple(g), 0, m)

# ---------- sigma sequence of a tree ----------
def sigma_seq(tree, g):
    """DFS pre-order over ALL nodes; at v-th internal node record
    sigma_v = (available slots) - 1 = (sum of arities of internal nodes seen
    before) - (nodes visited before).
    Returns list sigma_1..sigma_m (m internal nodes)."""
    sig = []
    avail = 0          # created slots minus consumed = pending slots
    # We simulate: each internal node visit: first it CONSUMES one slot
    # (avail -= 1) then creates g_v slots (avail += g_v).  Record sigma at
    # arrival = avail BEFORE consuming?  Test both conventions.
    # Convention A: sigma_v = avail just before node v consumes its slot.
    #   avail starts 0; root has no parent slot -> special.
    # We emulate via explicit node list in pre-order.
    nodes = []          # (is_internal, arity) in pre-order
    def walk(t):
        if t is None:
            nodes.append((False, 0))
        else:
            nodes.append((True, len(t)))
            for ch in t:
                walk(ch)
    walk(tree)
    # now compute sigma at internal nodes
    A = 0               # sum of arities of internal nodes seen so far (created slots)
    # pending slots before visiting node i = A_{<i} - (i-1)  [i 0-based]
    # sigma_v = pending - 1  ->  A_{<i} - i   (since i-1 consumed +1 for itself?)
    # Let's directly: before visiting node i (0-based), pending = A_seen - i_visited
    # where i_visited = number of nodes already visited = i (0-based index).
    # sigma = pending - 1 = A_seen - i - 1?  Try pending (not -1) too.
    A_seen = 0
    iv = 0
    seqA, seqB = [], []
    for idx, (isint, ar) in enumerate(nodes):
        pending = A_seen - idx          # created - consumed(idx nodes consumed idx slots)
        if isint:
            iv += 1
            seqA.append(pending - 1)
            seqB.append(pending)
            A_seen += ar
        # leaves add nothing
    return seqA, seqB, nodes

# ---------- sigma-chain DP: enumerate all paths (small m) ----------
def sigma_paths(g):
    """g = list length m-1. Return list of sigma sequences (tuples) length m."""
    m = len(g) + 1
    paths = [(0,)]
    for gv in g:
        new = []
        for p in paths:
            s = p[-1]
            for sp in range(0, s + gv):
                new.append(p + (sp,))
        paths = new
    return paths

# ================= tests =================
print("=== TEST 1: constant g=c, Fuss-Catalan count ===")
for c in [2, 3]:
    for m in range(1, 6):
        cnt = count_g_ary([c] * m)
        fc = math.comb(c * m, m) // ((c - 1) * m + 1) if m > 0 else 1
        # Fuss-Catalan (1/((c-1)m+1)) binom(cm,m)
        fc = Fraction_check = None
        from fractions import Fraction
        fc = Fraction(math.comb(c*m, m), (c-1)*m+1)
        print(f"c={c} m={m}: g-ary count={cnt}  FussCatalan={fc}  {'OK' if cnt==fc else 'MISMATCH'}")

print("\n=== TEST 2: sigma sequences vs DP paths, constant g=2, m=3,4 ===")
for m in [3, 4]:
    g = [2] * m
    trees = list(gen_trees(g))
    dppaths = set(sigma_paths([2] * (m - 1)))
    seqsetA, seqsetB = set(), set()
    for t in trees:
        sA, sB, _ = sigma_seq(t, g)
        seqsetA.add(tuple(sA)); seqsetB.add(tuple(sB))
    print(f"m={m}: #trees={len(trees)} #dp_paths={len(dppaths)}")
    print("  tree sigma seqs (conv A, pending-1):", sorted(seqsetA))
    print("  tree sigma seqs (conv B, pending)  :", sorted(seqsetB))
    print("  DP paths                          :", sorted(dppaths))
    print("  A==DP?", seqsetA == dppaths, " B==DP?", seqsetB == dppaths)
