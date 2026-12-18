// ROUNDS-1: do many short checked rounds beat one long run by the same improver, when EVERY practice episode, checks included, is charged?
// The original improver I0 works on a copy of itself. usage: rounds SEED TOTAL WORLDS KINDS...
#include "meta.h"
#include <ctime>
const int B=500,GW=200; // trials per episode; worlds per check (2 episodes each)
static u64 S;
struct Arm{const char*n;int rounds,start;bool check,recheck;};
int main(int c,char**v){S=atoll(v[1]);int T=atoi(v[2]),W=atoi(v[3]);vector<int>ks;for(int i=4;i<c;i++)ks.push_back(atoi(v[i]));
 const G RE=prog({{BEST,0},{TWEAK1,.5},{EVAL,.5},{REPLACE,0},{RECHECK,.5}},2,0); // I0 that measures its current best again after every try
 vector<Arm>A={{"long",1,8,true,false},{"long.start200",1,200,true,false},{"long.recheck",1,8,true,true},{"rounds2",2,8,true,false},{"rounds4",4,8,true,false},{"rounds8",8,8,true,false},{"rounds8.start200",8,200,true,false},{"rounds8.nocheck",8,8,false,false}};
 auto score=[&](const char*n,const G&g,int used,int kept,double cpu){printf("%llu %s used=%d kept=%d cpu=%.1f",(unsigned long long)S,n,used,kept,cpu);for(int k:ks)printf(" k%d=%.5f",k,avg(quality(g,k,S*10+k,W,B)));printf(" genome=");for(float z:g)printf("%.6g,",z);printf("\n");fflush(stdout);};
 score("I0",I0(),0,0,0);score("HAND",HAND(),0,0,0);
 for(auto&a:A){clock_t t=clock();G x=I0();int used=0,kept=0,per=T/a.rounds,m=per-(a.check?2*GW:0);
  for(int r=0;r<a.rounds;r++){Meta q(x,B);Rng R(mix(S,r+1));G y=improve(a.recheck?RE:I0(),q,m,R,0,a.start);used+=m;double d=1;
   if(a.check){d=0;for(int w=0;w<GW;w++){u64 z=mix(mix(S,r+5001),w)|1ull<<63;d+=episode(y,w&1,z,B,3)-episode(x,w&1,z,B,3);}used+=2*GW;}
   if(d>0){x=y;kept++;}}
  score(a.n,x,used,kept,double(clock()-t)/CLOCKS_PER_SEC);}}
