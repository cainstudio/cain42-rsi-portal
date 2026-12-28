# KSR-87 Failures, Nulls, and Residual Blockers

**Status:** `AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED`

## Non-Passing / Null Contrasts
- **`K1_full_vs_human_held_mean`** (`NULL_OR_FAIL`): diff `+0.0219`, 95% CI `[+0.0007, +0.0430]`, p=`4.337e-02`, holm=`0.13012406570992716`.
- **`K2_full_vs_human_held_late`** (`NULL_OR_FAIL`): diff `+0.0286`, 95% CI `[-0.0027, +0.0600]`, p=`7.056e-02`, holm=`0.14112691390080767`.
- **`K3_full_vs_human_ncd_repair`** (`NULL_OR_FAIL`): diff `+0.1036`, 95% CI `[+0.0104, +0.1968]`, p=`3.164e-02`, holm=`0.12655390382210313`.
- **`K5_full_vs_frozen8_held_mean`** (`NULL_OR_FAIL`): diff `+0.0385`, 95% CI `[+0.0121, +0.0650]`, p=`7.297e-03`, holm=`0.05108132374385433`.
- **`K6_full_vs_no_repair_held_mean`** (`DIRECTIONAL_BELOW_SESOI`): diff `+0.0443`, 95% CI `[+0.0175, +0.0710]`, p=`3.028e-03`, holm=`0.02725474630406808`.
- **`K7_full_vs_random_held_mean`** (`DIRECTIONAL_BELOW_SESOI`): diff `+0.0302`, 95% CI `[+0.0119, +0.0485]`, p=`3.060e-03`, holm=`0.02725474630406808`.
- **`K8_full_vs_shuffled_ncd_repair`** (`NULL_OR_FAIL`): diff `+0.0150`, 95% CI `[-0.0866, +0.1166]`, p=`7.568e-01`, holm=`0.7568301607034076`.
- **`K9_full_vs_human_transfer_ncd`** (`NULL_OR_FAIL`): diff `+0.2854`, 95% CI `[+0.0755, +0.4954]`, p=`1.105e-02`, holm=`0.06630909196642565`.
- **`K10_full_vs_reset_transfer_ncd`** (`NULL_OR_FAIL`): diff `+0.2854`, 95% CI `[+0.0755, +0.4954]`, p=`1.105e-02`, holm=`0.06630909196642565`.
- **`S1_full_vs_compute2x_held_mean`** (`EXPLORATORY_NULL`): diff `+0.0260`, 95% CI `[-0.0014, +0.0535]`, p=`6.108e-02`, holm=`None`.
- **`S2_full_vs_compute2x_held_late`** (`EXPLORATORY_NULL`): diff `+0.0443`, 95% CI `[+0.0067, +0.0818]`, p=`2.393e-02`, holm=`None`.
- **`S4_full_vs_shuffled_held_mean`** (`EXPLORATORY_NULL`): diff `+0.0219`, 95% CI `[+0.0007, +0.0431]`, p=`4.391e-02`, holm=`None`.
- **`S5_full_vs_reset_held_late`** (`EXPLORATORY_NULL`): diff `-0.0052`, 95% CI `[-0.0287, +0.0183]`, p=`6.429e-01`, holm=`None`.
- **`S6_full_vs_human_transfer_mean`** (`EXPLORATORY_NULL`): diff `+0.0104`, 95% CI `[-0.0215, +0.0423]`, p=`4.973e-01`, holm=`None`.

## Structural Residual Blockers
1. **Discovery Tax (`MIN_V0_FAILS_FOR_SYNTH = 2`):** Because `FULL_LATENT_SYNTH_META` intentionally requires 2 distinct `ACTIONS_V0` failures before triggering synthesis (proving failure-class exhaustion rather than hardcoding `no_consistent_decomposition`), the first 2 hard-class failures per lineage are not repaired.
2. **Larger Prime Rings (`Z5`, `Z7`):** Fiber-conflict coloring achieves its highest exact full-carrier recovery on `GF2`, `LAT5`, `LAT7`, and `S3`; on dense prime rings `Z5`/`Z7` (`m^2 = 25..49` pair vertices), partial observation (`50%` of carrier) leaves residual coloring ambiguity on some tasks.
3. **Model-Assisted Proposal Failure:** In the `$0.001236` selective Anthropic check, `claude-haiku-4-5` proposed `depth2_expand` (scoring `0/20` on pilot `no_consistent_decomposition` tasks), confirming that ungrounded LLM hypotheses fail without executable validation.
4. **External Validation Remains PENDING:** Neither external novelty review nor third-party reproduction has been performed yet.
