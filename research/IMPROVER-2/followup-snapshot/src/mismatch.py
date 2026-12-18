import glob,collections,statistics as st,random,re,math
def load(pat):
    D=collections.defaultdict(dict)
    for f in glob.glob(pat):
        for l in open(f):
            t=l.split()
            if len(t)==4:D[int(t[0])][t[1],int(t[2])]=float(t[3])
    return D
def corr(x,y):
    a,b=st.fmean(x),st.fmean(y);return sum((u-a)*(v-b) for u,v in zip(x,y))/math.sqrt(sum((u-a)**2 for u in x)*sum((v-b)**2 for v in y))
def boot(x,y):
    r=random.Random(1);o=[]
    for _ in range(4000):
        i=[r.randrange(len(x)) for _ in x]
        try:o.append(corr([x[k] for k in i],[y[k] for k in i]))
        except ZeroDivisionError:pass
    o.sort();return o[len(o)//40],o[-len(o)//40]
O=load('results/scores/*.score');I=load('results/independent/*.score')
val=lambda D,s,n,K:100*st.fmean(v for (m,k),v in D[s].items() if k in K and m.split('.')[0]==n)
P,X=(0,1),(2,3,4)
# skill at solvers measured by one scoring, skill at improvers by the OTHER, so shared noise cannot create the link
for name,arms in (('A8',[('A8','CAP8')]),('F8',[('F8','CAPF')]),('A4',[('A4','CAP4')]),('A4, A8, F8 together',[('A4','CAP4'),('A8','CAP8'),('F8','CAPF')])):
    for tag,D1,D2 in (('ours->indep',O,I),('indep->ours',I,O)):
        x=[];y=[]
        for a,c in arms:
            u=[val(D1,s,a,P) for s in sorted(O)];w=[val(D2,s,c,P)-val(D2,s,'CAP0',P) for s in sorted(O)];mu,mw=st.fmean(u),st.fmean(w);x+=[q-mu for q in u];y+=[q-mw for q in w]
        print(f'{name:20} {tag}: correlation {corr(x,y):+.2f} [{boot(x,y)[0]:+.2f}, {boot(x,y)[1]:+.2f}]')
# can skill at improvers be measured at all? same quantity, two scorings; and split of streams
for c in('CAP8','CAPF','CAP4'):
    print(c,'same quantity in the two scorings: %+.2f'%corr([val(O,s,c,P) for s in sorted(O)],[val(I,s,c,P) for s in sorted(I)]),end='; ')
    h=lambda D,s,js:100*st.fmean(v for (m,k),v in D[s].items() if k in P and m in [f'{c}.{j}' for j in js]);print('streams 0,1 v 2,3: %+.2f'%corr([h(O,s,(0,1))-0 for s in sorted(O)],[h(I,s,(2,3)) for s in sorted(I)]))
