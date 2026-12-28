"""Tests of Lemma 1 and Theorem 4 (PROOF.md, sections 2 and 5).
(a) All 3-uniform hypergraphs with 9 edges on 6 vertices are 2-colourable (complete enumeration; benchmark 10), and the
    Fano plane shows that this fails on 7 vertices.
(b) For hypergraphs with one edge less than the benchmark (random and structured), the proof's colouring is built from
    s+1 disjoint non-edges and checked."""
from itertools import combinations
from math import comb
import random
import sys
from hyper import need, CheckFailed, mask, colourable


def disjoint_sets(N, n, count, tries=400):
    """count pairwise disjoint members of N, or None if none was found. Greedy with random restarts, members with a
    small sum of degrees first. (A failure proves nothing; the controls use a separate argument.)"""
    deg = [sum(f >> v & 1 for f in N) for v in range(n)]
    weight = {f: sum(deg[v] for v in range(n) if f >> v & 1) for f in N}
    rnd = random.Random(1)
    for t in range(tries):
        noise = 0.0 if t == 0 else 0.5 * t / tries
        used, D = 0, []
        for f in sorted(N, key=lambda g: weight[g] * (1 + noise * rnd.random())):
            if not f & used:
                used |= f
                D.append(f)
                if len(D) == count:
                    return D
    return None


def colouring(E, n, r, K, s):
    """The colouring in the proof of Lemma 1, or None if there are no s+1 disjoint non-edges."""
    S = set(E)
    N = [m for m in map(mask, combinations(range(n), r)) if m not in S]
    D = disjoint_sets(N, n, s + 1) if N else None
    if D is None:
        return None
    rest = [v for v in range(n) if not any(d >> v & 1 for d in D)]
    need(len(rest) == (r - 1) * (K - s - 1), 'remaining vertices')
    return D + [mask(rest[i:i + r - 1]) for i in range(0, len(rest), r - 1)]


def proper(classes, E, n, K):
    total = 0
    for c in classes:
        if total & c:
            return False
        total |= c
    return total == (1 << n) - 1 and len(classes) <= K and not any(e & c == e for e in E for c in classes)


def main():
    triples = [mask(t) for t in combinations(range(6), 3)]
    halves = [(mask(t), 63 ^ mask(t)) for t in combinations(range(6), 3) if 0 in t]
    count = 0
    for E in combinations(triples, 9):
        S = set(E)
        need(any(a not in S and b not in S for a, b in halves), 'a 9-edge hypergraph on 6 vertices')
        count += 1
    need(count == comb(20, 9), 'enumeration')
    fano = [mask(((i) % 7, (i + 1) % 7, (i + 3) % 7)) for i in range(7)]
    need(not colourable(fano, 7, 2), 'Fano')
    print('(a) all %d hypergraphs with 9 triples on 6 points are 2-colourable; the Fano plane is not' % count)

    rnd = random.Random(832)
    tested = 0
    for r, K, s in ((3, 3, 1), (3, 4, 1), (3, 4, 2), (3, 5, 2), (3, 5, 3), (3, 6, 4), (4, 3, 1), (4, 4, 1), (4, 5, 2),
                    (5, 3, 1), (5, 5, 2)):
        n = (r - 1) * K + 1 + s
        B = comb((r - 1) * K + 1, r)
        need(2 * s + 1 <= K or (r == 3 and 5 * s <= 4 * K - 3), 'range')
        every = [mask(t) for t in combinations(range(n), r)]
        core = [m for m in every if m < 1 << (n - s)]
        need(len(core) == B, 'core')
        q = r * (s + 1) - 1
        outside = [m for m in every if m >> q]          # all r-sets not contained in the first q vertices
        inside = [m for m in every if not m >> q]
        need(len(outside) >= B, 'second extremal family')
        for trial in range(12):
            if trial < 4:
                E = core[:]
                E.remove(rnd.choice(core))
            elif trial < 6:
                E = rnd.sample(outside, B - 1)
            elif trial < 8:
                x = rnd.randrange(1, 6)
                E = rnd.sample(core, B - 1 - x) + rnd.sample([m for m in every if m >> (n - s)], x)
            else:
                E = rnd.sample(every, B - 1)
            c = colouring(E, n, r, K, s)
            need(c is not None and proper(c, E, n, K), 'colouring r=%d K=%d s=%d' % (r, K, s))
            tested += 1
        # control: with the full benchmark number of edges the complete hypergraph on n-s vertices has no s+1 disjoint
        # non-edges (all of them meet the last s vertices), so no colouring may be reported
        last = ((1 << n) - 1) ^ ((1 << (n - s)) - 1)
        chosen = set(core)
        need(all(m & last for m in every if m not in chosen), 'control: non-edges')
        need(colouring(core, n, r, K, s) is None, 'control: K_{(r-1)K+1} coloured')
        # control: a wrong colouring is rejected
        need(not proper([(1 << n) - 1], core, n, K), 'control: one class accepted')
    print('(b) %d hypergraphs with one edge less than the benchmark coloured; controls rejected' % tested)
    print('check_few_vertices: OK')


if __name__ == '__main__':
    try:
        main()
    except CheckFailed as e:
        print('FAILED:', e)
        sys.exit(1)
