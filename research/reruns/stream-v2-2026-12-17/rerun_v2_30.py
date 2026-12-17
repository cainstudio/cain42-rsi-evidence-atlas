import sys, json, statistics as st
sys.path.insert(0, sys.argv[1])
from cain.hda2_rsi import phase5_stream_v2_eval as P
pub=json.load(open(sys.argv[2]))['confirmatory']
seeds=pub['seeds']; arms={"STREAM_V2_FULL_M3":("v2",P.V2.STREAM_V2_FULL,3),"STREAM_V2_NO_INVENTION":("v2",P.V2.STREAM_V2_NO_INVENTION,3),"HUMAN_M3":("static",dict(P.META.HUMAN_DESIGNED_PROC),3)}
pubby={(r['name'],r['seed']):r for r in pub['raw_rows']}
out={}; mism=0
for a,(k,c,m) in arms.items():
  for s in seeds:
    r=P._run_job((a,k,c,s,m,False)); out[(a,s)]=r
    p=pubby[(a,s)]
    for f in ("final_all_solve_rate","full_ops","false_positives","transfer_dynamic_rate"):
      if r[f]!=p[f]: mism+=1; print("MISMATCH",a,s,f,r[f],p[f])
def d(x,y,f="final_all_solve_rate"): return [out[(x,s)][f]-out[(y,s)][f] for s in seeds]
for x,y in [("STREAM_V2_FULL_M3","HUMAN_M3"),("STREAM_V2_FULL_M3","STREAM_V2_NO_INVENTION")]:
  v=d(x,y); m=st.mean(v); se=st.stdev(v)/len(v)**.5
  print(x,"-",y,"mean %.4f ci_t [%.4f, %.4f]"%(m,m-2.045*se,m+2.045*se), "ops ratio %.4f"%(st.mean(out[(x,s)]['full_ops'] for s in seeds)/st.mean(out[(y,s)]['full_ops'] for s in seeds)))
print("rows",len(out),"mismatches",mism,"FP",sum(r['false_positives'] for r in out.values()))
