#!/usr/bin/env python3
import hashlib,json,sys
from pathlib import Path
SKIP={"MANIFEST.sha256","MERKLE_ROOT.txt","VERIFICATION_RESULTS.json","KSR88_OMEGA_SEAL.json"}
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
    check("manifest_hashes",not bad,bad[:3]); check("no_unlisted_files",not sorted(present-listed),sorted(present-listed)[:3])
    check("merkle_root",merkle(ds)==(base/"MERKLE_ROOT.txt").read_text().strip())
    poly=json.loads((base/"KSR88_POLY_RECOVERY.json").read_text())
    st=json.loads((base/"KSR88_SPLIT_TRANSFER.json").read_text())
    rep=json.loads((base/"KSR88_FINAL_REPORT.json").read_text())
    check("poly_recovery_exact",poly["repaired_exact"]==poly["n_cases"]>0,poly["n_cases"])
    check("split_admits_all",sum(1 for s in st["split"] if s["holdback_acc"]>=0.9)==len(st["split"])>0,len(st["split"]))
    check("transfer_at_chance",max(st["transfer"])<0.5 and abs(sum(st["transfer"])/len(st["transfer"])-0.2)<0.1,
          round(sum(st["transfer"])/len(st["transfer"]),3))
    check("verdicts_follow",rep["verdicts"]["1_compact_recovery_from_bounded_evidence"][0]=="PASS"
          and rep["verdicts"]["3_reusable_operator_across_tasks"][0]=="FAIL")
    check("external_pending",rep["verdicts"]["5_external_validation"][0]=="PENDING")
    check("status_line",rep["status_line"]==STATUS)
    ok=all(x["ok"] for x in c)
    return {"ok":ok,"n_checks":len(c),"n_passed":sum(x["ok"] for x in c),"checks":c}
if __name__=="__main__":
    base=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parent
    res=verify(base)
    for x in res["checks"]: print(("PASS " if x["ok"] else "FAIL ")+x["check"]+(f" [{x['detail']}]" if x["detail"] else ""))
    print(f"\n{res['n_passed']}/{res['n_checks']} checks passed")
    (base/"VERIFICATION_RESULTS.json").write_text(json.dumps(res,indent=1))
    sys.exit(0 if res["ok"] else 1)
