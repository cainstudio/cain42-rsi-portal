#!/usr/bin/env python3
"""Strict KSR-87 verifier, written for Scan 15. Python standard library only; reads files, writes none.

    python3 -I verify_ksr87_strict.py DIR [--public-key KEY.pem]

Verdict and exit code:  PASS 0 · FAIL 1 (altered, extra, or inconsistent) · INCOMPLETE 2 (preregistered seeds absent)
With --public-key, MANIFEST.sha256.sig must be a valid Ed25519 signature of the manifest (needs openssl).
Without it the signature is reported as NOT CHECKED. The original record was never signed.
PASS means: complete, unaltered since the pinned manifest, and its statistics follow from its raw files.
It does not mean that anyone outside CAIN has reproduced it."""
import hashlib, json, math, re, subprocess, sys
from pathlib import Path

# The original Merkle root covers the file hashes but not the file names, so the manifest itself is pinned here.
PREREG = "49f51e4733105863fd9d4f1844339e0197ddb6fde682b51083c1796edbb8afab"
MANIFESTS = {"81e6c49ffc568de4d376eae87f8613c61f935250ade25426a6ab1e8c0d6b5a2a": "complete campaign", "bd8eead24a7a427462a10f0159c7081ee751c83fed0a32877e0f4c2ccf9ee411": "exploratory record sealed during the run"}
# Written after the hash list, so it cannot name them; pinned here. None: not part of that record.
SIDE = {'complete campaign': {'KSR87_OMEGA_SEAL.json': '6c1b882bce128c8da0c5c80dcc674d861667e7f809913844b713371968ee0d75',
                       'KSR87_TAMPER.json': '4a597c14d34b381f44115fff47534dbede84bae4046ed3d89cb5bbedd6decb64',
                       'VERIFICATION_RESULTS.json': '3b260ef7f99c629bd894a501c73cebf716e33cede386bf60528ec36e68d99bdd'},
 'exploratory record sealed during the run': {'KSR87_OMEGA_SEAL.json': '5545b27d1c5929c4118abafae9847937582cab509dc31fea30034ba597ff9195',
                                              'KSR87_TAMPER.json': None,
                                              'VERIFICATION_RESULTS.json': 'e032eb25b30db935ce6ef21d78a313a2d7a5398d776ad5f03ac4a17d97f499f6'}}
UNSEALED = {"MANIFEST.sha256", "MANIFEST.sha256.sig", "MERKLE_ROOT.txt", "KSR87_OMEGA_SEAL.json", "KSR87_TAMPER.json", "VERIFICATION_RESULTS.json"}
sha = lambda b: hashlib.sha256(b).hexdigest()

def merkle(level):
    while len(level) > 1:
        level = level + level[-1:] * (len(level) % 2)
        level = [sha((level[i] + level[i + 1]).encode()) for i in range(0, len(level), 2)]
    return level[0] if level else sha(b"")

def t_p(t, df):
    """Two-sided Student-t p-value by Simpson integration over the angle; no code shared with the original."""
    n, end = 20000, math.atan(abs(t) / math.sqrt(df)); h = end / n
    f = lambda a: math.cos(a) ** (df - 1)
    area = h / 3 * (f(0) + f(end) + sum((4 if i % 2 else 2) * f(i * h) for i in range(1, n)))
    return max(0.0, 1 - 2 * area * math.exp(math.lgamma((df + 1) / 2) - math.lgamma(df / 2)) / math.sqrt(math.pi))

def verify(base, key=None):
    checks, missing = [], []
    def check(name, ok, detail=""): checks.append({"check": name, "ok": bool(ok), "detail": str(detail)[:300]}); return ok
    base = Path(base)
    raw = (base / "MANIFEST.sha256").read_bytes(); kind = MANIFESTS.get(sha(raw))
    check("manifest_is_the_pinned_one", kind, kind or sha(raw))
    listed = {}
    for line in raw.decode().splitlines():
        m = re.fullmatch(r"([0-9a-f]{64})  (\S.*)", line)
        if not m or m[2] in listed or m[2].startswith("/") or ".." in Path(m[2]).parts: check("manifest_line_valid", False, line); continue
        listed[m[2]] = m[1]
    names = {p.relative_to(base).as_posix() for p in base.rglob("*") if p.is_symlink() or not p.is_dir()}
    if not check("only_ordinary_files", not (x := sorted(n for n in names if not (base / n).is_symlink() and not (base / n).is_file())), x): return finish(checks, missing, kind, "NOT CHECKED")
    check("no_links", not [n for n in names if (base / n).is_symlink()])
    check("no_unlisted_files", not (x := sorted(names - UNSEALED - set(listed))), x)
    check("every_listed_file_unaltered", not (x := sorted(n for n in listed if n in names and sha((base / n).read_bytes()) != listed[n])), x)
    check("seal_tamper_and_results_files_unaltered", not (x := [n for n, h in SIDE.get(kind, {}).items() if (sha((base / n).read_bytes()) if n in names else None) != h]), x)
    seed_name = lambda s: f"KSR87_RAW_RESULTS/seed_{s}.json"
    check("no_listed_file_missing_except_seeds", not (x := sorted(n for n in set(listed) - names if not n.startswith("KSR87_RAW_RESULTS/"))), x)
    check("merkle_root", merkle(list(listed.values())) == (base / "MERKLE_ROOT.txt").read_text().strip())
    pre_raw = (base / "KSR87_PREREGISTRATION.json").read_bytes()
    if not check("preregistration_is_the_pinned_one", sha(pre_raw) == PREREG): return finish(checks, missing, kind, "NOT CHECKED")
    pre = json.loads(pre_raw); seeds = pre["confirm_seeds"]; data, bodies = {}, {}
    expected = {seed_name(s) for s in seeds}
    check("only_preregistered_seeds", not (x := sorted(n for n in names | set(listed) if n.startswith("KSR87_RAW_RESULTS/") and n not in expected)), x)
    for s in seeds:
        n = seed_name(s)
        if n not in names or n not in listed: missing.append(s); continue
        d = json.loads((base / n).read_bytes())
        ok = d.get("seed") == s and d.get("salt") == pre["confirm_salt"] and d.get("gens") == pre["protocol"]["gens"] and d.get("transfer_gens") == pre["protocol"]["transfer_gens"]
        ok = ok and sorted(d["arms"]) == sorted(pre["arms"]) and all(a["seed"] == s and a["arm"] == k for k, a in d["arms"].items())
        check(f"seed_{s}_identity", ok)
        body = sha(re.sub(r'"seed": \d+', "", json.dumps(d["arms"], sort_keys=True)).encode())
        check(f"seed_{s}_not_a_copy", body not in bodies, bodies.get(body, "")); bodies[body] = s; data[s] = d["arms"]
    if not missing: statistics(base, pre, [data[s] for s in seeds], check)
    signature = "NOT CHECKED"
    if key:
        sig = base / "MANIFEST.sha256.sig"
        ok = sig.is_file() and subprocess.run(["openssl", "pkeyutl", "-verify", "-pubin", "-inkey", str(key), "-rawin", "-in", str(base / "MANIFEST.sha256"), "-sigfile", str(sig)], capture_output=True).returncode == 0
        signature = "VALID" if ok else "MISSING" if not sig.is_file() else "INVALID"; check("signature", ok, signature)
    return finish(checks, missing, kind, signature)

def statistics(base, pre, data, check):
    pub = json.loads((base / "KSR87_STATISTICS.json").read_text())["primary_contrasts"]; rows = []
    for c in pre["primary_contrasts"]:
        d = [a[c["treatment"]]["metrics"][c["metric"]] - a[c["control"]]["metrics"][c["metric"]] for a in data]
        m = math.fsum(d) / len(d); sd = math.sqrt(math.fsum((x - m) ** 2 for x in d) / (len(d) - 1))
        rows.append((m, t_p(m / (sd / math.sqrt(len(d))), len(d) - 1) if sd else float(m == 0)))
    holm, top = [0] * len(rows), 0
    for i, j in enumerate(sorted(range(len(rows)), key=lambda j: rows[j][1])): top = max(top, min(1, (len(rows) - i) * rows[j][1])); holm[j] = top
    bad = [c["id"] for c, (m, p), h, q in zip(pre["primary_contrasts"], rows, holm, pub)
           if q["id"] != c["id"] or abs(m - q["mean_diff"]) > 1e-5 or abs(p - q["p_value"]) > 1e-5 or abs(h - q["holm_p"]) > 1e-5 or (m >= c["sesoi"] and h < pre["alpha"]) != (q["gate"] == "PASS")]
    check("ten_primary_results_recomputed", len(pub) == len(rows) and not bad, bad or f"{sum(q['gate'] == 'PASS' for q in pub)} of {len(rows)} passed the preregistered bar")

def finish(checks, missing, kind, signature):
    bad = [c for c in checks if not c["ok"]]
    return {"verdict": "FAIL" if bad else "INCOMPLETE" if missing else "PASS", "record": kind, "missing_seeds": missing, "signature": signature,
            "passed": len(checks) - len(bad), "total": len(checks), "failed": bad, "checks": checks}

if __name__ == "__main__":
    a = sys.argv[1:]; key = None
    if "--public-key" in a: i = a.index("--public-key"); key = a[i + 1]; del a[i:i + 2]
    try: r = verify(a[0], key)
    except Exception as e: r = {"verdict": "FAIL", "failed": [{"check": "readable", "ok": False, "detail": repr(e)}]}      # anything unexpected is a failure
    print(json.dumps({k: v for k, v in r.items() if k != "checks"}, indent=1)); sys.exit({"PASS": 0, "FAIL": 1, "INCOMPLETE": 2}[r["verdict"]])
