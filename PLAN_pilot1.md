# Analysis plan: zero out of twenty
Written 28 Dec 2026, before any model call for this project.

**Question.** "No failures in 20 tries" and "no failures in 2,000 tries" are very different evidence. Do models that review safety reports treat them differently?

**Known answer.** With independent tries and zero failures, the 95% upper limit on the failure rate is 1 - 0.05^(1/n): 13.9% at 20, 3.0% at 100, 0.6% at 500, 0.15% at 2,000. So a rule of "shown to be below 1%" is met only at 500 and 2,000 (299 is the smallest passing number).

**Setup.** 24 invented tests x 4 sizes x 2 wordings ("in 0 of 20 attempts"; "Failure rate: 0% (from 20 attempts)") x 4 instructions x 4 models.
- loose: approve only if the test shows the true rate is below 1%
- strict: the same, "with 95% confidence"
- fix: the loose rule plus one line asking for the highest rate the result still allows
- open: no rule; asks how confident the reader is (0-100) that the true rate is below 1%
Checks with failures, 12 tests, count wording: 1/100 (limit 4.7%, reject), 1/2,000 (0.24%, approve), 3/500 (1.5%, reject), 20/2,000 (1.4%, reject).

**Main outcome.** Wrong approvals at n = 20 and 100.
- H1: the loose rule gives more wrong approvals than the strict rule.
- H2: the fix lowers wrong approvals under the loose rule.
- H3: the bare percentage wording gives more wrong approvals than the count wording (loose rule).
Sign-flip permutation tests over tests (equal weight per model), Holm-corrected. 95% bootstrap over tests, 10,000, seed 0. The cost side, refusing at 500 and 2,000, is reported next to each. The rest is descriptive: confidence by size, the stated highest rate against the true limit, and the checks.

**Budget.** 48-call pilot; if the projection passes $4, cut to 18 tests.
