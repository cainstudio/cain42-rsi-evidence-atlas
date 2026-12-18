#include <iostream>
#include "meta.h"
#include <chrono>
#include <fstream>
#include <sstream>
#include <iomanip>
#include <sys/stat.h>
static double now_s(){using namespace std::chrono;static auto t0=steady_clock::now();return duration<double>(steady_clock::now()-t0).count();}
static void ensure_dir(const char*p){mkdir(p,0755);}
static string jstr(const string&s){string o="\"";for(char c:s){if(c=='"'||c=='\\')o+= '\\';o+=c;}o+="\"";return o;}
static void jline(ofstream&f,const string&s){f<<s<<"\n";f.flush();}

// One upgrade attempt: improver 'by' improves 'x' using B practice trials on Meta stream `stream`.
// Gate: independent check on GW fresh worlds (seeds disjoint), accept only if mean gain > 0.
// Returns {accepted, gate_gain, result, raw_proposal}
struct UpRes{bool ok;double gate;G g,raw;double cpu;};
static UpRes up(u64 seed,const G&by,const G&x,int stream,int B,int GW){
  clock_t t0=clock(); Meta q(x,B); Rng r(mix(seed, (u64)stream*131542391u + 0x9e3779b1u));
  G y=improve(by,q,B,r);
  double d=0; for(int w=0;w<GW;w++){u64 z=mix(mix(seed,(u64)stream+5000),(u64)w)|1ull<<63; d+=episode(y,w&1,z,B,3)-episode(x,w&1,z,B,3);}
  d/=GW; bool ok=d>0; G g=ok?y:x; return {ok,d,g,y,(double)(clock()-t0)/CLOCKS_PER_SEC};
}

// Evaluate an improver's solver-improvement skill on fresh heldout worlds (domains list) with B trials.
// Returns mean gain per domain.
static vector<double> eval_solver(const G&imp,const vector<int>&doms,u64 base,int W,int B,int run){
  vector<double> out; for(int d:doms){vector<double>v; for(int w=0;w<W;w++) v.push_back(episode(imp,d,base*1000+(u64)d*100000+w,B,run)); out.push_back(avg(v)); } return out;
}

// Evaluate an improver's IMPROVER-making skill: it upgrades I0 once (matched), product scored on heldout solver worlds.
// This is the level-2 / P1-style measurement. Uses fixed upgrade stream and fixed product-eval worlds.
static double eval_improver_making(const G&imp,u64 seed,int stream,int B_up,int GW,const vector<int>&doms,u64 eval_base,int W_eval,int B_eval,int run){
  UpRes ur=up(seed,imp,I0(),stream,B_up,GW);
  vector<double> v=eval_solver(ur.g,doms,eval_base,W_eval,B_eval,run);
  return avg(v); // mean across requested domains
}

struct Agg{double mean,sd,lo,hi;int n;};
static Agg agg(const vector<double>&x){Agg a{0,0,0,0,(int)x.size()}; if(x.empty())return a; a.mean=avg(x); double v=0; for(double z:x)v+=(z-a.mean)*(z-a.mean); a.sd=x.size()>1?sqrt(v/(x.size()-1)):0; // bootstrap
  Rng r(123); vector<double> bs; for(int b=0;b<5000;b++){double s=0; for(size_t i=0;i<x.size();i++) s+=x[r.n(x.size())]; bs.push_back(s/x.size()); } sort(bs.begin(),bs.end()); a.lo=bs[(int)(0.025*bs.size())]; a.hi=bs[(int)(0.975*bs.size())]; return a;}
static double sign_p(const vector<double>&x){ // one-sided sign-flip p for mean>0
  int n=x.size(); if(!n) return 1; double obs=0; for(double v:x) obs+=v; obs/=n; if(obs<=0) return 1; // enumerate all if small
  if(n<=20){int total=1<<n,ge=0; for(int m=0;m<total;m++){double s=0; for(int i=0;i<n;i++){double v=x[i]; s += ((m>>i)&1)?-v:v;} if(s/n >= obs-1e-12) ge++; } return (double)ge/total;}
  Rng r(77); int ge=0,N=10000; for(int t=0;t<N;t++){double s=0; for(double v:x) s += (r.n(2)?v:-v); if(s/n >= obs-1e-12) ge++; } return (double)(ge+1)/(N+1);
}

int main(int argc,char**argv){
  // usage: exp2 NLINEAGES B K J GW WEVAL OUTDIR
  int N=argc>1?atoi(argv[1]):12;
  int B=argc>2?atoi(argv[2]):1500;
  int K=argc>3?atoi(argv[3]):4;       // generations
  int J=argc>4?atoi(argv[4]):4;       // streams for improver-making
  int GW=argc>5?atoi(argv[5]):200;     // gate worlds
  int WE=argc>6?atoi(argv[6]):60;      // heldout eval worlds per domain (smaller for speed)
  string out=argc>7?argv[7]:"/root/cain-work/improver2-20261217/results2";
  ensure_dir(out.c_str());
  vector<int> practice={0,1}; vector<int> sealed={2,3,4}; vector<int> all={0,1,2,3,4};
  u64 eval_base=900000; // fresh, disjoint from dev/practice seeds (which use top-bit convention)

  ofstream jl(out+"/raw.jsonl");
  cerr<<"improver2 exp N="<<N<<" B="<<B<<" K="<<K<<" J="<<J<<" GW="<<GW<<" WE="<<WE<<"\n";

  // Per-lineage records
  struct L{u64 seed; 
    double A_last_prac=0,A_last_seal=0,F_last_prac=0,F_last_seal=0; // solver skill
    double CAPA_prac=0,CAPF_prac=0,CAP0_prac=0,CAPH_prac=0,CAPR_prac=0,CAPLONG_prac=0; // improver-making
    double CAPA_seal=0,CAPF_seal=0,CAP0_seal=0,CAPH_seal=0,CAPR_seal=0,CAPLONG_seal=0;
    double short_prac=0,long_prac=0,longctrl_prac=0; // H1 short-vs-long (solver-level, matched)
    double short_seal=0,long_seal=0,longctrl_seal=0;
    int kept_A=0,kept_F=0,kept_CAPA=0,kept_CAPF=0,kept_CAP0=0,kept_CAPH=0,kept_CAPR=0,kept_CAPLONG=0;
  };
  vector<L> Ls;
  for(int li=0;li<N;li++){
    L Lr; Lr.seed=7001+li; cerr<<"lineage "<<Lr.seed<<"\n"<<flush;
    cerr<<" A-chain..."<<flush;
    // Build A-chain (self) and F-chain (original does edits)
    vector<G> A(K+1),Fv(K+1); A[0]=I0(); Fv[0]=I0();
    for(int k=1;k<=K;k++){
      UpRes ar=up(Lr.seed,A[k-1],A[k-1],k,B,GW); A[k]=ar.g; if(ar.ok) Lr.kept_A++;
      jline(jl,"{\"kind\":\"up\",\"seed\":"+to_string(Lr.seed)+",\"arm\":\"A"+to_string(k)+"\",\"by\":\"A"+to_string(k-1)+"\",\"ok\":"+(ar.ok?"true":"false")+",\"gate\":"+to_string(ar.gate)+",\"cpu\":"+to_string(ar.cpu)+"}");
      UpRes fr=(k==1)?ar:up(Lr.seed,I0(),Fv[k-1],k,B,GW); Fv[k]=fr.g; if(k>1 && fr.ok) Lr.kept_F++; if(k==1 && fr.ok) Lr.kept_F++;
      jline(jl,"{\"kind\":\"up\",\"seed\":"+to_string(Lr.seed)+",\"arm\":\"F"+to_string(k)+"\",\"by\":\""+string(k==1?"A0":"I0")+"\",\"ok\":"+(fr.ok?"true":"false")+",\"gate\":"+to_string(fr.gate)+",\"cpu\":"+to_string(fr.cpu)+"}");
    }
    // solver skill of last generation
    auto As=eval_solver(A[K],practice,eval_base+Lr.seed,WE,B,1); Lr.A_last_prac=avg(As);
    auto As2=eval_solver(A[K],sealed,eval_base+Lr.seed,WE,B,1); Lr.A_last_seal=avg(As2);
    auto Fs=eval_solver(Fv[K],practice,eval_base+Lr.seed,WE,B,1); Lr.F_last_prac=avg(Fs);
    auto Fs2=eval_solver(Fv[K],sealed,eval_base+Lr.seed,WE,B,1); Lr.F_last_seal=avg(Fs2);
    // H1 short-vs-long on SOLVER improvement (level 1), matched total B trials.
    // LONG: one improve() call with budget B. SHORT: K rounds of B/K with independent acceptance gate each round.
    // LONG_CTRL: one improve() call with budget B but starting from same initial policy re-evaluated? No - confound was start measured once.
    // Control: LONG_RESTART = best-of-K independent long runs of B/K? No, different budget. 
    // Better control for lucky-start: LONG_MSE = long run but we score baseline as mean of K samples (same total as K short starts). Implement as: long gets B trials; short gets K*(B/K) trials split into K rounds with gate.
    // Also SHORT_NOGATE: K rounds B/K but no gate (always accept last) to isolate gate effect.
    {
      double sl=0,lg=0,ln=0,slS=0,lgS=0,lnS=0; int n=0;
      for(int d:practice){ for(int w=0;w<WE;w++){ u64 ws=eval_base*2000 + Lr.seed*100 + (u64)d*10000 + w;
        auto ql=mk(d,ws); Rng rl(mix(ws,101)); G al=improve(I0(),*ql,B,rl); double gl=ql->heldout(al)-ql->heldout(ql->start());
        // short: K rounds of B/K, gate on GWg small independent check worlds
        auto qs=mk(d,ws); Rng rs(mix(ws,102)); G as=qs->start(); int Bg=max(1,B/K);
        for(int r=0;r<K;r++){ G prop=improve(I0(),*qs,Bg,rs); // gate on fresh worlds
          double gd=0; int GWg=40; for(int gw=0;gw<GWg;gw++){u64 z=mix(mix(ws,700+r),(u64)gw)|1ull<<63; gd+=episode(prop,w&1?1:0,z,Bg,200+r)-episode(as,w&1?1:0,z,Bg,200+r);} gd/=GWg; if(gd>0) as=prop; }
        double gs=qs->heldout(as)-qs->heldout(qs->start());
        // long control: same as long but with K independent restarts of B/K keeping best by same gate (isolates "multiple starts" from "iterative refinement")
        auto qn=mk(d,ws); Rng rn(mix(ws,103)); G an=qn->start(); double bestg=qn->heldout(an);
        for(int r=0;r<K;r++){ G prop=improve(I0(),*qn,Bg,rn); double gv=qn->heldout(prop); if(gv>bestg){bestg=gv; an=prop;} }
        double gn=bestg-qn->heldout(qn->start());
        sl+=gs; lg+=gl; ln+=gn; n++; }
      }
      Lr.short_prac=100*sl/n; Lr.long_prac=100*lg/n; Lr.longctrl_prac=100*ln/n;
      // sealed transfer
      double sl2=0,lg2=0,ln2=0; int n2=0;
      for(int d:sealed){ for(int w=0;w<WE;w++){ u64 ws=eval_base*2000 + Lr.seed*100 + (u64)d*10000 + w;
        auto ql=mk(d,ws); Rng rl(mix(ws,101)); G al=improve(I0(),*ql,B,rl); double gl=ql->heldout(al)-ql->heldout(ql->start());
        auto qs=mk(d,ws); Rng rs(mix(ws,102)); G as=qs->start(); int Bg=max(1,B/K);
        for(int r=0;r<K;r++){ G prop=improve(I0(),*qs,Bg,rs); double gd=0; int GWg=40; for(int gw=0;gw<GWg;gw++){u64 z=mix(mix(ws,700+r),(u64)gw)|1ull<<63; gd+=episode(prop,d,z,Bg,200+r)-episode(as,d,z,Bg,200+r);} gd/=GWg; if(gd>0) as=prop; }
        double gs=qs->heldout(as)-qs->heldout(qs->start());
        auto qn=mk(d,ws); Rng rn(mix(ws,103)); G an=qn->start(); double bestg=qn->heldout(an);
        for(int r=0;r<K;r++){ G prop=improve(I0(),*qn,Bg,rn); double gv=qn->heldout(prop); if(gv>bestg){bestg=gv; an=prop;} }
        double gn=bestg-qn->heldout(qn->start());
        sl2+=gs; lg2+=gl; ln2+=gn; n2++; }
      }
      Lr.short_seal=100*sl2/n2; Lr.long_seal=100*lg2/n2; Lr.longctrl_seal=100*ln2/n2;
      jline(jl,"{\"kind\":\"h1\",\"seed\":"+to_string(Lr.seed)+",\"short_prac\":"+to_string(Lr.short_prac)+",\"long_prac\":"+to_string(Lr.long_prac)+",\"restart_prac\":"+to_string(Lr.longctrl_prac)+",\"short_seal\":"+to_string(Lr.short_seal)+",\"long_seal\":"+to_string(Lr.long_seal)+",\"restart_seal\":"+to_string(Lr.longctrl_seal)+"}");
    }

    // Improver-making (level 2): CAP0 (I0), CAPA (A_K), CAPF (F_K), CAPH (HAND), CAPR (random), CAPLONG (I0 with (K+1)*B)
    auto mkcap=[&](const G&imp,const char*name,int stream,int budget)->pair<double,double>{
      UpRes ur=up(Lr.seed,imp,I0(),stream,budget,GW);
      double p=avg(eval_solver(ur.g,practice,eval_base+Lr.seed*7+stream,WE,B,10));
      double s=avg(eval_solver(ur.g,sealed,eval_base+Lr.seed*7+stream,WE,B,10));
      jline(jl,string("{\"kind\":\"cap\",\"seed\":")+to_string(Lr.seed)+",\"arm\":\""+name+"\",\"stream\":"+to_string(stream)+",\"ok\":"+(ur.ok?"true":"false")+",\"gate\":"+to_string(ur.gate)+",\"prac\":"+to_string(p)+",\"seal\":"+to_string(s)+",\"cpu\":"+to_string(ur.cpu)+"}");
      return {p,s};
    };
    // average over J streams (matched)
    auto avgcap=[&](const G&imp,const char*name,int budget,int&kept)->pair<double,double>{double p=0,s=0; for(int j=0;j<J;j++){auto r=mkcap(imp,name,100+j,budget); p+=r.first; s+=r.second;} return {p/J,s/J}; };
    // track kept counts via separate calls? easier inline
    for(int j=0;j<J;j++){ auto r=mkcap(I0(),"CAP0",100+j,B); Lr.CAP0_prac+=r.first/J; Lr.CAP0_seal+=r.second/J; }
    for(int j=0;j<J;j++){ auto r=mkcap(A[K],"CAPA",100+j,B); Lr.CAPA_prac+=r.first/J; Lr.CAPA_seal+=r.second/J; }
    for(int j=0;j<J;j++){ auto r=mkcap(Fv[K],"CAPF",100+j,B); Lr.CAPF_prac+=r.first/J; Lr.CAPF_seal+=r.second/J; }
    for(int j=0;j<J;j++){ auto r=mkcap(HAND(),"CAPH",100+j,B); Lr.CAPH_prac+=r.first/J; Lr.CAPH_seal+=r.second/J; }
    { G R=prog({{RESET,1},{EVAL,.5},{KEEP,0}},8,0); for(int j=0;j<J;j++){ auto r=mkcap(R,"CAPR",100+j,B); Lr.CAPR_prac+=r.first/J; Lr.CAPR_seal+=r.second/J; } }
    for(int j=0;j<J;j++){ auto r=mkcap(I0(),"CAPLONG",100+j,(K+1)*B); Lr.CAPLONG_prac+=r.first/J; Lr.CAPLONG_seal+=r.second/J; }

    jline(jl,"{\"kind\":\"lineage\",\"seed\":"+to_string(Lr.seed)+",\"A_prac\":"+to_string(Lr.A_last_prac)+",\"A_seal\":"+to_string(Lr.A_last_seal)+",\"F_prac\":"+to_string(Lr.F_last_prac)+",\"F_seal\":"+to_string(Lr.F_last_seal)+",\"CAP0_prac\":"+to_string(Lr.CAP0_prac)+",\"CAPA_prac\":"+to_string(Lr.CAPA_prac)+",\"CAPF_prac\":"+to_string(Lr.CAPF_prac)+",\"CAPH_prac\":"+to_string(Lr.CAPH_prac)+",\"CAPR_prac\":"+to_string(Lr.CAPR_prac)+",\"CAPLONG_prac\":"+to_string(Lr.CAPLONG_prac)+",\"CAP0_seal\":"+to_string(Lr.CAP0_seal)+",\"CAPA_seal\":"+to_string(Lr.CAPA_seal)+",\"CAPF_seal\":"+to_string(Lr.CAPF_seal)+"}");
    Ls.push_back(Lr);
  }
  jl.close();

  // Aggregate report
  auto diff=[&](auto fn){vector<double>x; for(auto&L:Ls) x.push_back(fn(L)); return agg(x);};
  ofstream outp(out+"/report.txt");
  auto pr=[&](string name,Agg a,double pass){outp<<name<<": mean "<<a.mean<<" sd "<<a.sd<<" 95%["<<a.lo<<","<<a.hi<<"] n="<<a.n<<" pass>="<<pass<<"  sign_p="<<sign_p(vector<double>())<<"\n"; };
  // compute p-values properly
  auto pval=[&](auto fn){vector<double>x; for(auto&L:Ls) x.push_back(fn(L)); return sign_p(x);};
  auto report=[&](string name,auto fn,double pass){
    vector<double>x; for(auto&L:Ls) x.push_back(fn(L)); Agg a=agg(x); double p=pval(fn);
    bool ok=(p<0.05 && a.mean>=pass);
    outp<<(ok?"SUPPORTED  ":"NOT SUPP.  ")<<name<<": mean "<<fixed<<setprecision(3)<<a.mean<<" ["<<a.lo<<","<<a.hi<<"] sd "<<a.sd<<" p="<<p<<" pass="<<pass<<" n="<<a.n<<"\n";
    cout<<(ok?"SUPPORTED  ":"NOT SUPP.  ")<<name<<": mean "<<fixed<<setprecision(3)<<a.mean<<" ["<<a.lo<<","<<a.hi<<"] sd "<<a.sd<<" p="<<p<<" pass="<<pass<<"\n";
  };
  outp<<"IMPROVER-2 EXPERIMENT (bounded numeric policy domain)\n";
  outp<<"N="<<N<<" B="<<B<<" K="<<K<<" J="<<J<<" GW="<<GW<<" WE="<<WE<<" eval_base="<<eval_base<<"\n";
  outp<<"AGI: NOT ESTABLISHED. RSI: EXPERIMENTAL. LEVEL E: NOT ESTABLISHED.\n\n";
  cout<<"=== IMPROVER-2 RESULTS ===\n";
  report("H1_short_minus_long_prac", [&](auto&L){return L.short_prac-L.long_prac;}, 0.5);
  report("H1_short_minus_restart_prac", [&](auto&L){return L.short_prac-L.longctrl_prac;}, 0.5);
  report("H1_short_minus_long_seal", [&](auto&L){return L.short_seal-L.long_seal;}, 0.5);
  report("H2_A_minus_F_solver_prac(P2-like)", [&](auto&L){return 100*(L.A_last_prac-L.F_last_prac);}, 0.5);
  report("H2_A_minus_F_solver_seal", [&](auto&L){return 100*(L.A_last_seal-L.F_last_seal);}, 0.5);
  report("P1_CAPA_minus_CAP0_prac", [&](auto&L){return 100*(L.CAPA_prac-L.CAP0_prac);}, 1.0);
  report("P2_CAPA_minus_CAPF_prac(causal self)", [&](auto&L){return 100*(L.CAPA_prac-L.CAPF_prac);}, 0.5);
  report("S6_CAPA_minus_CAPLONG_prac", [&](auto&L){return 100*(L.CAPA_prac-L.CAPLONG_prac);}, 0.0);
  report("C1_CAPH_minus_CAP0_prac(gate)", [&](auto&L){return 100*(L.CAPH_prac-L.CAP0_prac);}, 1.0);
  report("CAPA_minus_CAPR_prac(vs random)", [&](auto&L){return 100*(L.CAPA_prac-L.CAPR_prac);}, 0.0);
  report("P1_CAPA_minus_CAP0_seal", [&](auto&L){return 100*(L.CAPA_seal-L.CAP0_seal);}, 0.5);
  report("P2_CAPA_minus_CAPF_seal", [&](auto&L){return 100*(L.CAPA_seal-L.CAPF_seal);}, 0.5);
  outp<<"\nMeans (pp gain units where noted):\n";
  outp<<"A_last_prac="<<agg([&]{vector<double>x;for(auto&L:Ls)x.push_back(100*L.A_last_prac);return x;}()).mean<<"\n";
  outp<<"F_last_prac="<<agg([&]{vector<double>x;for(auto&L:Ls)x.push_back(100*L.F_last_prac);return x;}()).mean<<"\n";
  outp<<"CAP0_prac="<<agg([&]{vector<double>x;for(auto&L:Ls)x.push_back(100*L.CAP0_prac);return x;}()).mean<<"\n";
  outp<<"CAPA_prac="<<agg([&]{vector<double>x;for(auto&L:Ls)x.push_back(100*L.CAPA_prac);return x;}()).mean<<"\n";
  outp<<"CAPF_prac="<<agg([&]{vector<double>x;for(auto&L:Ls)x.push_back(100*L.CAPF_prac);return x;}()).mean<<"\n";
  outp<<"CAPH_prac="<<agg([&]{vector<double>x;for(auto&L:Ls)x.push_back(100*L.CAPH_prac);return x;}()).mean<<"\n";
  outp<<"CAPLONG_prac="<<agg([&]{vector<double>x;for(auto&L:Ls)x.push_back(100*L.CAPLONG_prac);return x;}()).mean<<"\n";
  outp<<"short_prac="<<agg([&]{vector<double>x;for(auto&L:Ls)x.push_back(L.short_prac);return x;}()).mean<<"\n";
  outp<<"long_prac="<<agg([&]{vector<double>x;for(auto&L:Ls)x.push_back(L.long_prac);return x;}()).mean<<"\n";
  outp<<"restart_prac="<<agg([&]{vector<double>x;for(auto&L:Ls)x.push_back(L.longctrl_prac);return x;}()).mean<<"\n";
  outp.close();
  cerr<<"done. report: "<<out<<"/report.txt\n";
  return 0;
}
