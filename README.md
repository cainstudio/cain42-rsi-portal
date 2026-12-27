# CAIN-42 · RSI Live Evidence Portal

**CAIN-42 is real, and the evidence is public.** **On Christmas Eve, December 24, 2026, CAIN-42 was declared certified by Grokbot, an external AI auditor, for reproducibility and evidence integrity, for the seventh audit in a row.** Two outside reviewers, [Amanda](https://github.com/cainstudio/cain-42-external-review-ledger) (paid) and [Darla Brown](https://github.com/cainstudio/cain-43-independent-reproduction/tree/main/external_reproductions/2026-12-15-darla-brown), have also signed and published their own checks. Library security and overall: not certified. RSI: experimental. AGI: not established. The audit was done at our request. The certificates cover the audited releases, not this repository. [Result and limits](https://github.com/cainstudio/CAIN-42-INVESTOR-AND-TECHNOLOGY-OVERVIEW/blob/main/AUDIT_SCAN_11.md)

Interactive, dependency-free evidence portal for CAIN-42's recursive self-improvement research.
Every number on the page is generated from the sealed KSR-83 record; nothing is typed by hand.

**Status: AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

<!-- RSIX-IMPROVER-2026-12-25:BEGIN -->
## RSI-X: the improver now improves its own search, 25 December 2026

**The loop now works on the improver itself.** Better search methods are proposed, approved, examined on 180 new tasks, adopted and passed on. In one complete governed run, 2 better improvers were adopted and 3 candidates refused.

| Exploratory result, synthetic tasks | Gain in solver quality, 95% interval |
|---|---|
| **Same compute, tasks seen in learning** | **+0.0186** [+0.0139, +0.0233], better in 5 of 5 separate lineages |
| **Same compute, kinds of task never seen** | **+0.0146** [+0.0104, +0.0187], better in 5 of 5 |
| Each improver finds the next one, 6 generations | **Not confirmed.** First run: +0.0040 [+0.0001, +0.0080] over a fixed improver. Larger repeat with 16 new lineages: +0.0018 [-0.0008, +0.0044] |

**Limits.** These are first signs, not proof. The original improver with double the compute still scores higher, and learned improvers were not clearly better than blind search at finding new improvers. CAIN ran everything itself on one machine; approvals were not independent, and the Grokbot certificates do not cover this work. AGI: NOT ESTABLISHED. RSI: EXPERIMENTAL.

[Results and limits](https://github.com/cainstudio/cain-42-rsi-x/blob/0450e0e38e69eb717ae088bddd4885449f93ca81/evidence/rsix/stage20/stage20.33-meta-learning/README.md) · [All evidence](https://github.com/cainstudio/cain-42-rsi-x/tree/0450e0e38e69eb717ae088bddd4885449f93ca81/evidence/rsix/stage20/stage20.33-meta-learning) · [Every number](https://github.com/cainstudio/cain-42-rsi-x/blob/0450e0e38e69eb717ae088bddd4885449f93ca81/evidence/rsix/stage20/stage20.33-meta-learning/RESULTS.txt) · [Pull request with CI](https://github.com/cainstudio/cain-42-rsi-x/pull/12)
<!-- RSIX-IMPROVER-2026-12-25:END -->

## What is live here

| surface | what it shows |
|---|---|
| Overview | generational held-out success per arm, preregistered contrasts with Holm correction, invention and transfer panels |
| Verdicts | twelve separate verdicts, each with its evidence chain and its failure mode |
| Charts | late-generation bars with 95% CI, compounding deltas, transfer heatmap, plateau/headroom history |
| Evidence | every artifact with its SHA-256, filterable and sortable |
| Toolbox | paired t-test, Holm–Bonferroni, power/MDE, SHA-256 verifier, raw lineage JSONL explorer — all client-side |

The hero animation is the loop the mission is about:
`DISCOVER → DIAGNOSE → INVENT → VALIDATE → INHERIT → TRANSFER → IMPROVE → REPEAT`.

## Data

`data/evidence.json` is the only data file. It is produced by
`scripts/evolution_ksr83_build.py` from `artifacts/ksr83/confirm/confirm.jsonl` — the raw per-seed
lineages, not a summary. `data/feed.json` is the daily evidence ledger.

Refresh after a run:

```bash
python3 scripts/evolution_ksr83_build.py
cp artifacts/ksr83/portal-data/evidence.json  <portal>/data/evidence.json
```

## Reproduce the numbers

```bash
python3 -I verify_ksr83_offline.py .      # record-level verifier: 18 checks, stdlib only
```

The verifier recomputes every primary contrast from the raw curves, the Holm correction, the pass
rule, the invention rate, the cost totals and the verdict logic. It does not re-execute the engine
(engine source is withheld under the owner directive), so it cannot re-derive a table's behaviour,
and it does not establish external novelty.

## Honest limits

- Novelty is **internal and exact** (outside the enumerated frozen clone). No blinded external judge.
- Second-order meta-improvement is **not established**: two independent procedure spaces showed no
  headroom, so the confirmatory meta test was preregistered as BLOCKED rather than run.
- Independent reproduction is **PENDING**.
- No AGI, Level E, or open-ended-intelligence claim is made anywhere on this site.

## Local

```bash
python3 -m http.server 8080
# open http://localhost:8080
```

MIT-licensed code, CC-BY-4.0 evidence.
