#!/usr/bin/env python3
"""Checks every KSR record in this folder.   python3 -I record/verify_all.py [FOLDER]      Python standard library only.

Why it exists: the verifiers inside the records take the hash list next to them on trust. Someone who changes a file and
writes a new list, or swaps two files, gets a pass. This program knows the hash of every original list, so both are refused.
It then runs each record's own verifier on a copy. The sealed files are not changed. A pass means unaltered and consistent,
not repeated by anyone outside CAIN. Exit 0: all as expected. The pins are only as good as this file: compare it with the
commit you trust."""
import hashlib, json, re, shutil, subprocess, sys, tempfile
from pathlib import Path
PINS = {'ksr83': {'verdict': 'PASS',
                  'manifest': '7e775aadbe4b38befb0e1533bc8f19770a004a75a1db292a23a41377b2b4609e',
                  'root_file': 'ceb20dd088f4847f65b765e857004a79e35124dab4dd2134c930a18bd5f20c83',
                  'other': {'KSR83_OMEGA_SEAL.json': '839d60df1d5298f80377a97cff63c156c67b0fb2f8a7fc37b8bb858711c3e68f',
                            'KSR83_PUBLIC_TAMPER.json': 'f1edea91d2ce23c8dbc2ca2adbaa1cca8ab399a302f2b65f203aaa649941c03d'},
                  'results': '2a5d0a57db24151d35b5aaf3df26011d391f2dc5ce0af6fa40e748123088b9ce'},
        'ksr84': {'verdict': 'PASS',
                  'manifest': '53da3413d658e05d46ea4fd996dcce26b7f9efc4c44369d1a2df21344f8cd7fd',
                  'root_file': '9bcbf0e3248201f7680bb76712b6bb7e02c643e0541bc9912f717527f099e70e',
                  'other': {'KSR84_OMEGA_SEAL.json': 'd3819854403761f5ada7412acc239cfb894a67598a6716575bbbcb974a424a88',
                            'KSR84_TAMPER.json': '632106740c12e672ee6ec864ac038154fc3b5b9fed9f7aa9ea290ef3d9ce67ef'},
                  'results': 'd53fdb68c2ae960573b621729a8a876ede4bcf1f4a921154fa87687598299d84'},
        'ksr85': {'verdict': 'PASS',
                  'manifest': 'f239fe038008be9778a6c6254d9b7291e9c8409d6d0de54058c6f0af0999b94c',
                  'root_file': '73b34460c6ff37a2226d9e4784dfb19d08718d7aeb089858b0292c4a4a704d5b',
                  'other': {'KSR85_OMEGA_SEAL.json': 'ef6bace6a99e5654f5765d5567989f798c191bd5d89655a837e11c1a78da2657',
                            'KSR85_TAMPER.json': '7ddd6db6132fd2d70b745900f90092de2052cd3c324bbbae6a05a6eb198387c3'},
                  'results': 'fb948f4437f1bd6b6241ef11e88ec93f783d283716f9174fc4eeb255c64d30f4'},
        'ksr86': {'verdict': 'PASS',
                  'manifest': '9d8d6fec1f0bca56d81c7164c7b74e3baf275cbdc1696dd9d90c9d63dc5c7f7f',
                  'root_file': 'b6742ab8956cca9ea132b4ce0334ca768fd36c54a4d9ef7fd09a24dfd73ea3a3',
                  'other': {'KSR86_OMEGA_SEAL.json': '4ee955a6456d2ca191375e1c8658a11323a474b84211467ab079f7b718d7a475',
                            'KSR86_TAMPER.json': 'f0b8db325f79939330cb5fe35facaaa1646f7ad297d15f7ab2d97883e4a417ba'},
                  'results': 'ad8d254eaf053e6c9a84ac63e03fe9a60607268e727245ffa9922dace7c14fcc'},
        'ksr87': {'verdict': 'INCOMPLETE',
                  'manifest': 'bd8eead24a7a427462a10f0159c7081ee751c83fed0a32877e0f4c2ccf9ee411',
                  'root_file': '545c55093f2603ccd1300bf55907a36ce88da67bd98ef9c357dcfe63e7c85810',
                  'other': {'KSR87_OMEGA_SEAL.json': '5545b27d1c5929c4118abafae9847937582cab509dc31fea30034ba597ff9195'},
                  'results': 'e032eb25b30db935ce6ef21d78a313a2d7a5398d776ad5f03ac4a17d97f499f6'},
        'ksr87-complete': {'verdict': 'PASS',
                           'manifest': '81e6c49ffc568de4d376eae87f8613c61f935250ade25426a6ab1e8c0d6b5a2a',
                           'root_file': '96b335555e3ffb63c7e0040f20d858d359504baa4339a897a38568b14aa1af3f',
                           'other': {'KSR87_OMEGA_SEAL.json': '6c1b882bce128c8da0c5c80dcc674d861667e7f809913844b713371968ee0d75',
                                     'KSR87_TAMPER.json': '4a597c14d34b381f44115fff47534dbede84bae4046ed3d89cb5bbedd6decb64'},
                           'results': '3b260ef7f99c629bd894a501c73cebf716e33cede386bf60528ec36e68d99bdd'},
        'ksr88': {'verdict': 'PASS',
                  'manifest': '8d6564a2ab3844e664f579952a546c75f573d37825f13b8e08cfd7ce6a1d7448',
                  'root_file': '41d3801918a5dfdf85ed681e3b7ed27a5a52e8ad0923ea2166a7ceac793cf802',
                  'other': {'KSR88_OMEGA_SEAL.json': 'fb08987ef129b6ad19dfb398483dcec250ecf8b518eb0382bf854d09e9bd4221'},
                  'results': 'f050b8e390d2ce4052cd6665138c16965e2cb97fd5c54bbe039d8fba33aecd2b'}}
CHECKED_BELOW = {"MANIFEST.sha256", "MERKLE_ROOT.txt", "VERIFICATION_RESULTS.json"}
TOOLS = {"verify_all.py", "test_verify_all.py", "ksr87-scan15"}        # beside the records, not records
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()

def seal(d, pin):
    """The reasons to refuse, empty if there are none."""
    bad = []
    if sha(d / "MANIFEST.sha256") != pin["manifest"]: bad.append("the hash list is not the original one")
    listed = {}
    for line in (d / "MANIFEST.sha256").read_text().splitlines():
        m = re.fullmatch(r"([0-9a-f]{64})  (\S.*)", line)
        if not m or m[2] in listed or m[2].startswith("/") or ".." in Path(m[2]).parts: bad.append("invalid line in the hash list"); continue
        listed[m[2]] = m[1]
    for p in d.rglob("*"):
        n = p.relative_to(d).as_posix()
        if p.is_symlink(): bad.append("link: " + n)
        elif not p.is_file() and not p.is_dir(): bad.append("neither file nor folder: " + n)
        elif p.is_file() and n not in listed and n not in CHECKED_BELOW and pin["other"].get(n) != sha(p): bad.append("not in the hash list: " + n)
    for n, h in listed.items():
        if not (d / n).is_file(): bad.append("missing: " + n)
        elif sha(d / n) != h: bad.append("altered: " + n)
    f = d / "VERIFICATION_RESULTS.json"; found = sha(f) if f.is_file() else None
    if found != pin["results"]: bad.append("the saved verifier output is not the original one")
    if sha(d / "MERKLE_ROOT.txt") != pin["root_file"]: bad.append("the Merkle root is not the original one")
    return bad

def own(d):
    """The record's own verifier, on a copy because it writes a results file."""
    with tempfile.TemporaryDirectory() as t:
        c = Path(t) / "r"; shutil.copytree(d, c); v = next(c.glob("verify_ksr*_offline.py")); r = subprocess.run([sys.executable, "-I", str(v), str(c)], capture_output=True, text=True)
        if "No module named 'numpy'" in r.stderr: return None, "needs numpy, not run"
        return r.returncode == 0, (r.stdout.strip().splitlines() or ["no output"])[-1]

def verify(folder):
    out = {}
    for name, pin in PINS.items():
        try:
            bad = seal(folder / name, pin); ok, said = own(folder / name) if not bad else (False, "not run")
            if ok is False and not bad: bad = ["its own verifier refuses it"]
            out[name] = {"verdict": "FAIL" if bad else pin["verdict"], "own_verifier": said, "reasons": bad[:5]}
        except Exception as e: out[name] = {"verdict": "FAIL", "own_verifier": "not run", "reasons": [repr(e)]}
    for p in sorted(folder.iterdir()):
        if p.name.startswith((".", "__")) or p.suffix == ".pyc": continue          # not a record: caches and hidden files
        if p.name not in PINS and p.name not in TOOLS: out[p.name] = {"verdict": "FAIL", "own_verifier": "not run", "reasons": ["unknown item beside the records"]}
    return out

if __name__ == "__main__":
    r = verify(Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent)
    for n, x in r.items(): print(f"{x['verdict']:<11}{n:<16}{x['own_verifier']}" + "".join(f"\n           - {b}" for b in x["reasons"]))
    sys.exit(any(x["verdict"] == "FAIL" for x in r.values()))
