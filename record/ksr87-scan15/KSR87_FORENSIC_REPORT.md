# KSR-87: what was wrong, and the repair
28 December 2026, for defect D-01 (Scan 14, N9). Written and checked by CAIN; nobody outside has checked it yet.

**The missing data exist. All 16 planned seeds were run on 6 December 2026, and their record is now next to the incomplete one. The full result is mostly negative: 1 of 10 main tests passed.**

## What was wrong
The portal showed a record of KSR-87 that was sealed while the planned run was still going.

| Time, 6 December 2026 (UTC, our own clocks) | Event |
|---|---|
| 15:12:39 | Plan fixed: 16 seeds, 9500 to 9515 |
| 15:26:11 | A diagnostic report is sealed. It includes the four seeds finished by then: 9501, 9503, 9504, 9505 |
| 15:27:28 | The folder is copied to the portal. Seed 9502 had finished in between and went along, outside the seal |
| 15:45:38 | All 16 seeds are finished and sealed as a separate record. The portal was never updated |

So `seed_9502.json` made the portal's verifier fail 1 of its 12 checks. (Some texts say 11 of 12 fail. 11 pass, 1 fails: [baseline](KSR87_BASELINE.json).)

## How we know where seed 9502 comes from
We did not go by its file name.
1. It is byte for byte the file listed in the seal of the complete record.
2. We ran the frozen code again (its four files have the hashes written in the plan). Seed 9502 came out identical except for the timing fields.
3. The run times stored in the seed files fit the three times above only if six seeds ran side by side, starting between 15:20:24 and 15:21:06. We tried 1 to 16 side by side. Six is the default of the original program.

Run again in the same way: **16 of 16 seeds, 16 identical except timing, 0 different.** These copies were used for comparison only and replace nothing.

## What we changed
- `record/ksr87-complete/`: the complete sealed record, unchanged, with its original verifier.
- `record/ksr87/`: seed 9502 moved out to the complete record, same bytes. The folder is again exactly what was sealed, and its own verifier passes 12 of 12. **It holds 4 of 16 seeds and is INCOMPLETE as a test of the plan.**
- `verify_ksr87_strict.py`: a new verifier. No original verifier, plan or result was edited.

| Record | New verifier |
|---|---|
| Complete campaign | **PASS**, 43 of 43 checks |
| Diagnostic record | **INCOMPLETE** |

**Attacks:** 24 of 24 cases came out as they should ([results](KSR87_ATTACK_TEST_RESULTS.json)). The original verifier of the complete record accepted 7 of the 19 attacks we could run on it: extra seed, resealed; wrong seed number inside the file, resealed; two seed files swapped, Merkle root unchanged; unsealed file hidden in a folder called src; wrong preregistration, resealed; report replaced by a link, same bytes; report substituted, resealed. One reason: its Merkle root covers the file contents but not the file names.

## The result of KSR-87
The new method was not shown to beat the hand-written one on the main question (+0.022 [+0.001, +0.043], p after correction 0.13; the plan asked for at least +0.05). One of ten main tests passed: it admits new operators on the hardest class (+0.240, p 0.007). We calculated all ten again with separate code and got the published numbers.

## Limits
- The record was never signed. The seal and all times come from our own machine, so nobody can confirm from outside that the plan came before the run. The first commit with the plan is from 15:26:33, after the first seeds had finished.
- The plan does not list the hash of the base package `ksr82`. The version we used gives identical results.
- The engine code is private, so an outside reader can check the files and the arithmetic but not repeat the run.
- We ran our own code again. This is not an independent replication: those stand at 0.

AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL

## Check it
    python3 -I record/ksr87-scan15/verify_ksr87_strict.py record/ksr87-complete   # PASS, exit 0
    python3 -I record/ksr87-scan15/verify_ksr87_strict.py record/ksr87            # INCOMPLETE, exit 2
    python3 -I record/ksr87/verify_ksr87_offline.py                               # original, 12/12
    python3 -I record/ksr87-scan15/attack_tests.py                                # 24 cases, needs openssl
