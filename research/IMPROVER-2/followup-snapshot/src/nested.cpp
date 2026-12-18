// Can skill at improving IMPROVERS be measured cheaply? Level-2 score of g: g upgrades I0 with m episodes; the product is then scored at improving solvers.
// Reports spread between repeat upgrades (luck of the upgrade) and spread from scoring each product on W worlds, for I0 and HAND. Development seeds only.
#include "meta.h"
int main(int c,char**v){int m=atoi(v[1]),n=atoi(v[2]),W=40;vector<pair<const char*,G>>g={{"I0",I0()},{"HAND",HAND()}};
 for(auto&p:g){vector<double>s;double in=0;clock_t t=clock();for(int j=0;j<n;j++){Meta q(I0(),500);Rng r(mix(88100,j));G y=improve(p.second,q,m,r);vector<double>d;for(int w=0;w<W;w++){u64 z=mix(mix(88101,j),w)|1ull<<63;d.push_back(100*(episode(y,w&1,z,500,3)-episode(I0(),w&1,z,500,3)));}
   double a=avg(d),x=0;for(double e:d)x+=(e-a)*(e-a);in+=x/(W-1)/W/n;s.push_back(a);}
  double a=avg(s),x=0;for(double e:s)x+=(e-a)*(e-a);x/=n-1;printf("%s m=%d products=%d gain over I0 %.2f  sd of product scores %.2f  of which scoring noise %.2f  cpu per product %.2f\n",p.first,m,n,a,sqrt(x),sqrt(in),double(clock()-t)/CLOCKS_PER_SEC/n);fflush(stdout);}}
