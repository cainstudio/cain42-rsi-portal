# KSR-83 — failures, nulls and negative results

First-class evidence, kept with the same prominence as the positives.

1. **G0a v1 (completion × pooling, 8 procedures): FAIL.** LOSO headroom −0.0031; hindsight ceiling +0.027.
2. **G0a v2 (completion × probe allocation, 16 procedures): FAIL.** LOSO headroom
   +0.0069; hindsight ceiling
   +0.0174.
3. **Second-order meta-improvement: BLOCKED, not PASS.** H3/H4 preregistered as blocked before the confirmatory.
   Running them would have produced 0.000 by construction, which is not evidence.
4. **Probe allocation is not a plateau-breaker.** It was the anti-plateau hypothesis; it improved nothing
   measurable (probe effect table in `KSR83_META_IMPROVEMENT.json`).
5. **Transfer ceiling is low, and mostly flat across arms.** S3 far transfer
   0.544 for FULL; the transfer signal is
   weak and near the floor, so H6 is reported but is not a strong generalisation claim.
6. **Host load.** Runtime inflated by external load (load average > 40 during the run). No result depends on it.
