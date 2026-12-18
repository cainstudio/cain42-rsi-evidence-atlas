// How noisy is one practice episode, and does comparing two improvers on the SAME worlds help? Development seeds only.
#include "meta.h"
int main(){G a,b;vector<G>g={I0(),HAND()};Rng r(88001);const G base=I0();for(int i=0;i<4;i++){G x=base;for(int k=0;k<2;k++)x[r.n(IDIM)]=r.u();g.push_back(x);} // four ordinary two-number edits of I0
 const int W=160;vector<vector<double>>e(g.size()),f(g.size());
 for(size_t i=0;i<g.size();i++)for(int w=0;w<W;w++){u64 z=mix(88002,w)|1ull<<63,y=mix(88003+i,w)|1ull<<63;e[i].push_back(100*episode(g[i],w&1,z,500,1));f[i].push_back(100*episode(g[i],w&1,y,500,1));}
 auto sd=[&](const vector<double>&v){double m=avg(v),s=0;for(double x:v)s+=(x-m)*(x-m);return sqrt(s/(v.size()-1));};
 for(size_t i=0;i<g.size();i++){vector<double>p,q;for(int w=0;w<W;w++){p.push_back(e[i][w]-e[0][w]);q.push_back(f[i][w]-f[0][w]);}
  printf("g%zu mean %.2f sd one episode %.2f | against I0: diff %.2f  sd same worlds %.2f  sd different worlds %.2f  episodes per side to see 1 point at 2 se: same %.0f different %.0f\n",i,avg(e[i]),sd(e[i]),avg(p),sd(p),sd(q),4*sd(p)*sd(p),4*sd(q)*sd(q));fflush(stdout);}}
