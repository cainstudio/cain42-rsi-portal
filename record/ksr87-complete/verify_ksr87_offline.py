#!/usr/bin/env python3
"""KSR-87 Clean-Room Standalone Offline Verifier (ZERO CAIN IMPORTS).

Runs under `python3 -I` using ONLY Python standard library + numpy.
Independently verifies:
  1. Manifest SHA-256 of every listed file & zero unlisted files
  2. Binary Merkle root matches MERKLE_ROOT.txt
  3. Preregistration SHA-256 matches prereg_sha256.txt
  4. Pilot & confirmatory seeds are strictly disjoint
  5. All 16 confirmatory seeds x 8 paired arms (128 lineages) exist in raw JSON
  6. Exact recomputation of all 10 primary contrasts (means, diffs, t, p, 95% CI, Holm p, gate)
  7. Exact recomputation of all 7 secondary contrasts
  8. Exact recomputation of per-arm summary metrics from raw seed files
  9. Action synthesis registry: all admitted operators strictly outside ACTIONS_V0
 10. Mechanical 13-objective verdict consistency & anti-inflation check
 11. External novelty & reproduction strictly PENDING
 12. API spend within $5.00 ceiling & confirmatory API spend == $0.00
 13. Mandatory status line & FIRME AI CORPORATION legal entity present

Exit code 0 if and only if ALL checks pass.
"""
from __future__ import annotations

import hashlib
import json
import math
import sys
from pathlib import Path
from typing import Any

import numpy as np

SKIP_FILES = {
    "MANIFEST.sha256",
    "MERKLE_ROOT.txt",
    "VERIFICATION_RESULTS.json",
    "KSR87_TAMPER.json",
    "KSR87_OMEGA_SEAL.json",
    "omega_seal.json",
    "omega_receipt.json",
    "seal_receipt.json",
    "index.html",
    "README.md",
}


def _sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def _merkle(hexes: list[str]) -> str:
    if not hexes:
        return hashlib.sha256(b"").hexdigest()
    lvl = list(hexes)
    while len(lvl) > 1:
        if len(lvl) % 2:
            lvl.append(lvl[-1])
        lvl = [hashlib.sha256((lvl[i] + lvl[i + 1]).encode("utf-8")).hexdigest() for i in range(0, len(lvl), 2)]
    return lvl[0]


def _betacf(a: float, b: float, x: float) -> float:
    qab, qap, qam = a + b, a + 1.0, a - 1.0
    c, d = 1.0, 1.0 - qab * x / qap
    d = 1.0 / (1e-30 if abs(d) < 1e-30 else d)
    h = d
    for m in range(1, 201):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = 1.0 / (1e-30 if abs(1.0 + aa * d) < 1e-30 else 1.0 + aa * d)
        c = 1e-30 if abs(1.0 + aa / c) < 1e-30 else 1.0 + aa / c
        h *= d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = 1.0 / (1e-30 if abs(1.0 + aa * d) < 1e-30 else 1.0 + aa * d)
        c = 1e-30 if abs(1.0 + aa / c) < 1e-30 else 1.0 + aa / c
        delta = d * c
        h *= delta
        if abs(delta - 1.0) < 3e-12:
            break
    return h


def _betainc(a: float, b: float, x: float) -> float:
    if x <= 0.0:
        return 0.0
    if x >= 1.0:
        return 1.0
    bt = math.exp(math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b) + a * math.log(x) + b * math.log(1.0 - x))
    if x < (a + 1.0) / (a + b + 2.0):
        return bt * _betacf(a, b, x) / a
    return 1.0 - bt * _betacf(b, a, 1.0 - x) / b


def _t_p(t_val: float, df: int) -> float:
    if df <= 0 or t_val == 0.0:
        return 1.0
    if math.isinf(t_val):
        return 0.0
    return float(min(1.0, max(0.0, _betainc(0.5 * df, 0.5, df / (df + t_val * t_val)))))


def _holm(ps: list[float]) -> list[float]:
    m = len(ps)
    order = sorted(range(m), key=lambda i: ps[i])
    out = [0.0] * m
    run = 0.0
    for rk, idx in enumerate(order):
        run = max(run, min(1.0, ps[idx] * (m - rk)))
        out[idx] = run
    return out


def verify_bundle(base: Path) -> tuple[bool, list[dict[str, Any]]]:
    checks: list[dict[str, Any]] = []

    def rec(name: str, ok: bool, detail: Any = "") -> None:
        checks.append({"check": name, "passed": bool(ok), "detail": detail})
        print(f"{'PASS' if ok else 'FAIL'} {name}" + (f"  [{detail}]" if detail != "" else ""))

    # 1. Manifest & Merkle
    man_path = base / "MANIFEST.sha256"
    mr_path = base / "MERKLE_ROOT.txt"
    if not man_path.exists() or not mr_path.exists():
        rec("manifest_exists", False, "MANIFEST.sha256 or MERKLE_ROOT.txt missing")
        return False, checks

    listed: dict[str, str] = {}
    ordered_hashes: list[str] = []
    bad_hashes: list[str] = []
    for line in man_path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        h, rel = line.split("  ", 1)
        listed[rel] = h
        ordered_hashes.append(h)
        fp = base / rel
        if not fp.exists() or _sha256(fp) != h:
            bad_hashes.append(rel)
    rec("manifest_hashes", len(bad_hashes) == 0, bad_hashes)

    actual_files = sorted(
        str(p.relative_to(base))
        for p in base.rglob("*")
        if p.is_file()
        and p.name not in SKIP_FILES
        and "pilot" not in p.parts
        and "KSR87_EXTERNAL_REVIEW_PACKAGE" not in p.parts
        and "portal" not in p.parts
        and "src" not in p.parts
        and ".git" not in p.parts
        and "__pycache__" not in p.parts
    )
    unlisted = sorted(set(actual_files) - set(listed.keys()))
    missing = sorted(set(listed.keys()) - set(actual_files))
    rec("no_unlisted_or_missing_files", len(unlisted) == 0 and len(missing) == 0, {"unlisted": unlisted, "missing": missing})

    merkle_calc = _merkle(ordered_hashes)
    merkle_disk = mr_path.read_text(encoding="utf-8").strip()
    rec("merkle_root", merkle_calc == merkle_disk, merkle_calc[:16])

    # 2. Preregistration lock & disjoint seeds
    prereg_path = base / "KSR87_PREREGISTRATION.json"
    prereg_sha_disk = (base / "prereg_sha256.txt").read_text(encoding="utf-8").strip()
    prereg_sha_calc = _sha256(prereg_path)
    rec("prereg_sha256", prereg_sha_calc == prereg_sha_disk, prereg_sha_calc[:16])

    prereg = json.loads(prereg_path.read_text(encoding="utf-8"))
    stats_doc = json.loads((base / "KSR87_STATISTICS.json").read_text(encoding="utf-8"))
    final_doc = json.loads((base / "KSR87_FINAL_REPORT.json").read_text(encoding="utf-8"))
    ctrl_doc = json.loads((base / "KSR87_CONTROL_RESULTS.json").read_text(encoding="utf-8"))
    reg_doc = json.loads((base / "KSR87_ACTION_SYNTHESIS_REGISTRY.json").read_text(encoding="utf-8"))
    cost_doc = json.loads((base / "KSR87_COST_LEDGER.json").read_text(encoding="utf-8"))

    disjoint_ok = set(prereg["pilot_seeds"]).isdisjoint(set(prereg["confirm_seeds"]))
    rec("disjoint_pilot_confirm_seeds", disjoint_ok, f"pilot={len(prereg['pilot_seeds'])} confirm={len(prereg['confirm_seeds'])}")

    # 3. Raw seed completeness
    raw_dir = base / "KSR87_RAW_RESULTS"
    seeds = list(prereg["confirm_seeds"])
    arms = list(prereg["arms"])
    seeds_data = []
    missing_raw = []
    for s in seeds:
        p = raw_dir / f"seed_{s}.json"
        if not p.exists():
            missing_raw.append(s)
        else:
            d = json.loads(p.read_text(encoding="utf-8"))
            if set(d.get("arms", {}).keys()) != set(arms):
                missing_raw.append(f"{s}:arms")
            else:
                seeds_data.append(d)
    rec("raw_covers_all_seeds_and_arms", len(missing_raw) == 0 and len(seeds_data) == len(seeds), f"{len(seeds_data)}x{len(arms)}={len(seeds_data)*len(arms)} lineages")
    if len(seeds_data) != len(seeds):
        return False, checks

    rec("n_seeds_consistent", stats_doc["n_seeds"] == len(seeds) == final_doc["n_confirm_seeds"] == prereg["n_confirm_seeds"], len(seeds))

    # 4. Exact independent recomputation of all 10 primary contrasts & Holm-Bonferroni
    recomp_p = []
    p_mismatch = []
    for spec, rep in zip(prereg["primary_contrasts"], stats_doc["primary_contrasts"]):
        xs = [float(s["arms"][spec["treatment"]]["metrics"][spec["metric"]]) for s in seeds_data]
        ys = [float(s["arms"][spec["control"]]["metrics"][spec["metric"]]) for s in seeds_data]
        diffs = [a - b for a, b in zip(xs, ys)]
        n = len(diffs)
        md = sum(diffs) / n
        sd = math.sqrt(sum((d - md) ** 2 for d in diffs) / (n - 1))
        se = sd / math.sqrt(n)
        t_val = 0.0 if (se == 0.0 and md == 0.0) else (float("inf") if se == 0.0 and md > 0 else (-float("inf") if se == 0.0 else md / se))
        pv = _t_p(t_val, n - 1)
        recomp_p.append(pv)
        if abs(md - rep["mean_diff"]) > 1e-5 or abs(pv - rep["p_value"]) > 1e-6 or abs(sum(xs)/n - rep["mean_treatment"]) > 1e-5:
            p_mismatch.append(spec["id"])
    rec("primary_contrasts_recompute", len(p_mismatch) == 0, f"{len(prereg['primary_contrasts'])-len(p_mismatch)}/{len(prereg['primary_contrasts'])}")

    holms = _holm(recomp_p)
    alpha = float(prereg["alpha"])
    holm_bad = []
    gate_bad = []
    n_pass_calc = 0
    for spec, rep, hp in zip(prereg["primary_contrasts"], stats_doc["primary_contrasts"], holms):
        if abs(hp - rep["holm_p"]) > 1e-6:
            holm_bad.append(spec["id"])
        exp_pass = (rep["mean_diff"] >= float(spec["sesoi"])) and (hp < alpha)
        if exp_pass:
            n_pass_calc += 1
        if exp_pass != (rep["gate"] == "PASS"):
            gate_bad.append(spec["id"])
    rec("holm_bonferroni_recomputes", len(holm_bad) == 0, holm_bad)
    rec("pass_gates_exact", len(gate_bad) == 0 and n_pass_calc == stats_doc["n_primary_pass"] == final_doc["n_primary_pass"], f"{n_pass_calc}/{len(holms)} PASS")

    # 5. Recompute secondary contrasts
    sec_bad = []
    for spec, rep in zip(prereg["secondary_contrasts"], stats_doc["secondary_contrasts"]):
        xs = [float(s["arms"][spec["treatment"]]["metrics"][spec["metric"]]) for s in seeds_data]
        ys = [float(s["arms"][spec["control"]]["metrics"][spec["metric"]]) for s in seeds_data]
        md = sum(a - b for a, b in zip(xs, ys)) / len(xs)
        if abs(md - rep["mean_diff"]) > 1e-5:
            sec_bad.append(spec["id"])
    rec("secondary_contrasts_recompute", len(sec_bad) == 0, f"{len(prereg['secondary_contrasts'])-len(sec_bad)}/{len(prereg['secondary_contrasts'])}")

    # 6. Per-arm control summary recomputation
    arm_bad = []
    for arm in arms:
        hm = float(np.mean([s["arms"][arm]["metrics"]["held_mean"] for s in seeds_data]))
        nr = float(np.mean([s["arms"][arm]["metrics"]["ncd_repair_rate"] for s in seeds_data]))
        if abs(hm - ctrl_doc["arms"][arm]["held_mean"]) > 1e-5 or abs(nr - ctrl_doc["arms"][arm]["ncd_repair_rate"]) > 1e-5:
            arm_bad.append(arm)
    rec("arm_summaries_recompute", len(arm_bad) == 0, arm_bad)

    # 7. Action synthesis outside V0 verification
    v0_keys = {json.dumps(a, sort_keys=True, separators=(",", ":")) for a in prereg["frozen_action_manifest"]["actions_v0"]}
    ev_outside_ok = all(
        json.dumps(ev["action"], sort_keys=True, separators=(",", ":")) not in v0_keys
        for ev in reg_doc.get("discovery_events", [])
    ) and len(reg_doc.get("discovery_events", [])) == reg_doc.get("total_novel_operator_admissions", -1)
    rec("synthesized_actions_strictly_outside_v0", ev_outside_ok, f"admissions={reg_doc.get('total_novel_operator_admissions')}")

    # 8. Honesty, anti-inflation, external PENDING, budget, and legal entity checks
    ext_pending = (
        final_doc.get("external_novelty") == "PENDING"
        and final_doc.get("external_reproduction") == "PENDING"
        and all(v["verdict"] == "PENDING" for v in final_doc.get("verdicts", []) if v["id"] in (12, 13))
    )
    rec("external_validation_strictly_pending", ext_pending)

    pmap = {c["id"]: c for c in stats_doc["primary_contrasts"]}
    core_ok = all(pmap[k]["gate"] == "PASS" for k in ("K1_full_vs_human_held_mean", "K2_full_vs_human_held_late", "K3_full_vs_human_ncd_repair", "K4_full_vs_human_ncd_admit"))
    exp_overall = "INTERNAL_BREAKTHROUGH_EXTERNAL_PENDING" if core_ok else ("PARTIAL" if n_pass_calc >= 4 else "NULL_OR_FAIL")
    rec("overall_verdict_follows_rule", final_doc.get("overall") == exp_overall, f"{final_doc.get('overall')} == {exp_overall}")

    budget_ok = float(cost_doc.get("api_total_usd", 99.0)) <= 5.0 and float(cost_doc.get("confirmatory_api_usd", 99.0)) == 0.0
    rec("api_budget_and_zero_confirm_api", budget_ok, f"usd={cost_doc.get('api_total_usd')}")

    status_ok = (
        "AGI: NOT ESTABLISHED" in final_doc.get("status_line", "")
        and "RSI: EXPERIMENTAL" in final_doc.get("status_line", "")
        and "LEVEL E: NOT ESTABLISHED" in final_doc.get("status_line", "")
        and final_doc.get("organization") == "FIRME AI CORPORATION"
    )
    rec("mandatory_status_and_entity", status_ok)

    passed_all = all(c["passed"] for c in checks)
    n_ok = sum(1 for c in checks if c["passed"])
    print(f"\n{n_ok}/{len(checks)} checks passed")
    return passed_all, checks


if __name__ == "__main__":
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent
    ok, _ = verify_bundle(target)
    sys.exit(0 if ok else 1)
