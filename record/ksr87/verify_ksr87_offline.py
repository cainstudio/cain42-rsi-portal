#!/usr/bin/env python3
"""KSR-87 verifier: integrity + internal consistency of the arity/evidence-boundary record."""
import hashlib, json, sys
from pathlib import Path
SKIP={"MANIFEST.sha256","MERKLE_ROOT.txt","VERIFICATION_RESULTS.json","KSR87_OMEGA_SEAL.json"}
STATUS="AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED"

def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def merkle(hs):
    lv=list(hs)
    if not lv: return hashlib.sha256(b"").hexdigest()
    while len(lv)>1:
        if len(lv)%2: lv.append(lv[-1])
        lv=[hashlib.sha256((lv[i]+lv[i+1]).encode()).hexdigest() for i in range(0,len(lv),2)]
    return lv[0]

def verify(base):
    c=[]
    def check(n,ok,d=""): c.append({"check":n,"ok":bool(ok),"detail":str(d)})
    lines=(base/"MANIFEST.sha256").read_text().strip().splitlines()
    listed,ds,bad=set(),[],[]
    for line in lines:
        dg,rel=line.split("  ",1); listed.add(rel); ds.append(dg)
        if not (base/rel).is_file() or sha(base/rel)!=dg: bad.append(rel)
    present={str(p.relative_to(base)) for p in base.rglob("*") if p.is_file()}-SKIP
    check("manifest_hashes",not bad,bad[:3])
    check("no_unlisted_files",not sorted(present-listed),sorted(present-listed)[:3])
    check("merkle_root",merkle(ds)==(base/"MERKLE_ROOT.txt").read_text().strip())
    diag=json.loads((base/"KSR87_ARITY_DIAGNOSTIC.json").read_text())
    sweep=json.loads((base/"KSR87_PROBE_SWEEP.json").read_text())
    rep=json.loads((base/"KSR87_FINAL_REPORT.json").read_text())
    s=diag["summary"]
    check("arity_2_zero",s["arity_2"]["expressible"]==0 and s["arity_2"]["n"]>0,s["arity_2"])
    check("arity_3_all",s["arity_3"]["expressible"]==s["arity_3"]["n"]>0,s["arity_3"])
    check("binary_synth_zero",s["binary_synth"]["repaired"]==0,s["binary_synth"])
    accs=[v["mean_acc"] for _,v in sorted(sweep.items(),key=lambda kv:int(kv[0]))]
    check("sweep_monotone",all(b>=a-1e-9 for a,b in zip(accs,accs[1:])),[round(a,3) for a in accs])
    check("no_admission_at_40",sweep["40"]["admitted"]==0,sweep["40"]["admitted"])
    check("admission_needs_full_coverage",sweep["60"]["mean_coverage"]>0.95 and sweep["80"]["mean_coverage"]>=0.999,
          (round(sweep["60"]["mean_coverage"],3),round(sweep["80"]["mean_coverage"],3)))
    check("verdicts_follow",rep["verdicts"]["2_learnable_from_bounded_evidence"][0]=="FAIL"
          and rep["verdicts"]["3_non_degenerate_invention"][0]=="FAIL"
          and rep["verdicts"]["1_capability_exists_in_principle"][0]=="PASS")
    check("status_line",rep["status_line"]==STATUS)
    check("mode_is_exploratory",rep["mode"].startswith("exploratory"))
    ok=all(x["ok"] for x in c)
    return {"ok":ok,"n_checks":len(c),"n_passed":sum(x["ok"] for x in c),"checks":c}

if __name__=="__main__":
    base=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parent
    res=verify(base)
    for x in res["checks"]: print(("PASS " if x["ok"] else "FAIL ")+x["check"]+(f" [{x['detail']}]" if x["detail"] else ""))
    print(f"\n{res['n_passed']}/{res['n_checks']} checks passed")
    (base/"VERIFICATION_RESULTS.json").write_text(json.dumps(res,indent=1))
    sys.exit(0 if res["ok"] else 1)
