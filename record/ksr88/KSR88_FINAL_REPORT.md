# KSR-88 — the evidence bottleneck is solved; identity is not

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

Mechanism experiment, exploratory, with a proper 70/30 admission split. No confirmatory PASS is claimed.

## The fix

KSR-87 located the blocker exactly: an order-3 table needs ~m³ cells, the task supplies ~m³/2, so admission
required ~98% coverage — memorisation. KSR-88 changes the **hypothesis class**: over a finite field the composed
operator is a low-degree polynomial, ~35 parameters instead of 125 cells, so the evidence a task already provides
is sufficient.

## Results

| test | result |
|---|---|
| full-observation recovery, Z5 | **13 / 13 exact** (unseen accuracy 1.0) |
| proper 70/30 admission | **8 / 8 admitted**, holdback 1.00, unseen 1.00 |
| cross-task transfer of the recovered polynomial | **0.227** (chance 0.20) |

So: a task that the entire binary apparatus could not touch is now recovered **exactly from the observations it
already has**, with no extra probing. That is the first PASS on the bottleneck that has blocked this line since
KSR-87.

## But it does not transfer

The polynomial encodes the task's coordinate roles together with the operator. Applied to another task from the
same generation it scores at chance. The system has invented a *model of a task*, not a *reusable operator*.

## Verdicts

| # | objective | verdict |
|---|---|---|
| 1 | compact recovery from bounded evidence | **PASS** |
| 2 | solves the residual class within a task | **PASS** |
| 3 | reusable operator across tasks | **FAIL** |
| 4 | recursive generational gain | **FAIL** |
| 5 | external validation | **PENDING** |

## The remaining problem, stated exactly

**Identity, not representation.** The next mechanism must recover the operator that is *shared* across tasks —
factorising each polynomial into the common operator and the per-task argument map — instead of fitting one
model per task. That is a concrete, testable target for KSR-89.
