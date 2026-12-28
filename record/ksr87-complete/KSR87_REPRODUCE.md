# KSR-87 Independent Reproduction Guide

```bash
# 1. Verify existing sealed bundle offline (zero CAIN imports):
python3 -I artifacts/ksr87/verify_ksr87_offline.py artifacts/ksr87

# 2. Re-execute confirmatory seeds from scratch (deterministic SHA-256 RNG):
python3 -m cain.ksr87.run_confirm --workers 6 --seeds 9500..9515
```
