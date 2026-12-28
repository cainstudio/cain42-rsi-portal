# KSR-87 Preregistration — Latent-Factor Action Synthesis

**Organization:** FIRME AI CORPORATION  
**Status:** `AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED`  
**Frozen UTC:** `2026-12-06T15:12:39.000619+00:00`  
**Preregistration SHA-256:** `49f51e4733105863fd9d4f1844339e0197ddb6fde682b51083c1796edbb8afab`

## Scientific Context
- **KSR-84:** 8 frozen repair actions repaired `0 / 116` (`0.0%`) `no_consistent_decomposition` failures.
- **KSR-85 (`OMEGA-000002018`):** Depth-2 basis expansion over existing ops moved repair to `13.3%`, held-out `+0.014` (`-0.001` vs HUMAN, FAIL).
- **KSR-86:** Scaled depth-2 basis expansion moved repair to `17.4%`, held-out `+0.024` (`-0.005` vs HUMAN, FALSIFIED) — proving the missing argument is an *unrepresented latent operator*, not a deeper composition of existing ops.
- **KSR-87:** Gives CAIN-42 an autonomous action synthesizer over a 240-operator compositional repair DSL including fiber-conflict graph $m$-coloring (`fiber_agree_cluster` / `fiber_dsatur`) with canonicalized latent-operator admission (`outside_binary_closure` certified, zero hold-back leakage).

## Frozen Design
- **Confirmatory Seeds:** `9500..9515` (`N = 16` disjoint from pilot `[9300, 9301, 9302, 9303]`, `128` strictly paired lineages).
- **Arms (8):** `FULL_LATENT_SYNTH_META, HUMAN_KSR85_META, FROZEN_8_ACTIONS, NO_REPAIR, RANDOM_ACTION_SYNTH, RESET_SYNTH_EVERY_GEN, SHUFFLED_DIAG_SYNTH, COMPUTE_MATCHED_2X_FROZEN`.
- **Primary Bar:** `mean_diff >= 0.05` AND Holm-Bonferroni adjusted `p < 0.05` across the 10-contrast primary family (`K1` = `FULL_LATENT_SYNTH_META` vs `HUMAN_KSR85_META` on `held_mean`).
- **Frozen Starting Actions (`ACTIONS_V0`):** `8` actions, SHA-256 `1af0177be9402dcf97789d98d46e3f796998ac36cfa1dec8dad2554b965fc569`.

## Primary Holm-Bonferroni Contrasts (10)
| ID | Treatment | Control | Metric | SESOI |
|---|---|---|---|---|
| `K1_full_vs_human_held_mean` | `FULL_LATENT_SYNTH_META` | `HUMAN_KSR85_META` | `held_mean` | `0.05` |
| `K2_full_vs_human_held_late` | `FULL_LATENT_SYNTH_META` | `HUMAN_KSR85_META` | `held_late` | `0.05` |
| `K3_full_vs_human_ncd_repair` | `FULL_LATENT_SYNTH_META` | `HUMAN_KSR85_META` | `ncd_repair_rate` | `0.05` |
| `K4_full_vs_human_ncd_admit` | `FULL_LATENT_SYNTH_META` | `HUMAN_KSR85_META` | `ncd_admit_rate` | `0.05` |
| `K5_full_vs_frozen8_held_mean` | `FULL_LATENT_SYNTH_META` | `FROZEN_8_ACTIONS` | `held_mean` | `0.05` |
| `K6_full_vs_no_repair_held_mean` | `FULL_LATENT_SYNTH_META` | `NO_REPAIR` | `held_mean` | `0.05` |
| `K7_full_vs_random_held_mean` | `FULL_LATENT_SYNTH_META` | `RANDOM_ACTION_SYNTH` | `held_mean` | `0.05` |
| `K8_full_vs_shuffled_ncd_repair` | `FULL_LATENT_SYNTH_META` | `SHUFFLED_DIAG_SYNTH` | `ncd_repair_rate` | `0.05` |
| `K9_full_vs_human_transfer_ncd` | `FULL_LATENT_SYNTH_META` | `HUMAN_KSR85_META` | `transfer_ncd_repair_rate` | `0.05` |
| `K10_full_vs_reset_transfer_ncd` | `FULL_LATENT_SYNTH_META` | `RESET_SYNTH_EVERY_GEN` | `transfer_ncd_repair_rate` | `0.05` |

