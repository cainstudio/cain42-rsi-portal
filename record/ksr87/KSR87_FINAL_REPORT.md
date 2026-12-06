# KSR-87 — the arity boundary

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

Exploratory diagnostic, not a preregistered confirmatory. No PASS is claimed.

## The exact question

KSR-86 showed basis scaling saturates. KSR-87 asks: does the residual class factor through an operator of
higher arity, and can one be learned without memorising the task?

## Result 1 — the capability exists

| operator arity | residual tasks expressible |
|---|---|
| 2-ary (any pair of coordinates) | **0 / 31** |
| 3-ary | **31 / 31** |

So the tasks are order-3, not order-2. The binary basis is structurally incapable of them.

## Result 2 — it cannot be learned from bounded evidence

| extra probes | mean full-carrier accuracy | table coverage | admitted (≥0.9) |
|---|---|---|---|
| 0 | 0.596 | 0.496 | 0/12 |
| 20 | 0.719 | 0.656 | 0/12 |
| 40 | 0.858 | 0.816 | 0/12 |
| 60 | 0.981 | 0.976 | 12/12 |
| 80 | 1.000 | 1.000 | 12/12 |
| 120 | 1.000 | 1.000 | 12/12 |

Admission needs ≥0.9. At 40 probes the system reaches 0.86 and admits nothing. At 60 probes it passes — but only
by covering ~98% of the table, and at 80 probes coverage is 100%. That is memorisation of the task's carrier, which
the design explicitly does not count as invention.

## Verdict

- capability in principle: **PASS**
- learnable from bounded evidence: **FAIL**
- non-degenerate invention: **FAIL**
- reusable higher-arity operator: **PENDING**
- end-to-end recursive gain: **FAIL**

## What this means

The recursive bottleneck is no longer vague. It is the **evidence-to-hypothesis ratio**: a 3-ary operator needs
~m³ observations, and the task provides ~m³/2 at 50% observation. The only non-memorising way out is to invent the
*composed argument* (the missing binary operator) so that fewer parameters are needed. That is the open problem.
