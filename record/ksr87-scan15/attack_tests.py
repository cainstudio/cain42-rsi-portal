#!/usr/bin/env python3
"""Attacks on the KSR-87 verifiers. Each runs on a fresh copy. python3 -I attack_tests.py [--old] > results.json
The strong attacks also rewrite the manifest and Merkle root, as a real attacker would. The signature cases use a throwaway key made here."""
import hashlib, json, os, shutil, subprocess, sys, tempfile
from pathlib import Path
HERE = Path(__file__).resolve().parent; GOOD = HERE.parent / "ksr87-complete"; STRICT = HERE / "verify_ksr87_strict.py"
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest(); R = "KSR87_RAW_RESULTS/seed_%s.json"
def merkle(l):
    while len(l) > 1: l = l + l[-1:] * (len(l) % 2); l = [hashlib.sha256((l[i] + l[i + 1]).encode()).hexdigest() for i in range(0, len(l), 2)]
    return l[0]
def reseal(d, add=(), drop=()):
    names = [x[66:] for x in (d / "MANIFEST.sha256").read_text().splitlines()]; names = [n for n in names if n not in drop] + list(add)
    h = [sha(d / n) for n in names]; (d / "MANIFEST.sha256").write_text("".join(f"{a}  {n}\n" for a, n in zip(h, names))); (d / "MERKLE_ROOT.txt").write_text(merkle(h) + "\n")
def edit(d, name, f): p = d / name; j = json.loads(p.read_text()); f(j); p.write_text(json.dumps(j, indent=2) + "\n")
def score(j): j["arms"]["FULL_LATENT_SYNTH_META"]["metrics"]["held_mean"] += .2
def stat(j): j["primary_contrasts"][0]["gate"] = "PASS"
def rm(d, n): (d / n).unlink()
def swap(d):
    a, b = d / (R % 9500), d / (R % 9501); x, y = a.read_bytes(), b.read_bytes(); a.write_bytes(y); b.write_bytes(x)
    t = (d / "MANIFEST.sha256").read_text(); (d / "MANIFEST.sha256").write_text(t.replace("seed_9500", "@").replace("seed_9501", "seed_9500").replace("@", "seed_9501"))   # hash order, and so the root, stay the same
def both(*f): return lambda d: [g(d) for g in f]
def dup(d): shutil.copy(d / (R % 9500), d / (R % 9501)); edit(d, R % 9501, lambda j: (j.update(seed=9501), [a.update(seed=9501) for a in j["arms"].values()]))
def pre(d):
    edit(d, "KSR87_PREREGISTRATION.json", lambda j: j.update(sesoi=.01)); (d / "prereg_sha256.txt").write_text(sha(d / "KSR87_PREREGISTRATION.json") + "\n")
def cut(d): p = d / "MANIFEST.sha256"; p.write_text("".join(p.read_text().splitlines(True)[:-3]))
A = [("untouched record", "PASS", lambda d: None),
 ("missing seed", "REFUSED", lambda d: rm(d, R % 9507)), ("missing seed, resealed", "REFUSED", both(lambda d: rm(d, R % 9507), lambda d: reseal(d, drop=[R % 9507]))),
 ("unmanifested seed", "REFUSED", lambda d: shutil.copy(d / (R % 9500), d / (R % 9516))), ("extra seed, resealed", "REFUSED", both(lambda d: shutil.copy(d / (R % 9500), d / (R % 9516)), lambda d: reseal(d, add=[R % 9516]))),
 ("modified seed file", "REFUSED", lambda d: edit(d, R % 9502, score)), ("modified seed file, resealed", "REFUSED", both(lambda d: edit(d, R % 9502, score), reseal)),
 ("missing result", "REFUSED", lambda d: rm(d, "KSR87_STATISTICS.json")), ("modified result", "REFUSED", lambda d: edit(d, "KSR87_STATISTICS.json", stat)), ("modified result, resealed", "REFUSED", both(lambda d: edit(d, "KSR87_STATISTICS.json", stat), reseal)),
 ("duplicate seed under another number, resealed", "REFUSED", both(dup, reseal)), ("wrong seed number inside the file, resealed", "REFUSED", both(lambda d: edit(d, R % 9503, lambda j: j.update(seed=9999)), reseal)),
 ("two seed files swapped, Merkle root unchanged", "REFUSED", swap), ("manifest cut short", "REFUSED", cut), ("Merkle root replaced", "REFUSED", lambda d: (d / "MERKLE_ROOT.txt").write_text("0" * 64 + "\n")),
 ("unsealed result file added", "REFUSED", lambda d: (d / "KSR87_EXTRA_RESULT.json").write_text("{}")), ("unsealed file hidden in a folder called src", "REFUSED", lambda d: ((d / "src").mkdir(), (d / "src/result.json").write_text("{}"))),
 ("wrong preregistration, resealed", "REFUSED", both(pre, reseal)), ("report replaced by a link, same bytes", "REFUSED", lambda d: (shutil.move(d / "KSR87_FINAL_REPORT.md", d.parent / "x.md"), os.symlink(d.parent / "x.md", d / "KSR87_FINAL_REPORT.md"))),
 ("report substituted, resealed", "REFUSED", both(lambda d: (d / "KSR87_FINAL_REPORT.md").write_text("All 10 passed\n"), reseal))]
def run(cmd): p = subprocess.run(cmd, capture_output=True, text=True); return p.returncode, p.stdout
old = sys.argv[2] if sys.argv[1:2] == ["--old"] else None; out = []
def case(name, want, f, key=None):
    with tempfile.TemporaryDirectory() as t:
        d = Path(t) / "r"; shutil.copytree(GOOD, d); f(d); code, text = run([sys.executable, "-I", str(STRICT), str(d), *(["--public-key", str(key)] if key else [])]); v = json.loads(text)
        r = {"attack": name, "expected": want, "strict_verdict": v["verdict"], "strict_exit": code, "caught_by": [c["check"] for c in v["failed"]], "missing_seeds": v.get("missing_seeds"), "as_expected": (code == 0) == (want == "PASS")}
        if old and not key: r["original_verifier"] = "ACCEPTED" if run([old, str(d / "verify_ksr87_offline.py") if (d / "verify_ksr87_offline.py").exists() else str(GOOD / "verify_ksr87_offline.py"), str(d)])[0] == 0 else "refused"
        out.append(r)
for a in A: case(*a)
with tempfile.TemporaryDirectory() as t:
    t = Path(t); ssl = lambda *a: subprocess.run(["openssl", *a], check=True, capture_output=True)
    for k in ("a", "b"): ssl("genpkey", "-algorithm", "ed25519", "-out", str(t / k)); ssl("pkey", "-in", str(t / k), "-pubout", "-out", str(t / (k + ".pub")))
    def sign(k): return lambda d: ssl("pkeyutl", "-sign", "-inkey", str(t / k), "-rawin", "-in", str(d / "MANIFEST.sha256"), "-out", str(d / "MANIFEST.sha256.sig"))
    case("signed copy, throwaway test key", "PASS", sign("a"), t / "a.pub"); case("missing signature", "REFUSED", lambda d: None, t / "a.pub")
    case("signature by another key", "REFUSED", sign("b"), t / "a.pub"); case("damaged signature", "REFUSED", both(sign("a"), lambda d: (d / "MANIFEST.sha256.sig").write_bytes(bytes(64))), t / "a.pub")
print(json.dumps({"as_expected": sum(r["as_expected"] for r in out), "total": len(out), "cases": out}, indent=1)); sys.exit(not all(r["as_expected"] for r in out))
