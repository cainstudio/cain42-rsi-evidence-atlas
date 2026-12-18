import sys,re,random,collections,statistics as st
D=collections.defaultdict(dict)
for f in sys.argv[1:]:
    for l in open(f):
        t=l.split(); D[int(t[0])][t[1]]=({k:100*float(v) for k,v in re.findall(r'k(\d)=([-\d.]+)',l)},int(re.search(r'kept=(\d+)',l)[1]),float(re.search(r'cpu=([\d.]+)',l)[1]))
S=[s for s in D if len(D[s])==10]; g=random.Random(1); print(len(S),'seeds; points gained by a solver; difference from one long run, 95% bootstrap interval')
for a in D[S[0]]:
    z=f'{a:18s}'
    for n,K in(('practised','01'),('sealed','234')):
        v=lambda s,x:st.mean(D[s][x][0][k] for k in K if k in D[s][x][0]) if any(k in D[s][x][0] for k in K) else 0
        d=[v(s,a)-v(s,'long') for s in S]; b=sorted(st.mean(g.choices(d,k=len(d))) for _ in range(4000)); z+=f' | {n} {st.mean(v(s,a) for s in S):6.2f} {st.mean(d):+5.2f} [{b[100]:+5.2f},{b[3899]:+5.2f}] {sum(x>0 for x in d)}/{len(S)}'
    print(z+f' | kept {st.mean(D[s][a][1] for s in S):.1f} cpu {st.mean(D[s][a][2] for s in S):.0f}')
