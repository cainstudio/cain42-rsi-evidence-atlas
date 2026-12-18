// Level 1: how well does each hand-written program improve solvers? Same language, development worlds. usage: level1 WORLDS
#include "meta.h"
int main(int c,char**v){int W=atoi(v[1]);vector<pair<const char*,G>>g={{"I0",I0()},{"HAND",HAND()},
 {"rand+keep",prog({{RESET,1},{EVAL,.35},{KEEP,0}},64,0)},
 {"mix.3 tw.3 ev8 cap24",prog({{MIX,.3},{TWEAKK,.3},{EVAL,.35},{KEEP,0}},24,.3)},
 {"mix.3 tw.3 ev8 cap48",prog({{MIX,.3},{TWEAKK,.3},{EVAL,.35},{KEEP,0}},48,.3)},
 {"mix.3 spread.5 ev8 cap24",prog({{MIX,.3},{SPREAD,.5},{EVAL,.35},{KEEP,0}},24,.3)},
 {"mix.3 tw.5 ev4 cap40",prog({{MIX,.3},{TWEAKK,.5},{EVAL,.22},{KEEP,0}},40,.5)},
 {"mix.3 tw.5 ev4 recheck",prog({{MIX,.3},{TWEAKK,.5},{EVAL,.22},{KEEP,0},{RECHECK,.22}},32,.5)},
 {"mix.2 tw.4 ev16 cap12",prog({{MIX,.4},{TWEAKK,.4},{EVAL,.5},{KEEP,0}},12,.3)}};
 for(auto&p:g){clock_t t=clock();printf("%-26s",p.first);double all=0;for(int k=0;k<2;k++){vector<double>e;for(int w=0;w<W;w++)e.push_back(100*episode(p.second,k,mix(99000+k,w)|1ull<<63,500,1));double a=avg(e),x=0;for(double z:e)x+=(z-a)*(z-a);printf(" kind%d %6.2f (se %.2f)",k,a,sqrt(x/(W-1)/W));all+=a/2;}printf("  mean %.2f cpu %.1f\n",all,double(clock()-t)/CLOCKS_PER_SEC);fflush(stdout);}}
