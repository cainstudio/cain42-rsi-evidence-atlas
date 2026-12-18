// Level 2: who makes the best improver, starting from I0, at equal practice? Cost unit: tasks. A practice episode = 500 trials + 2 x HT held-out tasks.
// usage: level2 TASKS HT PRODUCTS WORLDS ONLY
#include "meta.h"
static double shortheld(World&q,const G&g,int n){Rng r(mix(q.seed,999));vector<double>o;q.trials(g,r,n,o);return avg(o);}
static double pep(const G&g,int d,u64 s,int B,int HT){World q(d,s,NS);Rng r(mix(s,1));G a=improve(g,q,B,r);return shortheld(q,a,HT)-shortheld(q,q.start(),HT);}
struct M2:Problem{G x;int B,HT;M2(G s,int b,int h):x(s),B(b),HT(h){} int dim()override{return IDIM;} G start()override{return x;}
 void trials(const G&g,Rng&r,int n,vector<double>&o)override{o.clear();for(int i=0;i<n;i++){u64 s=r.next()|1ull<<63;o.push_back(pep(g,r.n(2),s,B,HT));}} double heldout(const G&)override{return 0;}};
int main(int c,char**v){int T=atoi(v[1]),HT=atoi(v[2]),n=atoi(v[3]),W=atoi(v[4]),only=atoi(v[5]);int m=T/(500+2*HT);
 vector<pair<const char*,G>>g={{"I0",I0()},{"HAND",HAND()},{"rand+keep",prog({{RESET,1},{EVAL,.35},{KEEP,0}},64,0)},
 {"mix cap24",prog({{MIX,.3},{TWEAKK,.3},{EVAL,.35},{KEEP,0}},24,.3)},{"mix cap48 ev4",prog({{MIX,.3},{TWEAKK,.3},{EVAL,.22},{KEEP,0}},48,.5)},{"mix+reset cap24",prog({{MIX,.4},{RESET,.35},{EVAL,.35},{KEEP,0},{RECHECK,.35}},24,.5)}};
 for(size_t i=0;i<g.size();i++){if(only>=0&&(int)i!=only)continue;vector<double>s;clock_t t=clock();string best;double bs=-1;
  for(int j=0;j<n;j++){M2 q(I0(),500,HT);Rng r(mix(88200,j));G y=improve(g[i].second,q,m,r);vector<double>e;for(int w=0;w<W;w++)e.push_back(100*episode(y,w&1,mix(mix(88201,j),w)|1ull<<63,500,3));double a=avg(e);s.push_back(a);if(a>bs){bs=a;best=show(y);}}
  double a=avg(s),x=0;for(double e:s)x+=(e-a)*(e-a);printf("%-16s tasks=%d HT=%d episodes=%d products=%d quality of product %.2f (se %.2f, sd %.2f) cpu/product %.1f best %.1f: %s\n",g[i].first,T,HT,m,n,a,sqrt(x/(n-1)/n),sqrt(x/(n-1)),double(clock()-t)/CLOCKS_PER_SEC/n,bs,best.c_str());fflush(stdout);}}
