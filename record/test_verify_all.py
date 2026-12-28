"""python3 -I record/test_verify_all.py     Alters every record in several ways on a copy; verify_all must refuse each."""
import hashlib, importlib.util, json, os, shutil, sys, tempfile
from pathlib import Path
B = Path(__file__).resolve().parent; s = importlib.util.spec_from_file_location("v", B / "verify_all.py"); v = importlib.util.module_from_spec(s); s.loader.exec_module(v)
def names(d): return [x[66:] for x in (d / "MANIFEST.sha256").read_text().splitlines()]
def merkle(l):
    while len(l) > 1: l = l + l[-1:] * (len(l) % 2); l = [hashlib.sha256((l[i] + l[i + 1]).encode()).hexdigest() for i in range(0, len(l), 2)]
    return l[0]
def alter(d): (d / names(d)[0]).write_text("{}")
def reseal(d): alter(d); L = names(d); h = [v.sha(d / n) for n in L]; (d / "MANIFEST.sha256").write_text("".join(f"{a}  {n}\n" for a, n in zip(h, L))); (d / "MERKLE_ROOT.txt").write_text(merkle(h) + "\n")
def swap(d):
    a, b = names(d)[:2]; x, y = (d / a).read_bytes(), (d / b).read_bytes(); (d / a).write_bytes(y); (d / b).write_bytes(x)
    m = d / "MANIFEST.sha256"; m.write_text(m.read_text().replace(a, "@@").replace(b, a).replace("@@", b))
def add(d): (d / "EXTRA_RESULT.json").write_text("{}")
def fifo(d): os.mkfifo(d / "PIPE")
def side(d): p = next(d.glob("*OMEGA_SEAL.json")); p.write_bytes(p.read_bytes() + b" ")
def results(d): (d / "VERIFICATION_RESULTS.json").write_text('{"all_passed": true}')
def remove(d): (d / names(d)[0]).unlink()
bad = n = 0
for name, pin in v.PINS.items():
    for f in (None, alter, reseal, swap, add, remove, fifo, side, results):
        with tempfile.TemporaryDirectory() as t:
            d = Path(t) / name; shutil.copytree(B / name, d); f and f(d)
            try: refused = bool(v.seal(d, pin))
            except Exception: refused = True
        n += 1; bad += refused != bool(f); refused != bool(f) and print("WRONG", name, f)
with tempfile.TemporaryDirectory() as t:                       # an extra record folder
    d = Path(t) / "record"; shutil.copytree(B, d, ignore=shutil.ignore_patterns("__pycache__")); base = v.verify(d); shutil.copytree(d / "ksr88", d / "ksr99"); more = v.verify(d)
    n += 2; bad += any(x["verdict"] == "FAIL" for x in base.values()); bad += more.get("ksr99", {}).get("verdict") != "FAIL"
print(f"{n - bad} of {n} cases as expected"); sys.exit(bool(bad))
