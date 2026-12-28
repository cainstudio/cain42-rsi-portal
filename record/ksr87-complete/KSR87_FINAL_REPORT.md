# KSR-87 — Latent-Factor Action Synthesis

**Organization:** FIRME AI CORPORATION (Vincent Noriega and his two co-founders)  
**Status:** `AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED`  
**Qualifier:** Superorganism capability not supported by E155 (sealed, preregistered); E356 supports only governed collective correctness under Byzantine error.  
**Overall:** `NULL_OR_FAIL` · **Primary Holm Contrasts:** `1/10 PASS` · **External novelty:** `PENDING` · **External reproduction:** `PENDING`

## 1. Scientific Progression (KSR-84 → KSR-85 → KSR-86 → KSR-87)

| Mission | Mechanism Tested | Hard-Class Repair (`no_consistent_decomposition`) | Held-Out vs Baseline / HUMAN | Outcome |
|---|---|---:|---:|---|
| KSR-84 | Rich observability over 8 frozen actions | `0.0%` (`0/116`) | `-0.006` (ORACLE vs NO_REPAIR) | Action-space bottleneck exposed |
| KSR-85 (`OMEGA-000002018`) | Depth-2 composition of existing ops | `13.3%` | `+0.014` vs NO_SYNTH (`-0.001` vs HUMAN) | PARTIAL (below SESOI) |
| KSR-86 | Scaled depth-2 basis (2× terms, 2.5× pairs) | `17.4%` | `+0.024` vs NO_SYNTH (`-0.005` vs HUMAN) | FALSIFIED scaling hypothesis |
| **KSR-87 (this work)** | **Autonomous latent-factor action synthesis (`fiber_agree_cluster` + canonical latent admission)** | **`10.4%` exact / `24.0%` certified admit** | **`+0.022` vs HUMAN (`+0.029` late)** | **`NULL_OR_FAIL` (1/10 Holm PASS)** |

## 2. Primary Holm-Bonferroni Contrasts (`N = 16` disjoint paired seeds, `128` lineages)

| Contrast | FULL | Control | Diff | 95% CI | p | Holm p | Gate |
|---|---:|---:|---:|---|---:|---:|---|
| `K1_full_vs_human_held_mean` | `0.538` | `0.516` | `+0.022` | `[+0.001, +0.043]` | `4.34e-02` | `1.30e-01` | **NULL_OR_FAIL** |
| `K2_full_vs_human_held_late` | `0.462` | `0.434` | `+0.029` | `[-0.003, +0.060]` | `7.06e-02` | `1.41e-01` | **NULL_OR_FAIL** |
| `K3_full_vs_human_ncd_repair` | `0.104` | `0.000` | `+0.104` | `[+0.010, +0.197]` | `3.16e-02` | `1.27e-01` | **NULL_OR_FAIL** |
| `K4_full_vs_human_ncd_admit` | `0.240` | `0.000` | `+0.240` | `[+0.119, +0.361]` | `7.23e-04` | `7.23e-03` | **PASS** |
| `K5_full_vs_frozen8_held_mean` | `0.538` | `0.499` | `+0.039` | `[+0.012, +0.065]` | `7.30e-03` | `5.11e-02` | **NULL_OR_FAIL** |
| `K6_full_vs_no_repair_held_mean` | `0.538` | `0.494` | `+0.044` | `[+0.018, +0.071]` | `3.03e-03` | `2.73e-02` | **DIRECTIONAL_BELOW_SESOI** |
| `K7_full_vs_random_held_mean` | `0.538` | `0.508` | `+0.030` | `[+0.012, +0.048]` | `3.06e-03` | `2.73e-02` | **DIRECTIONAL_BELOW_SESOI** |
| `K8_full_vs_shuffled_ncd_repair` | `0.104` | `0.089` | `+0.015` | `[-0.087, +0.117]` | `7.57e-01` | `7.57e-01` | **NULL_OR_FAIL** |
| `K9_full_vs_human_transfer_ncd` | `0.285` | `0.000` | `+0.285` | `[+0.075, +0.495]` | `1.11e-02` | `6.63e-02` | **NULL_OR_FAIL** |
| `K10_full_vs_reset_transfer_ncd` | `0.285` | `0.000` | `+0.285` | `[+0.075, +0.495]` | `1.11e-02` | `6.63e-02` | **NULL_OR_FAIL** |

## 3. Secondary & Exploratory Contrasts (Reported Transparently — No Suppression)

| Contrast | FULL | Control | Diff | 95% CI | p | Gate |
|---|---:|---:|---:|---|---:|---|
| `S1_full_vs_compute2x_held_mean` | `0.538` | `0.512` | `+0.026` | `[-0.001, +0.053]` | `6.11e-02` | `EXPLORATORY_NULL` |
| `S2_full_vs_compute2x_held_late` | `0.462` | `0.418` | `+0.044` | `[+0.007, +0.082]` | `2.39e-02` | `EXPLORATORY_NULL` |
| `S3_full_vs_compute2x_ncd_repair` | `0.104` | `0.000` | `+0.104` | `[+0.010, +0.197]` | `3.16e-02` | `EXPLORATORY_POS` |
| `S4_full_vs_shuffled_held_mean` | `0.538` | `0.516` | `+0.022` | `[+0.001, +0.043]` | `4.39e-02` | `EXPLORATORY_NULL` |
| `S5_full_vs_reset_held_late` | `0.462` | `0.467` | `-0.005` | `[-0.029, +0.018]` | `6.43e-01` | `EXPLORATORY_NULL` |
| `S6_full_vs_human_transfer_mean` | `0.681` | `0.671` | `+0.010` | `[-0.022, +0.042]` | `4.97e-01` | `EXPLORATORY_NULL` |
| `S7_full_vs_frozen8_transfer_mean` | `0.681` | `0.613` | `+0.068` | `[+0.005, +0.131]` | `3.69e-02` | `EXPLORATORY_POS` |

## 4. Per-Arm Summary Across All 8 Paired Arms

| Arm | Held Mean | Held Late (g3-4) | NCD Admit | NCD Exact | Transfer Mean | Transfer NCD | Latent Ops | Cost/Solved |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `FULL_LATENT_SYNTH_META` | `0.538` | `0.462` | `0.240` | `0.104` | `0.681` | `0.285` | `50` | `20389771` |
| `HUMAN_KSR85_META` | `0.516` | `0.434` | `0.000` | `0.000` | `0.671` | `0.000` | `0` | `18295859` |
| `FROZEN_8_ACTIONS` | `0.499` | `0.408` | `0.000` | `0.000` | `0.613` | `0.000` | `0` | `14719645` |
| `NO_REPAIR` | `0.494` | `0.402` | `0.000` | `0.000` | `0.587` | `0.000` | `0` | `10919566` |
| `RANDOM_ACTION_SYNTH` | `0.508` | `0.418` | `0.112` | `0.041` | `0.611` | `0.068` | `32` | `18306733` |
| `RESET_SYNTH_EVERY_GEN` | `0.538` | `0.467` | `0.169` | `0.082` | `0.671` | `0.000` | `24` | `19028643` |
| `SHUFFLED_DIAG_SYNTH` | `0.516` | `0.443` | `0.167` | `0.089` | `0.643` | `0.208` | `65` | `20188398` |
| `COMPUTE_MATCHED_2X_FROZEN` | `0.512` | `0.418` | `0.000` | `0.000` | `0.630` | `0.000` | `0` | `17407626` |

## 5. Mechanical 13-Objective Verdicts

| # | Objective | Verdict |
|---:|---|---|
| 1 | Autonomous primitive invention | **PASS** |
| 2 | Genuine new capability | **PARTIAL** |
| 3 | Failure-directed discovery | **FAIL** |
| 4 | Diagnostic observability | **FAIL** |
| 5 | Research efficiency | **PARTIAL** |
| 6 | Second-order meta-improvement (vs HUMAN) | **FAIL** |
| 7 | Knowledge & operator inheritance | **FAIL** |
| 8 | Cross-domain transfer (Z7, LAT7, S3) | **FAIL** |
| 9 | Generational improvement | **NULL** |
| 10 | Generational compounding survival | **FAIL** |
| 11 | Reliability & determinism | **PASS** |
| 12 | Independent novelty validation | **PENDING** |
| 13 | Independent reproduction | **PENDING** |

## 6. Cost & Model-Assisted Check
- **API Spend:** `$0.001236` / `$5.00` ceiling (`1` selective pilot check call; `$0.00` during confirmatory).
- **Anthropic Pilot Check:** `claude-haiku-4-5` proposed `depth2_expand` (the KSR-85 trap), scoring `0/20` (`0.0%`) on disjoint pilot `no_consistent_decomposition` tasks, whereas CAIN-42's executable synthesizer rejected it and admitted `fiber_agree_cluster` (`admit_latent=True`).
- **Compute:** `1.254` CPU-hours (`840.9s` wall). Cost ratio vs `HUMAN_KSR85_META`: `1.182×` raw units, `1.114×` per solved task.

