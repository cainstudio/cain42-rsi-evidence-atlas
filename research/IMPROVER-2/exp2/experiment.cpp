#include "meta.h"
#include <chrono>
#include <cstdio>
#include <cmath>
#include <vector>
#include <string>
#include <algorithm>
#include <cassert>
using namespace std;
using clk=chrono::high_resolution_clock;
static double now_s(){static auto t0=clk::now();return chrono::duration<double>(clk::now()-t0).count();}

struct Stat{double m=0,lo=0,hi=0,sd=0;int n=0;};
static Stat boot95(const vector<double>&v){
  Stat s; s.n=(int)v.size(); if(v.empty())return s;
  double sum=0; for(double x:v)sum+=x; s.m=sum/v.size();
  double ss=0; for(double x:v)ss+=(x-s.m)*(x-s.m); s.sd=v.size()>1?sqrt(ss/(v.size()-1)):0;
  Rng r(12345); vector<double> bs; bs.reserve(4000);
  for(int b=0;b<4000;b++){double t=0; for(size_t i=0;i<v.size();i++) t+=v[r.n((int)v.size())]; bs.push_back(t/v.size());}
  sort(bs.begin(),bs.end()); s.lo=bs[(int)(0.025*bs.size())]; s.hi=bs[min((int)bs.size()-1,(int)(0.975*bs.size()))]; return s;
}
static double sign_p_two(const vector<double>&v){
  int n=(int)v.size(); if(!n) return 1.0; double obs=0; for(double x:v) obs+=x; obs=fabs(obs);
  if(n<=20){ int cnt=0,total=1<<n; for(int msk=0;msk<total;msk++){double s=0; for(int i=0;i<n;i++) s+= (msk&(1<<i))?v[i]:-v[i]; if(fabs(s)+1e-12>=obs) cnt++; } return (double)cnt/total; }
  Rng r(99); int ge=0,N=20000; for(int k=0;k<N;k++){double s=0; for(double x:v) s+= (r.u()<0.5)?x:-x; if(fabs(s)+1e-12>=obs) ge++; } return (double)(ge+1)/(N+1);
}
static double meanv(const vector<double>&v){double s=0;for(double x:v)s+=x;return v.empty()?0:s/v.size();}
static void Pstat(const char*name,const vector<double>&v){ Stat s=boot95(v); printf("%s n=%d mean=%+.4f sd=%.4f ci95=[%+.4f,%+.4f] p_sign=%.4f\n",name,s.n,s.m,s.sd,s.lo,s.hi,sign_p_two(v)); fflush(stdout); }

static double qscore(const G&g,int d,u64 worldSeed,int B,int run){ return 100.0*episode(g,d,worldSeed,B,run); }
static G rand_edit(const G&base,u64 seed,int k){Rng r(seed); G g=base; for(int i=0;i<k;i++) g[r.n((int)g.size())]=cl(r.u()); return g;}

struct FixedStart:Problem{Problem&inner;G s0;FixedStart(Problem&p,const G&s):inner(p),s0(s){} int dim()override{return inner.dim();} G start()override{return s0;} void trials(const G&g,Rng&r,int n,vector<double>&o)override{inner.trials(g,r,n,o);} double heldout(const G&g)override{return inner.heldout(g);} };

static G long_run(const G&improver, Problem&q,int B,u64 seed){ Rng r(seed); return improve(improver,q,B,r); }
static G short_seq(const G&improver, Problem&q,int B,int k,u64 seed){
  Rng r(seed); G a=q.start(); int per=B/k;
  for(int i=0;i<k;i++){ FixedStart fs(q,a); a=improve(improver,fs,per,r); }
  return a;
}
static G short_checked(const G&improver, Problem&q,int B,int k,u64 seed,int &checks){
  Rng r(seed); G a=q.start(); int per=B/k; checks=0;
  for(int i=0;i<k;i++){ FixedStart fs(q,a); G cand=improve(improver,fs,per,r); checks++; double sa=q.heldout(a), sc=q.heldout(cand); if(sc>=sa) a=cand; }
  return a;
}
// matches short_seq extra internal start-evals: k rounds => (k-1)*startEval extra trials consumed by improve() start sampling
static G long_matched(const G&improver, Problem&q,int B,int k,int startEval,u64 seed){ Rng r(seed); return improve(improver,q,B + (k-1)*startEval, r, nullptr, startEval); }

struct Meta2:Problem{G x;int Binner;int domLo,domHi; Meta2(G s,int b,int lo=0,int hi=1):x(s),Binner(b),domLo(lo),domHi(hi){} int dim()override{return IDIM;} G start()override{return x;}
 void trials(const G&g,Rng&r,int n,vector<double>&o)override{o.clear();for(int i=0;i<n;i++){u64 s=r.next()|1ull<<63; int d=domLo + r.n(domHi-domLo+1); o.push_back(episode(g,d,s,Binner,1));}} double heldout(const G&)override{return 0;} };

static G self_directed(const G&improver, int metaBudget, int innerB, u64 seed){
  Meta2 m(improver, innerB, 0,1); Rng r(seed); return improve(improver,m,metaBudget,r);
}
static G random_search_meta(const G&start, int metaBudget, int innerB, u64 seed){
  Meta2 m(start, innerB, 0,1); Rng r(seed); G best=start;
  vector<double> ys; int k0=min(metaBudget,8); m.trials(best,r,k0,ys); double bestS=meanv(ys); int left=metaBudget-k0; int per=8;
  while(left>0){ G cand=rand_edit(best,r.next(), 1 + r.n(4)); int k=min(per,left); ys.clear(); m.trials(cand,r,k,ys); double sc=meanv(ys); left-=k; if(sc>bestS){bestS=sc; best=cand;} }
  return best;
}
static G hill_meta(const G&start, int metaBudget, int innerB, u64 seed){
  Meta2 m(start, innerB, 0,1); Rng r(seed); G cur=start; vector<double> ys;
  int k0=min(metaBudget,8); m.trials(cur,r,k0,ys); double curS=meanv(ys); int left=metaBudget-k0; int per=8;
  while(left>0){ G cand=rand_edit(cur,r.next(),1); int k=min(per,left); ys.clear(); m.trials(cand,r,k,ys); double sc=meanv(ys); left-=k; if(sc>=curS){cur=cand; curS=sc;} }
  return cur;
}

static void line(const char*name){ printf("\n=== %s ===\n",name); fflush(stdout); }

int main(int argc,char**argv){
  int W = argc>1?atoi(argv[1]):12;
  int B = argc>2?atoi(argv[2]):500;
  u64 base = argc>3?strtoull(argv[3],0,10):9001;
  printf("{\"study\":\"IMPROVER-2\",\"W\":%d,\"B\":%d,\"base\":%llu}\n",W,B,(unsigned long long)base);
  printf("AGI: NOT ESTABLISHED  RSI: EXPERIMENTAL  LEVEL E: NOT ESTABLISHED\n");
  printf("Baselines: I0 (original, IMPROVER-1) and HAND (manual stronger improver, IMPROVER-1 reference) from v2/meta.h\n");
  G g0=I0(); G g2=HAND();
  printf("I0  = %s\n", show(g0).c_str());
  printf("HAND= %s\n", show(g2).c_str());
  fflush(stdout);

  line("PART 1: SHORT ROUNDS vs LONG (solver improvement, 5 rounds, fresh worlds)");
  printf("Controls: long_matched adds (k-1)*startEval trials to equalize short_seq extra internal start evals.\n");
  printf("short_checked uses heldout acceptance (evaluator cost) counted separately.\n");
  for(int d=0;d<=2;d++){
    vector<double> dLong,dShort,dShortChk,dLongMatched,dShortMinusLong,dShortChkMinusLong,dShortMinusLongMatched;
    int totalChecks=0;
    for(int w=0;w<W;w++){
      u64 ws = mix(base*1000 + (u64)d*100000 + w, 77);
      { unique_ptr<Problem> q=mk(d,ws); G a=long_run(g0,*q,B,mix(ws,1)); dLong.push_back(100.0*(q->heldout(a)-q->heldout(q->start()))); }
      { unique_ptr<Problem> q=mk(d,ws); G a=short_seq(g0,*q,B,5,mix(ws,2)); dShort.push_back(100.0*(q->heldout(a)-q->heldout(q->start()))); }
      { unique_ptr<Problem> q=mk(d,ws); int ck=0; G a=short_checked(g0,*q,B,5,mix(ws,3),ck); totalChecks+=ck; dShortChk.push_back(100.0*(q->heldout(a)-q->heldout(q->start()))); }
      { unique_ptr<Problem> q=mk(d,ws); G a=long_matched(g0,*q,B,5,8,mix(ws,4)); dLongMatched.push_back(100.0*(q->heldout(a)-q->heldout(q->start()))); }
      dShortMinusLong.push_back(dShort.back()-dLong.back());
      dShortChkMinusLong.push_back(dShortChk.back()-dLong.back());
      dShortMinusLongMatched.push_back(dShort.back()-dLongMatched.back());
    }
    printf("domain %d\n",d);
    Pstat("  long(B)             ", dLong);
    Pstat("  short_seq(5xB/5)    ", dShort);
    Pstat("  short_checked(5x)   ", dShortChk);
    Pstat("  long_matched(B+32)  ", dLongMatched);
    Pstat("  delta short-long    ", dShortMinusLong);
    Pstat("  delta shortChk-long ", dShortChkMinusLong);
    Pstat("  delta short-longM   ", dShortMinusLongMatched);
    printf("  heldout checks used by short_checked: %d (eval cost, separate from practice trials)\n", totalChecks);
  }

  line("PART 2: CAUSAL ATTRIBUTION (improve the improver policy)");
  int Mmeta = 40; int Binner = 200;
  printf("metaBudget=%d innerB=%d (each meta trial = one solver episode on domain 0/1)\n", Mmeta, Binner);
  G I0_hill = hill_meta(g0, Mmeta, Binner, mix(base,101));
  G I0_rand = random_search_meta(g0, Mmeta, Binner, mix(base,102));
  G I2_self = self_directed(g2, Mmeta, Binner, mix(base,201));
  G I2_hill = hill_meta(g2, Mmeta, Binner, mix(base,202));
  G I2_rand = random_search_meta(g2, Mmeta, Binner, mix(base,203));
  printf("I0_hill = %s\n", show(I0_hill).c_str());
  printf("I0_rand = %s\n", show(I0_rand).c_str());
  printf("I2_self = %s\n", show(I2_self).c_str());
  printf("I2_hill = %s\n", show(I2_hill).c_str());
  printf("I2_rand = %s\n", show(I2_rand).c_str());

  struct Arm{G g; const char*name;};
  vector<Arm> arms = {{g0,"A_I0"},{I0_hill,"B_I0_HILL"},{I0_rand,"C_I0_RAND"},{g2,"D_I2_HAND"},{I2_self,"E_I2_SELF"},{I2_hill,"F_I2_HILL"},{I2_rand,"G_I2_RAND"}};
  for(int d=0;d<=4;d++){
    printf("\n-- domain %d (fresh worlds) --\n",d);
    for(auto &a:arms){
      vector<double> v;
      for(int w=0;w<W;w++){ u64 ws=mix(base*2000 + (u64)d*100000 + w, 333); v.push_back(qscore(a.g,d,ws,B,5)); }
      Stat s=boot95(v);
      printf("  %-12s mean=%+.3f sd=%.3f ci95=[%+.3f,%+.3f]\n",a.name,s.m,s.sd,s.lo,s.hi);
    }
  }
  line("PART 2b: paired causal deltas (avg solver-gain pp, domains 0-2)");
  auto evalArmAvg = [&](const G&g,int widx){
    double s=0; for(int d=0;d<=2;d++){ u64 ws=mix(base*2000 + (u64)d*100000 + widx, 333); s+=qscore(g,d,ws,B,5); } return s/3.0;
  };
  auto addDelta=[&](const char*name,const G&a,const G&b){
    vector<double> v; for(int w=0;w<W;w++) v.push_back(evalArmAvg(a,w)-evalArmAvg(b,w)); Pstat(name,v);
  };
  addDelta("D_HAND - A_I0 (hand-designed stronger improver)", g2, g0);
  addDelta("E_SELF - D_HAND (self-directed change to HAND)", I2_self, g2);
  addDelta("F_HILL - D_HAND (hill meta change to HAND)", I2_hill, g2);
  addDelta("G_RAND - D_HAND (random meta change to HAND)", I2_rand, g2);
  addDelta("E_SELF - F_HILL (self vs non-self hill, matched)", I2_self, I2_hill);
  addDelta("E_SELF - G_RAND (self vs random, matched)", I2_self, I2_rand);
  addDelta("B_I0_HILL - A_I0 (ordinary meta improves I0?)", I0_hill, g0);
  addDelta("E_SELF - A_I0", I2_self, g0);

  line("PART 3: SUCCESSOR (maker improver produces better improver from I0 start)");
  printf("Each maker applies improve() to meta-problem(start=I0) with budget Mmeta=%d, innerB=%d\n",Mmeta,Binner);
  struct Prod{const char*maker; G product;};
  vector<Prod> prods;
  auto makeProd=[&](const char*name,const G&maker){ Meta2 m(g0,Binner,0,1); Rng r(mix(base, (u64)name[0]*131 + (u64)name[1])); G p=improve(maker,m,Mmeta,r); printf("product by %-12s = %s\n",name,show(p).c_str()); prods.push_back({name,p}); };
  makeProd("A_I0", g0); makeProd("D_HAND", g2); makeProd("E_SELF", I2_self); makeProd("F_HILL", I2_hill); makeProd("G_RAND", I2_rand);
  for(int d=0;d<=4;d++){
    printf("\n-- product quality on domain %d --\n",d);
    for(auto &p:prods){
      vector<double> v; for(int w=0;w<W;w++){ u64 ws=mix(base*3000 + (u64)d*100000 + w, 555); v.push_back(qscore(p.product,d,ws,B,7)); }
      Stat s=boot95(v); printf("  maker=%-12s mean=%+.3f sd=%.3f ci95=[%+.3f,%+.3f]\n",p.maker,s.m,s.sd,s.lo,s.hi);
    }
  }
  line("PART 3b: paired product deltas (avg domains 0-2)");
  auto evalProdAvg=[&](const G&g,int widx){ double s=0; for(int d=0;d<=2;d++){ u64 ws=mix(base*3000 + (u64)d*100000 + widx, 555); s+=qscore(g,d,ws,B,7);} return s/3.0; };
  auto findP=[&](const char*n)->const G&{ for(auto&p:prods) if(string(p.maker)==n) return p.product; return prods[0].product; };
  auto addProdDelta=[&](const char*name,const char*a,const char*b){ vector<double> v; for(int w=0;w<W;w++) v.push_back(evalProdAvg(findP(a),w)-evalProdAvg(findP(b),w)); Pstat(name,v); };
  addProdDelta("PROD(D_HAND)-PROD(A_I0)", "D_HAND", "A_I0");
  addProdDelta("PROD(E_SELF)-PROD(D_HAND)", "E_SELF", "D_HAND");
  addProdDelta("PROD(E_SELF)-PROD(F_HILL)", "E_SELF", "F_HILL");
  addProdDelta("PROD(F_HILL)-PROD(D_HAND)", "F_HILL", "D_HAND");
  addProdDelta("PROD(E_SELF)-PROD(A_I0)", "E_SELF", "A_I0");

  line("PART 4: GENERATIONAL COMPOUNDING (G0=I0, G1=HAND, G2=self-from-G1, G3=self-from-G2)");
  vector<G> gens = {g0, g2, I2_self};
  G g3 = self_directed(gens[2], Mmeta, Binner, mix(base,301));
  gens.push_back(g3);
  printf("G0 = %s\n",show(gens[0]).c_str());
  printf("G1 = %s\n",show(gens[1]).c_str());
  printf("G2 = %s\n",show(gens[2]).c_str());
  printf("G3 = %s\n",show(gens[3]).c_str());
  for(int gi=0;gi<(int)gens.size();gi++){
    vector<double> v; for(int w=0;w<W;w++) v.push_back(evalArmAvg(gens[gi],w));
    string nm = string("G")+char('0'+gi)+"_solver_gain"; Pstat(nm.c_str(), v);
  }
  for(int gi=0;gi+1<(int)gens.size();gi++){
    vector<double> v; for(int w=0;w<W;w++) v.push_back(evalArmAvg(gens[gi+1],w)-evalArmAvg(gens[gi],w));
    string nm = string("G")+char('0'+gi+1)+"-G"+char('0'+gi); Pstat(nm.c_str(), v);
  }

  line("PART 5: ECONOMICS");
  auto timeIt=[&](const char*name, auto fn){
    double t0=now_s(); fn(); double t1=now_s(); printf("%s wall_s=%.3f\n",name,t1-t0); fflush(stdout);
  };
  timeIt("one long solver improve (B=500)", [&](){ unique_ptr<Problem> q=mk(0,mix(base,900)); volatile G g=long_run(g0,*q,B,mix(base,901)); (void)g; });
  timeIt("one 5-round short_seq (B=500)", [&](){ unique_ptr<Problem> q=mk(0,mix(base,902)); volatile G g=short_seq(g0,*q,B,5,mix(base,903)); (void)g; });
  timeIt("one self_directed meta (M=40,inner=200)", [&](){ volatile G g=self_directed(g2,Mmeta,Binner,mix(base,904)); (void)g; });
  timeIt("one hill_meta (M=40,inner=200)", [&](){ volatile G g=hill_meta(g2,Mmeta,Binner,mix(base,905)); (void)g; });

  printf("\n=== SUMMARY ===\n");
  printf("Fresh seeds base=%llu, W=%d. No thresholds changed post-hoc.\n",(unsigned long long)base,W);
  printf("Caveats: toy numeric-policy domain; single-machine; same-model/session authorship; no external replication; small N.\n");
  printf("AGI: NOT ESTABLISHED  RSI: EXPERIMENTAL  LEVEL E: NOT ESTABLISHED\n");
  printf("elapsed_s=%.2f\n",now_s());
  return 0;
}
