# CAIN-42 · RSI Live Evidence Portal

## Current technical status — January 1, 2027

CAIN-42 is an AGI research and development platform by FIRME AI CORPORATION.
**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · Sustained second-order RSI: NOT ESTABLISHED.**

The portal visualizes pinned evidence; generated charts are not fresh experiments or external replication.

Grokbot's owner-commissioned Scan 23 passed 7/7 on December 30, 2026, on the public-evidence scope only. It is not a security or release certification or scientific replication. Private engines were not tested. Class E independent scientific replication remains open; the signed external KSR-81R frozen-engine rerun is Class D.

Directive 004 reached **Level 3 witness-observed completion** for one harmless MCPGate operation using scoped permits, authenticated witness communication, signed receipts and offline verification. The witness and evaluator shared one administrator. Directive 005 added local checkpoint, trust revision, revocation and replay checks. Neither established independent administration, cross-host trust, Level 4, or a customer production deployment. Compromised-executor and out-of-band execution risks remain unresolved.

[Dated evidence, benchmark conditions, limitations and reproduction commands](https://github.com/cainstudio/cain-42-public-evidence/blob/488458870c2714f6744527b417150028716df292/evidence/2027-01-01-research-and-engineering.md).

**CAIN-42 passed its Scan 23 audit: 7 of 7 items PASS.** In [Scan 23](https://github.com/cainstudio/cain-42-public-evidence#external-ai-audit-scan-23-30-december-2026) on December 30, 2026, Grokbot, an external AI auditor commissioned by us, tested CAIN-42's public evidence at 15 locked commits. Overall verdict: **PASS**, for the public-evidence scope. 386 of 386 open-core tests passed, 73 evidence packages were verified with none refused, the published studies reproduced, and nothing changed during the audit. In Scan 17 the auditor's own run with fresh seeds had confirmed the five-generation result: handing on what was learned helps, in one made-up world. Recursive self-improvement is not shown, and the engine, approval gate and firewall are private, so they were not tested. Library security and the overall release are not certified. Earlier certificates apply only to the releases audited at the time. RSI: experimental. AGI: not established. **Signed verifications: 3** (Amanda, paid review; Darla Brown, [signed engine run](https://zenodo.org/records/25246277), run output not public; Grokbot, commissioned AI audit). These checks were paid, commissioned or self-declared as unaffiliated, so none of them counts as an independent scientific replication (Class E): that is open; the auditor counts 0. On record is one external reproduction (Class D): KSR-81R, signed by Darla Brown on December 15, 2026, 14 of 14 primary results, independence self-declared. This is an AI-assisted review, **not** an independent scientific replication. A commissioned paid reviewer ([Amanda](https://github.com/cainstudio/cain-42-external-review-ledger)) has published checks; these are paid, not independent. Second-order improvement: **NOT ESTABLISHED**.

Interactive, dependency-free evidence portal for CAIN-42's recursive self-improvement research.
Every number on the page is generated from the sealed KSR-83 record; nothing is typed by hand.

**Status: AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

<!-- RSIX-IMPROVER-2026-12-25:BEGIN -->
## RSI-X: first test of an improver that changes its own search, 25 December 2026

**Exploratory. Second-order improvement: not shown.** New search methods were proposed, approved, examined on 180 new tasks, adopted and passed on. In one complete governed run, 2 better improvers were adopted and 3 candidates refused.

| Exploratory result, synthetic tasks | Gain in solver quality, 95% interval |
|---|---|
| **Same compute, tasks seen in learning** | **+0.0186** [+0.0139, +0.0233], better in 5 of 5 separate lineages |
| **Same compute, kinds of task never seen** | **+0.0146** [+0.0104, +0.0187], better in 5 of 5 |
| Each improver finds the next one, 6 generations | **Not confirmed.** First run: +0.0040 [+0.0001, +0.0080] over a fixed improver. Larger repeat with 16 new lineages: +0.0018 [-0.0008, +0.0044] |

**Limits.** These are first signs, not proof. The original improver with double the compute still scores higher, and learned improvers were not clearly better than blind search at finding new improvers. CAIN ran everything itself on one machine; approvals were not independent, and the Grokbot certificates do not cover this work. AGI: NOT ESTABLISHED. RSI: EXPERIMENTAL.

Results and limits · All evidence · Every number · Pull request with CI
<!-- RSIX-IMPROVER-2026-12-25:END -->

## Check the sealed records
    python3 -I record/verify_all.py

Use this one, not only the verifiers inside the records: those trust the hash list next to them, so a changed file with a rewritten list passes. We found this ourselves on 28 December 2026. **KSR-87** now has its complete record; the older one next to it holds 4 of 16 planned seeds and is marked INCOMPLETE ([what happened](record/ksr87-scan15/KSR87_FORENSIC_REPORT.md)).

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

Licence: [Apache License 2.0](LICENSE).

## CAIN-42 RSI Research Program

FIRME AI Corporation studies governed search improvement, composition, resource use and generalization in CAIN-42. Read the [public RSI index](https://github.com/cainstudio/cain42-rsi), [D016–D021 evidence](https://github.com/cainstudio/cain-42-public-evidence/tree/main/research/d016-d021), [benchmark specification](https://github.com/cainstudio/cain42-synth-playground/blob/main/D016-D021-BENCHMARKS.md), and [2027 roadmap](https://github.com/cainstudio/cain-42-public-evidence/blob/main/research/d016-d021/RSI_RESEARCH_ROADMAP_2027.md). AGI is not established; RSI is experimental. These studies did not establish second-order RSI, matched-budget superiority, or fresh-family generalization. For related governance work, see [ClawX](https://github.com/cainstudio/clawx) and [PROOFLOOP](https://github.com/cainstudio/cain-42-proofloop).
