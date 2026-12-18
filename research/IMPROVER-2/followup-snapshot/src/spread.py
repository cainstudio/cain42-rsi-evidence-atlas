"""Where does the spread in IMPROVER-1 come from, and how many lineages does a decisive test need? usage: spread.py IMPROVER1_CLONE
The two scorings used different worlds and programs. What they share is real; what they do not share is scoring noise. Streams of one lineage share the improver being tested; what they do not share is the luck of one upgrade."""
import sys,random,statistics as st,collections,math
D=sys.argv[1]; S=range(5001,5025)
def load(d):
    o=collections.defaultdict(dict)
    for s in S:
        for l in open(f'{D}/results/{d}/{s}.score'):
            t=l.split()
            if len(t)==4: o[s][t[1],int(t[2])]=100*float(t[3])
    return o
X,Y=load('scores'),load('independent'); P=(0,1); Q=(2,3,4)
def v(o,s,n,ks): return st.fmean(o[s][n,k] for k in ks)
def cov(a,b): ma,mb=st.fmean(a),st.fmean(b); return sum((x-ma)*(y-mb) for x,y in zip(a,b))/(len(a)-1)
def comp(a,b,ks):
    if a.startswith('CAP'):
        dx=[[v(X,s,f'{a}.{k}',ks)-v(X,s,f'{b}.{k}' if b.startswith('CAP') else b,ks) for s in S] for k in range(4)]; dy=[[v(Y,s,f'{a}.{k}',ks)-v(Y,s,f'{b}.{k}' if b.startswith('CAP') else b,ks) for s in S] for k in range(4)]
        tot=st.fmean([cov(z,z) for z in dx+dy]); same=st.fmean(cov(dx[k],dy[k]) for k in range(4)); diff=st.fmean(cov(dx[j],dy[k]) for j in range(4) for k in range(4) if j!=k)
        mx,my=st.fmean(map(st.fmean,dx)),st.fmean(map(st.fmean,dy)); return dict(x=mx,y=my,lineage=diff,luck=same-diff,noise=tot-same,m=4)
    dx=[v(X,s,a,ks)-v(X,s,b,ks) for s in S]; dy=[v(Y,s,a,ks)-v(Y,s,b,ks) for s in S]; c=cov(dx,dy); return dict(x=st.fmean(dx),y=st.fmean(dy),lineage=c,luck=None,noise=(cov(dx,dx)+cov(dy,dy))/2-c,m=1)
print('variance in points squared; "lineage" for single runs includes the luck of making them\ncomparison        kinds     mean   lineage  luck/upgrade  scoring noise   SE of mean now  share of SE^2: lineage, luck, noise'); R={}
for a,b,ks in (('CAP8','CAP0',P),('CAP8','CAPF',P),('CAP8','CAP4',P),('CAPH','CAP0',P),('CAP8','CAP0',Q),('CAP8','CAPF',Q),('A8','I0',P),('A8','F8',P),('A8','F8',Q)):
    r=comp(a,b,ks); R[a,b,ks]=r; L,l,n=(r['lineage'],r['luck'] or 0,r['noise']); parts=[max(0,L)/24,max(0,l)/24/r['m'],n/24/r['m']/2]; se=math.sqrt(sum(parts))
    print(f"{a+' - '+b:14} {'practised' if ks==P else 'sealed':10}{(r['x']+r['y'])/2:+6.2f}  {L:7.2f}  {l:10.2f}  {n:12.2f}   {se:12.2f}        "+', '.join(f'{100*p/se**2:.0f}%' for p in parts))
# uncertainty of the components: resample lineages
def ci(a,b,ks,f):
    global S; keep=S; r=random.Random(3); out=[]
    for _ in range(1000): S=r.choices(list(keep),k=24); out.append(f(comp(a,b,ks)))
    S=keep; out.sort(); return out[25],out[974]
for a,b in (('CAP8','CAP0'),('CAP8','CAPF')):
    print(a,'-',b,'95% ranges:',{k:tuple(round(z,2) for z in ci(a,b,P,lambda r:r[k])) for k in ('lineage','luck','noise')})
# chance to pass, both scorings, for a true effect e, pass mark b, one-sided p<.025 (two tests, Holm worst case)
def power(a,b,e,bar,n,m,w,both=True,draws=4000):
    r=R[a,b,P]; q=random.Random(5); L,l,z=max(0,r['lineage']),max(0,r['luck']),r['noise']/w; ok=0
    for _ in range(draws):
        t=e+q.gauss(0,math.sqrt((L+l/m)/n)); sc=[t+q.gauss(0,math.sqrt(z/m/n)) for _ in range(2)]; se=math.sqrt((L+l/m+z/m)/n); ok+=all(x>=bar and x/se>1.98 for x in (sc if both else sc[:1]))
    return 100*ok/draws
print('\nchance to pass (%), CAP8 - CAP0, as a function of the TRUE effect. IMPROVER-1 design: 24 lineages, 4 streams, 1x worlds')
for bar,n,m,w in ((1.0,24,4,1),(1.0,48,4,1),(1.0,96,4,1),(0.5,24,4,1),(0.5,48,4,1),(0.5,48,8,1),(0.5,48,4,4),(0.5,96,4,1),(0,48,4,1),(0,96,4,1)): print(f'pass mark {bar}, {n} lineages, {m} streams, {w}x worlds:',{e:round(power('CAP8','CAP0',e,bar,n,m,w)) for e in (0,.5,.75,1.0,1.15,1.5,2.0)})
print('the same for CAP8 - CAPF')
for bar,n,m,w in ((0.5,24,4,1),(0.5,48,4,1),(0.5,96,4,1),(0,48,4,1),(0,96,4,1),(0,96,8,1)): print(f'pass mark {bar}, {n} lineages, {m} streams, {w}x worlds:',{e:round(power('CAP8','CAPF',e,bar,n,m,w)) for e in (0,.5,.75,1.0,1.5,2.0)})
# value per processor second: variance of the mean for a fixed budget; a lineage costs 8+7 rounds (A and F) before any CAP job
print('\nSE of the mean for a fixed budget of 24 hours of one core, 13 s per upgrade, 15 rounds to make A8 and F8, 3 CAP arms')
for m in (1,2,4,8,16,32):
    n=int(86400/(13*(15+3*m))); print(f'{m:2d} streams -> {n:3d} lineages:',*(f"{a}-{b} {math.sqrt((max(0,R[a,b,P]['lineage'])+(max(0,R[a,b,P]['luck'])+R[a,b,P]['noise']/2)/m)/n):.2f}" for a,b in (('CAP8','CAP0'),('CAP8','CAPF'))))
