# Hypergraphs with chromatic number k and few edges: how many vertices does a counterexample need?

## 1. Statements

All hypergraphs are finite. A colouring is proper if no edge is monochromatic. Isolated vertices are allowed. For r ≥ 2 and K ≥ 1 put

    B(r,K) = C((r−1)K+1, r),

the number of edges of the complete r-uniform hypergraph on (r−1)K+1 vertices, whose chromatic number is K+1.

Erdős Problem 832 (Erdős and Hajnal) asks whether, for r ≥ 3 and k sufficiently large in terms of r, every r-uniform hypergraph with chromatic number k has at least B(r,k−1) edges. Alon (Graphs Combin. 1 (1985) 387–389) answered it in the negative. The case r = 3 is open (Cherkashin, arXiv:1905.02893).

Let n₀(r,K) be the least n for which there is an r-uniform hypergraph on n vertices that has no proper colouring with K colours and has fewer than B(r,K) edges (∞ if there is none). Since isolated vertices can be added, such hypergraphs exist on n vertices exactly for n ≥ n₀(r,K). Removing an edge lowers the chromatic number by at most 1, so edges can be removed until the chromatic number is exactly K+1. So n₀(r,k−1) is the least order of a counterexample with chromatic number k. On at most (r−1)K vertices every r-uniform hypergraph is K-colourable, so n₀(r,K) ≥ (r−1)K+1.

For n = (r−1)K+1+s with 0 ≤ s ≤ K−1, that is (r−1)K+1 ≤ n ≤ rK, put q = r(s+1)−1. Let T(q,r+1,r) be the least size of a family of r-subsets of a q-set such that every (r+1)-subset contains a member (0 if q ≤ r); this is a Turán number.

**The Erdős matching conjecture (EMC).** *For r, t ≥ 2 and n ≥ rt every family of r-subsets of an n-set without t pairwise disjoint members has at most max{ C(rt−1,r), C(n,r) − C(n−t+1,r) } members.*

Results marked [EMC] use this statement; see "What is proved and what is quoted".

**Theorem 1 (the order of a counterexample and the matching problem).** Let r ≥ 3, K ≥ 2 and let n, s, q be as above.
(a) [EMC] If C(n,r) − C(q,r) ≥ B(r,K), then n₀(r,K) > n.
(b) If C(n,r) − C(q,r) + T(q,r+1,r) < B(r,K), then n₀(r,K) ≤ n.

Since B(r,K) = C(n−s,r), the inequality in (a) says C(q,r) ≤ C(n,r) − C(n−s,r): the first of the two extremal families of the matching conjecture for t = s+1 is not larger than the second. In (b) the additional term is small, because T(q,r+1,r) ≤ 4C(q,r)/(r+2) (Gao, Kuang, Pikhurko and Wang, arXiv:2608.23967, Theorem 1.1). So n₀(r,K) is, up to this term, the point where the two extremal families change places.

**Theorem 2 (large r).** [lower bound: EMC for r+t large] Let c = −ln(1−1/e) = 0.4586… . For every ε with 0 < ε < 0.1 there is a number R such that for all r ≥ R and all K ≥ 3

    rK − ⌊(c+ε)K/r⌋ ≤ n₀(r,K) ≤ rK − ⌊(c−ε)K/r⌋.

**Theorem 3 (K at most 2r).**
(a) [EMC] n₀(r,K) ≥ rK for all r ≥ 3 and 3 ≤ K ≤ 2r.
(b) n₀(r,K) ≤ rK for all r ≥ 23 and K ≥ 3.
(c) (By computation.) n₀(r,K) ≤ rK for all r and K with 4 ≤ r ≤ 22 and 3 ≤ K ≤ 2r, except possibly for the 52 pairs

    r = 4: K ≤ 8;  r = 5: K ≤ 10;  r = 6, 7: K ≤ 6;  8 ≤ r ≤ 13: K ≤ 5;  r = 14, 15, 16: K ≤ 4;  17 ≤ r ≤ 22: K = 3.

So, given the EMC, n₀(r,K) = rK for all r ≥ 23 and 3 ≤ K ≤ 2r and for all pairs in (c) outside the list; for the 52 pairs n₀(r,K) is rK or rK+1, by Theorem 5.

**Theorem 4 (what follows without the full EMC).**
(a) n₀(r,2) = 2r+1 for all r ≥ 3.
(b) n₀(r,K) > (r−1)K + 1 + (K−1)/2 for all r ≥ 3 and K ≥ 1.
(c) n₀(3,K) > 2K + 1 + (4K−3)/5 for all K ≥ 2.

**Theorem 5 (included for completeness).** n₀(r,K) ≤ rK+1 for all r ≥ 4 and K ≥ 2. In particular the bound B(r,k−1) fails for every r ≥ 4 and every k ≥ 3, not only for large k.

**Corollary of Theorem 5.** Except for the pairs (3,k) with k ≥ 4, which we do not decide, the following holds for r ≥ 2 and k ≥ 2: every r-uniform hypergraph with chromatic number k has at least B(r,k−1) edges if and only if r = 2 or k = 2. (For r = 2 this is the classical fact about graphs, for k = 2 it is trivial, for (3,3) see the Fano plane.)

**What is proved and what is quoted.**

* *EMC.* We read the statements of the following sources, not their proofs, and we compiled none of the Lean proofs.
  All parameters: R. Hjulskov (hexagonmath.org/2612.05983 and github.com/rasmushjulskov/erdos-matching-conjecture, version 3.0.0 of 25 December 2026; a computer-assisted proof which according to its author is checked completely by Lean), and github.com/lingium/EMC-full (25 December 2026, Lean, a reconstruction of Hjulskov's proof).
  Large parameters: Z. Ling (arXiv:2612.27190, for r+t ≥ K₀ with an absolute constant K₀, with a Lean proof in github.com/lingium/EMC), and independently Iarovikova, Koshelev, Kupavskii, Noskov, Shubin, Sokolov, Terekhov and Tian (arXiv:2612.23446, for n ≥ n₀ and all r, t). Each of these two is enough for Theorem 2.
  Theorems 1(a), 2 (lower bound) and 3(a) are conditional on these sources.
* *Turán numbers.* Theorem 2 (upper bound), Theorem 3(b) and part of the computation in Theorem 3(c) use T(n,r+1,r) ≤ 2C(n,r)/(1+⌊(r+1)/2⌋) for all n > r (arXiv:2608.23967, Theorem 1.1; statement read).
* *Theorem 4(b), (c)* use two published theorems of Frankl on the matching problem.
* Theorems 1(b), 4(a) and 5 are proved completely here.

**What was known.**

* *Theorem 5.* The argument is Alon's (Lemma 3 below; his Proposition 1 is stated for all r and k). With it, every upper bound for T(rK+1,r+1,r) below B(r,K) gives the theorem for this pair, and T(n,r+1,r)/C(n,r) does not decrease with n, so bounds for its limit t(r+1,r) hold for every n. The bound t(2h+1,2h) ≤ 1/4 + 2^(−2h) of de Caen, Kreher and Wiseman (Congr. Numer. 65 (1988) 277–280, as quoted in Keevash's survey "Hypergraph Turán problems", p. 25), with Lemma 6 for odd r, gives **all r ≥ 6 and K ≥ 2** (compare section 6.2). For r ≥ 13 the bound of arXiv:2608.23967 is enough, and for r ≥ 18 the bound in Alon's paper. For r = 4 and 5 the values of T(n,5,4) in the table of Sidorenko, arXiv:2009.12955 (de Caen, Kreher and Wiseman; Markström), with Lemma 6, give (4,2), (4,3), (4,4), (5,2), (5,3), and Giraud's bound t(5,4) ≤ 5/16 gives K ≥ 15 for r = 4 and K ≥ 6 for r = 5. The bounds that we found do not cover (4,K) for 5 ≤ K ≤ 14, (5,4) and (5,5); there the average over the same published construction is enough. For r = 4 and arbitrarily large k there are Lean proofs (github.com/plby/lean-proofs, github.com/lefttosolve2/open-math-agents, github.com/firesh/erdos832-lean). Cherkashin and Petrov (arXiv:1808.01482, p. 1) write, about large numbers of colours, that "different bounds on Turán numbers beat the complete hypergraph construction" for every r > 3; so for large k the second sentence of Theorem 5 is in print. Wu and Qian (doi:10.5281/zenodo.25118041, December 2026, Proposition 4) use Turán families on rK+1 vertices for every r ≥ 4 and large K to get hypergraphs without proper K-colouring whose maximum degree is smaller than that of the complete hypergraph; they do not consider the number of edges or fewer vertices. We have not seen Theorem 5 for all k ≥ 3 in print.
* *Theorem 4(a).* The lower bound is in Erdős, "On a combinatorial problem III" (Canad. Math. Bull. 12 (1969), p. 416: the least number of edges of an r-uniform hypergraph on 2r−1 or 2r vertices that is not 2-colourable is C(2r−1,r)). The upper bound is the case K = 2 of Theorem 5, and the Fano plane for r = 3.
* *Lemma 1 and Theorem 4(b), (c).* The idea is not ours. A public review of 27 December 2026 (submission 7ftkv1 at erdosproblemaday.com, on values computed in D. Balsa's repository github.com/davidbp87-droid/erdos-832-fixed-order-min-edges) uses it for n = (r−1)K+2 and for r = 3, K = 4, n = 11.
* *Theorems 1 to 3.* We found no earlier statement about n₀(r,K) for K ≥ 3, and none that connects this problem with the crossover of the two extremal families of the matching conjecture.

## 2. Proof of Theorem 1

**Lemma 1.** Let H be an r-uniform hypergraph on n = (r−1)K+1+s vertices, 0 ≤ s ≤ K−1, without proper K-colouring, and let N be the set of all r-subsets of the vertex set that are not edges. Then N does not contain s+1 pairwise disjoint sets.

*Proof.* Otherwise use s+1 such sets as colour classes. There remain

    (r−1)K + 1 + s − r(s+1) = (r−1)(K−s−1)

vertices, which can be divided into K−s−1 classes of size r−1. No class contains an edge, so H is K-colourable, a contradiction. ∎

**(a)** Let H be an r-uniform hypergraph on n vertices without proper K-colouring, and N as in Lemma 1. If s = 0, then N is empty and e(H) = C(n,r) = B(r,K). Let s ≥ 1 and t = s+1 ≥ 2. By the computation in Lemma 1, n − rt = (r−1)(K−s−1) ≥ 0. So the EMC applies to N; here rt−1 = q and n−t+1 = n−s = (r−1)K+1. Hence

    e(H) = C(n,r) − |N| ≥ min{ C(n,r) − C(q,r), B(r,K) }.     (1)

If C(n,r) − C(q,r) ≥ B(r,K), then e(H) ≥ B(r,K). So there is no counterexample on n vertices, and by the remark on isolated vertices none on fewer vertices. ∎

**(b)** follows from the next lemma.

**Lemma 2.** There is an r-uniform hypergraph on n vertices without proper K-colouring that has C(n,r) − C(q,r) + T(q,r+1,r) edges.

*Proof.* Note that n − q = (r−1)(K−1−s) + 1 > 0. Let Q be a set of q of the n vertices and F a family of T(q,r+1,r) r-subsets of Q such that every (r+1)-subset of Q contains a member. The edges are the members of F and all r-sets that are not contained in Q. Consider a partition of the vertices into K classes that contain no edge. A class with at least r vertices is contained in Q, and it has exactly r vertices. There are at most ⌊q/r⌋ = s such classes. So there are at most K(r−1) + s < n vertices, a contradiction. ∎

## 3. Proof of Theorem 2

Let N = rK, let z be an integer with 0 ≤ z ≤ K−1, and

    n = N − z,   s = K−1−z,   q = r(s+1) − 1 = N − rz − 1.

Then n = (r−1)K+1+s and n − q = (r−1)z + 1 > 0.

**Notation and estimates.** Put

    b = B(r,K)/C(N,r),   α = C(n,r)/C(N,r),   γ = C(q,r)/C(N,r),   β_K = (1−1/K)^{K−1}.

The sequence β_K is decreasing with limit 1/e, and β_3 = 4/9.

(E1) (1 − 1/(r−1))·β_K ≤ b ≤ β_K. *Proof.* Writing the binomial coefficients with factorials one gets b = Π_{j=0}^{K−2} (1 − r/(N−j)). Every factor is at most 1 − 1/K. As N−j > (r−1)K, every factor is at least 1 − (1/K)(1+1/(r−1)) = (1−1/K)·(1 − 1/((K−1)(r−1))). The product of the K−1 second factors is at least 1 − 1/(r−1) by Bernoulli's inequality.

(E2) γ ≤ (q/N)^r ≤ (1−z/K)^r ≤ e^{−zr/K}, since γ = Π_{i<r} (q−i)/(N−i).

(E3) γ ≥ (1 − u/r)^r with u = (rz+1)/(K−1), if u < r. *Proof.* (q−i)/(N−i) = 1 − (rz+1)/(N−i), and N−i ≥ N−r+1 > r(K−1).

(E4) 1 − zr/(N−z+1) ≤ α ≤ 1, since α = Π_{j=0}^{z−1} (1 − r/(N−j)).

*Lower bound for n₀.* Let z = ⌊(c+ε)K/r⌋ + 1. We show that for r ≥ R the condition of Theorem 1(a) holds for n = rK − z. Then n₀(r,K) ≥ rK − z + 1, as claimed. For large r we have z ≤ K−2: if (c+ε)K < r, then z = 1 and K ≥ 3; otherwise K ≥ r and z ≤ 0.6K/r + 1. So by Theorem 1(a) it is enough to show α − γ ≥ b. (Here r, and so r + t and n, is as large as we like, so the sources for large parameters are enough.)

As zr/K > c+ε, (E2) gives γ < e^{−c−ε} = (1−1/e)e^{−ε}. Moreover z/K ≤ (c+ε)/r + 1/K, so by (E4) α → 1 if r and K tend to infinity. Since b ≤ β_K → 1/e,

    α − γ − b ≥ 1 − (1−1/e)e^{−ε} − 1/e − o(1) = (1−1/e)(1−e^{−ε}) − o(1)   (r, K → ∞).

So there are K₁ and R₁, depending on ε, such that α − γ ≥ b for K ≥ K₁ and r ≥ R₁. For the finitely many K with 3 ≤ K < K₁ and r > K₁ we have z = 1, α = 1 − 1/K and γ ≤ e^{−r/K₁}, and

    1 − 1/K − β_K ≥ 2/3 − 4/9 = 2/9,

because the left side increases with K. So α − γ ≥ b for these K too if r is large.

*Upper bound for n₀.* Put τ(r) = 2/(1+⌊(r+1)/2⌋) ≤ 4/(r+2), so that T(m,r+1,r) ≤ τ(r)·C(m,r) for all m > r. Let z = ⌊(c−ε)K/r⌋. By Theorem 1(b) it is enough to show α − γ + τ(r)γ < b, and we show α − γ + τ(r) < b for r ≥ R.

If z = 0, then α − γ = 1 − C(N−1,r)/C(N,r) = 1/K. We have β_K − 1/K ≥ 1/9 for K ≥ 3: for K = 3 there is equality, and for K ≥ 4 it is greater than 1/e − 1/4 > 0.117. By (E1), b − 1/K ≥ 1/9 − 1/(r−1), which is greater than τ(r) for large r.

If z ≥ 1, then K ≥ r/(c−ε) > 2r, so K → ∞ if r → ∞. In (E3), u ≤ ((c−ε)K+1)/(K−1) = c − ε + o(1), so γ ≥ e^{−(c−ε)} − o(1). So

    α − γ + τ(r) ≤ 1 − (1−1/e)e^{ε} + o(1) = 1/e − (1−1/e)(e^{ε}−1) + o(1),   b ≥ (1−1/(r−1))/e,

and the first number is smaller than the second for large r. ∎

## 4. Proof of Theorem 3

We use N, b, β_K, (E1) and τ(r) from section 3.

**(a)** Let 3 ≤ K ≤ 2r. We apply Theorem 1(a) with n = rK−1 (so z = 1, s = K−2, q = N−r−1). Then C(n,r)/C(N,r) = 1 − 1/K, and since b ≤ β_K it is enough to show

    γ + β_K + 1/K ≤ 1,   where γ = C(N−r−1,r)/C(N,r).     (2)

We have γ = Π_{i<r} (N−r−1−i)/(N−i) ≤ (1 − (r+1)/(rK))^r < e^{−(r+1)/K}. The sequences β_K and 1/K decrease.

*K ≥ 24.* Since r ≥ K/2, γ < e^{−1/2−1/K}. The function x + e^{−1/2−x} is increasing for x ≥ 0, so e^{−1/2−1/K} + 1/K decreases in K. Hence γ + β_K + 1/K is less than the value of e^{−1/2−1/K} + β_K + 1/K at K = 24, which is e^{−13/24} + (23/24)^{23} + 1/24 < 0.5818 + 0.3758 + 0.0417 < 1.

*K ≤ 23 and r ≥ 23.* For K ≥ 5, (r+1)/K > 1 and γ + β_K + 1/K < 0.3679 + 0.4096 + 0.2 < 1. For K = 3 and 4, (r+1)/K ≥ 6 and γ + β_K + 1/K < 0.003 + 4/9 + 1/3 < 1.

*K ≤ 23 and r ≤ 22.* These are 339 pairs (r,K) with 3 ≤ r ≤ 22 and 3 ≤ K ≤ min(23, 2r). For them the inequality C(rK−1,r) − C(rK−r−1,r) ≥ B(r,K) was checked in exact integers (`check_explicit.py`). ∎

**(b)** Let r ≥ 23. We apply Theorem 1(b) with n = rK (z = 0, s = K−1, q = N−1). Here C(q,r)/C(N,r) = 1 − 1/K, so it is enough to show

    τ(r)(1 − 1/K) < b − 1/K.     (3)

We have τ(r) ≤ 2/13, because ⌊(r+1)/2⌋ ≥ 12, and by (E1) b ≥ (21/22)β_K.

*K = 3.* Here b = (2/3)(2r−1)/(3r−1), so b − 1/3 = (r−1)/(3(3r−1)). This increases with r and is 22/204 > 0.1078 for r = 23, and (2/3)(2/13) < 0.1026.

*K = 4.* β_4 = 27/64, b − 1/4 > 0.152, and (3/4)(2/13) < 0.116.

*K = 5.* β_5 = 256/625, b − 1/5 > 0.190, and (4/5)(2/13) < 0.124.

*K ≥ 6.* β_K > 1/e > 0.3678, b − 1/K > 0.351 − 0.1667 > 0.184, and 2/13 < 0.154. ∎

**(c)** For these 456 pairs the program `check_explicit.py` tests in exact integers whether

    C(rK,r) − C(rK−1,r) + T' < B(r,K),

where T' is the smaller of the integer parts of τ(r)·C(rK−1,r) and of the bound T*(rK−1,r) of section 6. This holds for all but the 52 pairs. The program finds that the pairs in the list do not satisfy the inequality with these two bounds; this does not decide them. ∎

## 5. Proof of Theorem 4

**(a)** Let H be an r-uniform hypergraph on 2r vertices that is not 2-colourable. Each of the C(2r,r)/2 partitions into two r-sets contains an edge, and different partitions have no r-set in common. So H has at least C(2r,r)/2 = C(2r−1,r) = B(r,2) edges, and n₀(r,2) ≥ 2r+1. Equality holds by Theorem 5 for r ≥ 4 and by the Fano plane, which has 7 < 10 edges, for r = 3. ∎

For (b) and (c) let H, n, s and N be as in Lemma 1; we show that H has at least B(r,K) edges if n is at most the bound in the theorem. In (b) we have 2s+1 ≤ K, and in (c) s ≤ (4K−3)/5 < K, so s+1 ≤ K in both cases, and Lemma 1 applies.

**Quoted theorem (Frankl).** *Let N be a family of r-subsets of an n-set without s+1 pairwise disjoint members.*
*(i) If n ≥ (2s+1)r − s, then |N| ≤ C(n,r) − C(n−s,r).*
*(ii) If r = 3 and n ≥ 3(s+1) − 1, then |N| ≤ max{ C(n,3) − C(n−s,3), C(3s+2,3) }.*

Sources: (i) P. Frankl, J. Combin. Theory Ser. A 120 (2013) 1068–1072; (ii) P. Frankl, Discrete Appl. Math. 216 (2017) 562–581. We did not open these two papers. We take the statements from Frankl and Kupavskii, arXiv:1901.09278 (remarks after Theorem 8: the range n ≥ s+1+(2s+1)(k−1) for uniformity k, which is (i), and the case k = 3), and Guo and Lu, arXiv:2404.09720 (introduction). For s = 0 statement (i) is trivial and for s = 1 it is the Erdős–Ko–Rado theorem.

**(b)** The condition n ≥ (2s+1)r − s reads (r−1)K + 1 + s ≥ 2sr + r − s, that is (r−1)K ≥ (r−1)(2s+1), that is K ≥ 2s+1. It holds. So

    e(H) = C(n,r) − |N| ≥ C(n−s,r) = C((r−1)K+1, r) = B(r,K).

**(c)** Here n = 2K+1+s ≥ 3(s+1), because K ≥ s+1. By (ii), e(H) is at least the smaller of C(n−s,3) = B(3,K) and C(n,3) − C(3s+2,3). For s = 0 the second number is C(2K+1,3) − 0 (as N is empty), so let s ≥ 1. Then

    6[ C(n,3) − C(3s+2,3) − C(2K+1,3) ] = s·p(s),   p(s) = 12K² + 6Ks − 26s² − 27s − 7,

because 6·C(x+1,3) = x³ − x, applied with x = 2K+s, 3s+1 and 2K. The function p is concave in s, and

    p(1) = 12K² + 6K − 60 ≥ 0 for K ≥ 2,   p((4K−3)/5) = (4K² − 6K − 4)/25 = 2(2K+1)(K−2)/25 ≥ 0 for K ≥ 2.

So p ≥ 0 for 1 ≤ s ≤ (4K−3)/5, and e(H) ≥ B(3,K). ∎

Both parts are weaker than what Theorem 1(a) gives with the full EMC. We keep them because they need only published theorems.

## 6. Proof of Theorem 5

### 6.1. Families of r-sets such that every (r+1)-set contains a member

**Lemma 3.** Let F be a family of r-subsets of a set V with rK+1 elements such that every (r+1)-subset of V contains a member of F. Then the hypergraph (V,F) has no proper colouring with K colours.

*Proof.* In every colouring with K colours some r+1 vertices have the same colour, and they contain an edge. ∎

This is Alon's argument. The construction in the next lemma is known: it is due to Giraud (Discrete Math. 84 (1990) 319–321) for r = 4 and to de Caen, Kreher and Wiseman (1988) for all even r, and the Lean files on Problem 832 use it for r = 4 with a bilinear form over the field with two elements. We give complete proofs and do not rely on any source for them.

**Lemma 4.** Let r ≥ 4 be even and let M be a matrix with entries ±1 and with a rows and b columns. Let V be the disjoint union of the set of rows and the set of columns, n = a+b. Let F(M) consist of all r-sets of rows, all r-sets of columns, and all sets I ∪ J with |I| + |J| = r, where I is a set of rows, J is a set of columns, |I| and |J| are even and not 0, and the product of all entries M(i,j) with i ∈ I, j ∈ J is +1. Then every (r+1)-subset of V contains a member of F(M).

*Proof.* Let X be an (r+1)-set, P its rows and Q its columns. As |P|+|Q| is odd, one of them is odd and the other even. The situation is symmetric, so let |P| be odd and |Q| even. If Q is empty, X consists of r+1 rows and contains an r-set of rows. If |P| = 1, then Q is an r-set of columns. Let |P| ≥ 3 and |Q| ≥ 2. For i ∈ P let ρ(i) be the product of M(i,j) over j ∈ Q, and let R be the product of all ρ(i), i ∈ P. The product of the entries of (P∖{i}) × Q is R·ρ(i). If it were −1 for all i ∈ P, then ρ(i) = −R for all i, and R = (−R)^{|P|} = −R since |P| is odd, which is impossible. So for some i the set (P∖{i}) ∪ Q is in F(M). ∎

**Lemma 5.** Let r ≥ 4 be even, n ≥ r and m = ⌊n/2⌋. There is a matrix M with m rows and n−m columns such that |F(M)| ≤ E(n,r), where

    E(n,r) = ¼·[ C(n,r) + (−1)^{r/2}·C(m,r/2) ] + ½·[ C(m,r) + C(n−m,r) ].

*Proof.* Choose the entries independently and uniformly from ±1. Every pair (I,J) with |I|, |J| even and not 0 has product +1 with probability ½. So the average of |F(M)| is

    C(m,r) + C(n−m,r) + ½·Σ_{i even, 0<i<r} C(m,i)C(n−m,r−i) = ½·[ Σ_{i even, 0≤i≤r} C(m,i)C(n−m,r−i) + C(m,r) + C(n−m,r) ].

The last sum is ½[C(n,r) + w], where w is the coefficient of x^r in (1−x)^m(1+x)^{n−m}. This polynomial is (1−x²)^m or (1−x²)^m(1+x), and since r is even, w = (−1)^{r/2}C(m,r/2) in both cases. ∎

**Lemma 6.** Let F be a family of (r−1)-subsets of an n-set V such that every r-subset of V contains a member of F. Then there is a family G of r-subsets of V with |G| ≤ |F|·(n−r+1)/r such that every (r+1)-subset of V contains a member of G.

*Proof.* Take a linear order of V and let G consist of all sets f ∪ {x} with f ∈ F and x smaller than every element of f. If X is an (r+1)-set with least element x, then X∖{x} contains some f ∈ F, and f ∪ {x} ∈ G. For a random order, each of the n−r+1 elements x outside f is smaller than all elements of f with probability 1/r. So the average of |G| is at most |F|(n−r+1)/r. ∎

For even r put T*(n,r) = E(n,r), and for odd r ≥ 5 put T*(n,r) = E(n,r−1)·(n−r+1)/r. By Lemmas 4–6 there is a family of at most T*(n,r) sets of size r such that every (r+1)-set contains one of them.

So, by Lemma 3, Theorem 5 follows if for every r ≥ 4 and K ≥ 2 there is such a family on rK+1 elements with fewer than B(r,K) members.

It exists if T*(rK+1,r) < B(r,K). This is proved in section 6.2 for all r ≥ 4 and K ≥ 2 except (r,K) = (4,2) and (5,2). For these two pairs T* is 36 > 35 and 133 > 126, and we use special matrices (section 6.3).

### 6.2. The inequality

Let n = rK+1. We use

    ρ(r,K) := B(r,K)/C(n,r) = Π_{j=0}^{K−1} (n−r−j)/(n−j),   1/ρ(r,K) = Π_{j=0}^{K−1} (1 + r/(n−r−j)).     (4)

(Write both binomial coefficients with factorials and use n − ((r−1)K+1) = K.) Let r' be the even one of the numbers r and r−1, h = r'/2 and m = ⌊n/2⌋. Since C(n,r) = C(n,r−1)(n−r+1)/r, in both parities

    T*(n,r)/C(n,r) = E(n,r')/C(n,r') = 1/4 + (−1)^h·C(m,h)/(4C(n,r')) + [C(m,r') + C(n−m,r')]/(2C(n,r')).     (5)

We have to show that this is smaller than ρ(r,K).

**r ≥ 6 and K ≥ 3.** We bound the terms of (5).

*Last term.* We show that it is smaller than 2^{−r'}. If n = 2m, it is C(m,r')/C(2m,r') = Π_{j<r'} (m−j)/(2m−j); the factor for j = 0 is ½ and the others are smaller. If n = 2m+1, it is the mean of C(m,r')/C(2m+1,r') and C(m+1,r')/C(2m+1,r'). In the first quotient all factors (m−j)/(2m+1−j) are smaller than ½. In the second the factors are (m+1−j)/(2m+1−j); for j ≥ 2 they are smaller than ½, and the product of the first three is

    (m+1)m(m−1)/((2m+1)·2m·(2m−1)) = (m²−1)/(2(4m²−1)) < 1/8.

*Middle term.* C(n,2h) ≥ C(2m,2h) ≥ C(m,h)², so its absolute value is at most 1/(4C(m,h)). As n ≥ 3r+1 ≥ 6h+1, we have m ≥ 3h, and C(m,h) ≥ C(3h,h) ≥ C(9,3) = 84 because h ≥ 3.

So (5) is smaller than 1/4 + 1/64 + 1/336 < 0.2687.

*Benchmark.* In (4) every n−r−j is at least n−r−K+1 = (r−1)(K−1)+1. The number r/((r−1)(K−1)+1) does not increase with r, because r(K−1) ≥ (r−1)(K−1)+1 for K ≥ 2. So for r ≥ 6

    1/ρ(r,K) ≤ (1+x)^K,   x = 6/(5(K−1)+1) = 6/(5K−4).

The right side decreases in K: K = (6/x+4)/5 and dx/dK = −5x²/6, so the derivative of K·ln(1+x) is

    ln(1+x) − (x + 2x²/3)/(1+x) < 0,

because ln(1+x) ≤ (x + x²/2)/(1+x) for x ≥ 0 (both sides are 0 at x = 0, and the derivative of the right side minus that of the left side is x²/(2(1+x)²)). So 1/ρ(r,K) ≤ (17/11)³ and ρ(r,K) ≥ 1331/4913 > 0.2709. This is larger than 0.2687.

**r ≥ 6 and K = 2.** Here n = 2r+1, m = r, n−m = r+1 and, by (4),

    ρ(r,2) = (r+1)r/((2r+1)·2r) = (r+1)/(2(2r+1)) = 1/4 + 1/(4(2r+1)).

*r even.* C(r,r) + C(r+1,r) = r+2. After multiplication by 4C(2r+1,r), the claim (5) < ρ(r,2) follows from

    C(r,r/2) + 2(r+2) < C(2r+1,r)/(2r+1) = C(2r,r)/(r+1).

We show 2^r + 2r + 4 < C(2r,r)/(r+1) for all r ≥ 6. For r = 6 this is 80 < 132. From r to r+1 the left side grows at most by the factor 2, the right side by the factor 2(2r+1)/(r+2) > 2.

*r odd, r ≥ 7.* C(r,r−1) + C(r+1,r−1) = r + r(r+1)/2 = r(r+3)/2. After multiplication by 4C(2r+1,r−1), the claim follows from

    C(r,(r−1)/2) + r(r+3) < C(2r+1,r−1)/(2r+1) = C(2r,r−1)/(r+2).

We show 2^r + r(r+3) < C(2r,r−1)/(r+2) for all r ≥ 7. For r = 7 this is 198 < 3003/9 = 333.6… . From r to r+1 the left side grows at most by the factor 2, since (r+1)(r+4) ≤ 2r(r+3). The right side is (2r)!/((r−1)!(r+2)!) and grows by the factor (2r+2)(2r+1)/(r(r+3)) > 2, since 4r²+6r+2 > 2r²+6r.

**r = 4 and K ≥ 3.** Here n = 4K+1 and m = 2K, and

    24·E(4K+1,4) = 4K(2K−1)(10K²−3K+2),   24·B(4,K) = 3K(3K−2)(9K²−1),
    24·[B(4,K) − E(4K+1,4)] = K(K³ + 10K² − 37K + 14).

The factor in brackets is 20 for K = 3, and its derivative 3K²+20K−37 is positive for K ≥ 2. So the difference is positive for K ≥ 3.

**r = 5 and K ≥ 3.** Here n = 5K+1 and T*(n,5) = E(5K+1,4)(5K−3)/5. Lemma 5 gives

    24·E(2m+1,4) = m(m−1)(5m²−3m+4),   24·E(2m,4) = m(m−1)(5m²−13m+12).

With m = 5K/2 for even K and m = (5K+1)/2 for odd K, the difference D = 16·120·[B(5,K) − T*(5K+1,5)] is

    D = K(759K⁴ − 1105K³ − 4380K² + 4180K − 864)              for even K,
    D = 759K⁵ − 1105K⁴ − 3630K³ + 2530K² − 9K − 81            for odd K.

For even K ≥ 4: 759K⁴ − 1105K³ ≥ (3036−1105)K³ ≥ 7724K² > 4380K², and 4180K > 864. So D > 0. For K = 3, D = 19584. For odd K ≥ 5: 759K⁵ − 1105K⁴ ≥ 2690K⁴ ≥ 13450K³ > 3630K³, and 2530K² > 9K + 81. So D > 0.

### 6.3. The pairs (r,K) = (4,2) and (5,2)

For r = 4 the number of members of F(M) depends only on the numbers of places in which two rows agree. If two rows of length b agree in p places, the pairs of columns {j,j'} for which the product of the four entries is +1 are those inside the p places of agreement or inside the b−p other places. So these two rows contribute C(p,2) + C(b−p,2).

**(4,2).** B(4,2) = C(7,4) = 35. Take a Hadamard matrix of order 4 and add a column of ones. Two rows agree in 2 of the first four places, so in 3 places of five, and contribute 3+1 = 4. On 4+5 = 9 vertices |F(M)| = C(4,4) + C(5,4) + 6·4 = 30 < 35.

**(5,2).** B(5,2) = C(9,5) = 126. Consider the matrix with 5 rows and 6 columns

    + + + + + +
    + + + − − +
    + + + + − −
    + − + − + −
    + − − + − +

Among the 10 pairs of rows, 6 agree in 3 places and contribute 3+3 = 6, and 4 agree in 2 or 4 places and contribute 1+6 = 7. On 5+6 = 11 vertices |F(M)| = C(5,4) + C(6,4) + 36 + 28 = 84. (The matrix consists of five rows of the symmetric conference matrix of order 6 with signs on the diagonal.) By Lemma 6 there is a family of at most 84·7/5 = 117.6, so at most 117, sets of size 5 such that every 6-set contains one of them. 117 < 126.

In both cases n = rK+1, and Lemma 3 applies. This completes the proof of Theorem 5. ∎

## 7. Remarks and limits

1. The number R in Theorem 2 is not computed. In the source for large parameters Ling states that K₀ = 2^45 is admissible, with details still to appear; the full EMC removes K₀.
2. For all r ≥ 3 and K ≥ 2, given the EMC, n₀(r,K) is at least the least n in [(r−1)K+1, rK] with C(n,r) − C(q,r) < B(r,K), and at least rK+1 if there is none. For the parameters in the programs the inequality in Theorem 1(a) changes from true to false exactly once when n runs through this interval. We did not prove this in general, and no proof here uses it.
3. The numbers n₀(r,K) for the 52 pairs of Theorem 3(c) are not decided. A better upper bound for T(rK−1,r+1,r) would decide some of them.
4. For fixed r and K → ∞ the quotient ρ(r,K) of section 6.2 tends to ((r−1)/r)^r, and (5) tends to 1/4 + 2^{−r'}. For r = 4 these limits are 81/256 and 80/256, and for K = 3 the average bound gives 207 edges against 210. So for r = 4 and 5 the margin is small and an exact comparison is needed.
5. For r = 3 and K ≥ 3 we do not know whether n₀(3,K) is finite; this is the open case of the problem. Lemma 3 cannot give a counterexample for r = 3 and large K: every such family of triples has asymptotic density at least 0.438 (Razborov; quoted from the introduction of arXiv:2406.07443), and ρ(3,K) tends to 8/27.
6. The hypergraphs of Theorem 5 are not claimed to have the least possible number of edges. We did not study the hypergraphs with exactly B(r,K) edges.

## 8. What the programs check

The only places where a proof uses a program are the 339 pairs in Theorem 3(a) with r ≤ 22 and Theorem 3(c).

* `check_explicit.py` (exact integers and fractions): the 339 pairs; the 456 pairs of Theorem 3(c) and the list of the 52 exceptions; as a check of the part proved by hand, both inequalities of Theorem 3 for all 18720 pairs with 23 ≤ r ≤ 139 and 3 ≤ K ≤ 2r; the numbers in section 4. Controls: the lower inequality fails for (30,66), the upper one for K = 2, for (22,3), and for (23,3) with a slightly weaker Turán bound.
* `check_threshold.py`: 12 hypergraphs of Lemma 2 for small parameters, with their number of edges and an exact colouring test; the estimates (E1) to (E4) in exact arithmetic for random parameters; for r = 50, 100, 200 and nine values of K up to 2000, the inequality of Theorem 1(a) for every n in the interval: it changes from true to false once, and the least n for which it is false is rK − ⌊cK/r⌋ in these 27 cases. For larger K this formula is not exact: for r = 50 it fails for 121 of the values 3 ≤ K < 1500, first for K = 217.
* `check_few_vertices.py`: all 167960 hypergraphs with 9 triples on 6 vertices are 2-colourable (r = 3, K = 2, n = 6); for 132 hypergraphs with B(r,K) − 1 edges in the range of Theorem 4 the colouring of Lemma 1 is built and checked.
* `check_inequalities.py`: the closed form in Lemma 5 for r ≤ 20 and n < 70; T*(rK+1,r) < B(r,K) for 4 ≤ r ≤ 60 and 2 ≤ K < 300 except for (4,2) and (5,2); the polynomial identities of sections 5 and 6.2; the estimates of 6.2 in a range.
* `check_constructions.py`: explicit families for (r,K) = (4,2), (5,2), (4,3), (6,2), (4,4), (4,5), (8,2), (5,3), (7,2). Every (r+1)-set contains an edge, the number of edges is below B(r,K), and for the cases with at most 15 vertices an exact colouring algorithm that does not use Lemma 3 finds no proper colouring with K colours.
