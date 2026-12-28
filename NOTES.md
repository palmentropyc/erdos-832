# Notes on 832

## How the result was found (28 December 2026)
* Target: the counterexamples of Alon are for large k. For which k and on how many vertices do they begin?
* First step: the average number of edges of the matrix construction is below the benchmark for all r ≥ 4, K ≥ 2 except (4,2) and (5,2); special matrices settle these two.
* Second step: the non-edges of a hypergraph without K-colouring on (r−1)K+1+s vertices contain no s+1 disjoint sets. This connects the problem with the Erdős matching conjecture.
* Then we read Alon's paper (it is on the author's page at Princeton) and saw that his Proposition 1 is stated for all k. It gives counterexamples on rK+1 vertices for large r and all K. So this statement (now Theorem 5) alone was too little, and we looked for the exact number of vertices. The two extremal families of the matching conjecture give the lower and the upper bound (now Theorems 1 and 2).
* Third step, after the review: with the full matching conjecture and a better published Turán bound the statement becomes explicit (now Theorem 3).

## Failed attempts
* A 3-uniform hypergraph that is not 3-colourable with fewer than 35 edges: we started a local search on 10, 11 and 12 vertices, but its logs are empty (not even the final line was written), so it gives no evidence. The case r = 3, k ≥ 4 stays open.
* An unconditional lower bound for K ≥ 3 on rK − 1 vertices by averaging over partitions gives only C(rK,r)/K, which is smaller than B(r,K).

## Review before publication (28 December 2026)
An internal review of the first version by another AI agent, with its own programs, found all statements correct. It also showed that the theorem on rK+1 vertices follows almost completely from published Turán bounds, and that the new part is the asymptotic theorem. The text was rebuilt after that:

| first version | now | what the referee saw |
|---|---|---|
| Theorem 1 (rK+1 vertices) | Theorem 5, "for completeness", with the published sources that the referee named | proof unchanged (section 6) |
| Theorem 2 (from Frankl's theorems) | Theorem 4(b), (c) | proof unchanged |
| Theorem 3(a) (K = 2) | Theorem 4(a) | proof unchanged; the referee pointed to Erdős 1969 for the lower bound |
| Theorem 3(b) (large r) | Theorem 2 | proof as before; the Turán bound of arXiv:2608.23967 replaces the function g of Alon's paper, and the input is quoted through Theorem 1 |
| – | Theorem 1 (criterion) | proposed by the referee for part (a) with the full matching conjecture; part (b) is the old Lemma 5. The final wording was not seen |
| – | Theorem 3 (K ≤ 2r) | the referee proposed n₀ = rK for r ≥ 23, 3 ≤ K ≤ 2r and checked a range with a program. The proof by hand, the extension of the lower bound to all r ≥ 3, the 339 pairs and the list of 52 pairs were written afterwards and were NOT seen by the referee |

The program `check_explicit.py` and the new parts of `check_threshold.py` (all orders n, one change of sign, the 121 values for r = 50) were also written after the review.

## Submissions of others on the same site
* erdosproblemaday.com has one submission on 832: 7ftkv1 (D. Balsa, 26 December 2026, verified; repository davidbp87-droid/erdos-832-fixed-order-min-edges). It computes the least number of edges f_{r,K}(n) on n vertices: 35 for (3,3) and n = 7, 8, 9; 84 for (3,4) and n = 9, 10, 11; 210 for (4,3) and n = 10, 11. In our notation it shows n₀(3,3) > 9, n₀(3,4) > 11, n₀(4,3) > 11. It has no general statement and no counterexample. The public review (27 December 2026) proves the values for n = (r−1)K+1 and (r−1)K+2 and the value for (3,4), n = 11, with the argument of our Lemma 1. So the idea of Lemma 1 is public and is credited. n₀(3,3) > 9 is stronger than our bounds in that case (Theorem 3(a) gives n₀(3,3) ≥ 9). Theorems 1, 2, 3 and 5 are not contained in the submission or its review.
* The page report/832 does not exist (HTTP 404 on 28 December 2026).

## Searches for prior work (all on 28 December 2026)
* GitHub: ops/ghprior.sh 832 (twice); ops/ghname.sh with 'erdos 832', 'matching conjecture', 'Alon chromatic hypergraph', 'high chromatic hypergraphs', 'Turan systems', 'Turan numbers hypergraph', 'chromatic hypergraph vertices', 'hypergraph fewest edges', 'Erdos matching', 'hypergraph chromatic Turan', 'Steiner hypergraph colouring', 'Erdos Hajnal hypergraph', 'property B hypergraph', 'hypergraph coloring edges', 'hypergraph colouring minimum', 'K5 4 Turan density', 'covering design Turan', 'chromatic matching number hypergraph', 'erdos matching colouring', 'hypergraph least vertices chromatic', and eight earlier queries; code search for 832 in dotcsv/ErdosProblems; list of the repositories of tokengr1nder.
  * plby/lean-proofs, firesh/erdos832-lean, lefttosolve2/open-math-agents: Alon's answer for r = 4 and arbitrarily large k. oneski/left-to-solve-dossiers and ryantuck/erdos-ai: comments, no new result.
* plasma-ai wiki, page E0832 and its claim page: only Alon's theorem.
* ops/mm.py 832: one counted partial result (7ftkv1). ops/ztitle.py 832: nothing.
* DataCite (ops/prior.py, ops/dcs.py), about 18 queries on hypergraph colouring, Turán numbers and the matching conjecture: nothing on this question. OpenAlex did not answer (HTTP 429).
* Five web searches: nothing on the number of vertices.
* Read: Alon 1985; Cherkashin arXiv:1905.02893; introductions of arXiv:1901.09278, 2404.09720, 2406.07443, 2612.27190; the Lean statement in lingium/EMC. In 2612.27190 there is no mention of hypergraph colouring as an application.
* Second round, with surnames in repository names (28 December, after the review): 'alon hypergraph', 'cherkashin', 'hjulskov', 'kupavskii', 'frankl matching', 'pikhurko turan', 'hajnal hypergraph', 'hypergraph chromatic number edges', 'conjecture hypergraph colouring', 'question chromatic hypergraph', 'turan system', 'matching conjecture application'; three more DataCite queries; the index of solved-conjectures and the repository list of lean4human. Nothing on the number of vertices of a counterexample. lean4human has only the statement of the matching conjecture, without a proof. No Zenodo record has the title "832" in our list of records whose title is a number.
* Third round (28 December, after the text was rebuilt): Wu and Qian, Zenodo 25118041 (12 December 2026), found by a DataCite query for "property B" and "sparse" and read in sections 1 and 2: Proposition 4 has Turán families on rk+1 vertices, for the maximum degree. Its reference to Cherkashin and Petrov, arXiv:1808.01482, led to the sentence on p. 1 of that paper that Turán bounds beat the complete hypergraph for every uniformity above 3. Both are now cited. Neither says anything about the least number of vertices.
* Not opened: Abbott and Liu 1980, Herzog and Schönheim 1972, the survey of Raigorodskii and Cherkashin 2020 (the server refused), Sidorenko's survey of 1995, de Caen, Kreher and Wiseman 1988 (we quote it from Keevash's survey), de Vries 1977. An earlier remark on the number of vertices could be there.

## Doubts
* Theorems 1(a) and 3(a) depend on the matching conjecture for all parameters. Its proof is a few days old, is computer-assisted and was not checked by us; the abstract page of version 1 of the paper still says that the check inside Lean's kernel was in progress, the repository says that version 3.0.0 completes it. Theorem 2 needs only the statement for large parameters, for which there are two independent preprints and a Lean proof.
* The two papers of Frankl used in Theorem 4 were not opened; the statements are taken from two later papers.
* We did not prove that the inequality in Theorem 1(a) changes from true to false only once when n grows.
* The proof of Theorem 2 uses o(1) terms for r, K → ∞ and a separate argument for bounded K.
