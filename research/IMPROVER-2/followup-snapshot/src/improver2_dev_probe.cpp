// IMPROVER-2: recursive improvement experiment harness.
// All artifacts share numeric policy representation; an improver can improve another improver.
#include "meta.h"
#include <array>
#include <memory>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <string>
#include <cmath>
#include <cstdint>
using namespace std;

static G edits(G g,u64 seed,int k){Rng r(seed);for(int i=0;i<k;i++)g[r.n((int)g.size())]=cl(r.u());return g;}
static double meanv(const vector<double>&v){double s=0;for(double x:v)s+=x;return s/(double)v.size();}
static double stdev(const vector<double>&v){if(v.size()<2)return 0;double m=meanv(v),s=0;for(double x:v)s+=(x-m)*(x-m);return sqrt(s/(v.size()-1));}
struct Pair{double a,b;};

// One evaluator track: frozen seed base + run stream.
static Pair eval_track(const G&imp,int d,u64 base,int W,int B,int run){vector<double>x,y;for(int w=0;w<W;w++){x.push_back(episode(imp,d,base*1000+w,B,run));y.push_back(episode(imp,d,base*1000+w,B,run+100));}return {meanv(x),meanv(y)};}

// H1 short-round vs long-run at matched trials
static Pair short_round(const G&P,Problem&q,Rng&r,int total,int parts){G a=q.start();int per=total/parts;for(int i=0;i<parts;i++)a=improve(P,q,per,r);return {q.heldout(a)-q.heldout(q.start()),0};}

// Self-directed improvement: improver improves its own policy on Meta practice worlds.
static G self_improve(const G&I2,u64 seed,int budget){Meta m(I2,budget/10);Rng r(seed);return improve(I2,m,budget,r);}

int main(int argc,char**argv){
 int W = argc>1?atoi(argv[1]):16;
 int B = argc>2?atoi(argv[2]):500;
 u64 base = argc>3?strtoull(argv[3],0,10):7001;
 printf("{\"study\":\"improver2\",\"W\":%d,\"B\":%d,\"base\":%llu,\"status\":\"AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED\"}\n",W,B,(unsigned long long)base);

 // Freeze lineages
 G g0=I0(); G g2=HAND(); G g3=self_improve(g2,mix(base,999),B);
 G I0man=edits(g0,mix(base,1),IDIM/2);
 G I2non=edits(g2,mix(base,2),IDIM/2);
 printf("{\"kind\":\"lineage\",\"arm\":\"I0\",\"policy\":\"%s\"}\n",show(g0).c_str());
 printf("{\"kind\":\"lineage\",\"arm\":\"I2\",\"policy\":\"%s\"}\n",show(g2).c_str());
 printf("{\"kind\":\"lineage\",\"arm\":\"I3\",\"policy\":\"%s\"}\n",show(g3).c_str());

 // H1 short rounds vs long: 5x100 vs 1x500 on fresh worlds; also compare paired scorer
 for(int d=0;d<=2;d++){
   for(int w=0;w<W;w++){
     u64 s=base*1000+w; Rng r1(mix(s,11)),r2(mix(s,12));
     unique_ptr<Problem> q1=mk(d,s),q2=mk(d,s);
     G a1=improve(g0,*q1,B,r1); // long
     G a2=q2->start();for(int k=0;k<5;k++)a2=improve(g0,*q2,B/5,r2); // short, matched B
     printf("{\"kind\":\"short_round\",\"dom\":%d,\"seed\":%llu,\"long\":%.6f,\"short\":%.6f,\"diff\":%.6f}\n",d,(unsigned long long)s,
       q1->heldout(a1)-q1->heldout(q1->start()), q2->heldout(a2)-q2->heldout(q2->start()),
       (q2->heldout(a2)-q2->heldout(q2->start()))-(q1->heldout(a1)-q1->heldout(q1->start())));
   }
 }

 // H2/H3/H4: all arms on heldout solver worlds + protected transfer
 struct Arm{G g;const char*name;}; Arm arms[]={{g0,"A_I0"},{I0man,"B_I0_MANUAL"},{g2,"C_I2"},{g3,"D_I3_SELF"},{I2non,"E_I2_NON"}};
 for(auto&a:arms){
   for(int d=0;d<=4;d++){
     Pair p=eval_track(a.g,d,base+100+d,W,B,1); // track 1
     Pair q=eval_track(a.g,d,base+500+d,W,B,7); // track 2 (independent)
     printf("{\"kind\":\"arm\",\"arm\":\"%s\",\"dom\":%d,\"t1\":%.6f,\"t1b\":%.6f,\"t2\":%.6f,\"t2b\":%.6f}\n",a.name,d,p.a,p.b,q.a,q.b);
   }
 }

 // Generational compounding (self-directed chain 0..3)
 for(int g=0;g<=3;g++){
   G gg=g0;if(g==1)gg=g2;else if(g==2)gg=g3;else if(g==3)gg=self_improve(g3,mix(base,777),B);
   for(int d=0;d<=4;d++){
     Pair p=eval_track(gg,d,base+200+d,W,B,3);
     printf("{\"kind\":\"gen\",\"gen\":%d,\"dom\":%d,\"t1\":%.6f,\"t1b\":%.6f}\n",g,d,p.a,p.b);
   }
 }
 return 0;
}
