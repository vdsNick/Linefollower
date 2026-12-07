import pickle, math, itertools
d=pickle.load(open('design.pkl','rb')); parts=d['parts']; tracks=d['tracks']; vias=d['vias']; holes=d['holes']
# items: (net, layer(0/1/'both'), kind, geom)
items=[]
for p in parts:
    for (pn,x,y,n) in p['pads']: items.append((n or 'NC_'+p['ref']+pn,'b','c',(x,y,0.9)))
for (x,y) in holes: items.append(('HOLE','b','c',(x,y,3.2)))
for (n,L,x1,y1,x2,y2,w) in tracks: items.append((n,L,'s',(x1,y1,x2,y2,w/2)))
for (n,x,y) in vias: items.append((n,'b','c',(x,y,0.45)))
def seg_d(p,a,b):
    ax,ay=a;bx,by=b;px,py=p;dx,dy=bx-ax,by-ay;L=dx*dx+dy*dy
    t=0 if L==0 else max(0,min(1,((px-ax)*dx+(py-ay)*dy)/L)); return math.hypot(px-ax-t*dx,py-ay-t*dy)
def segseg(a,b,c,e):
    # min dist between segments (sampled endpoints+ intersection check)
    def inter(p1,p2,p3,p4):
        def o(a,b,c): return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
        return o(p1,p2,p3)*o(p1,p2,p4)<0 and o(p3,p4,p1)*o(p3,p4,p2)<0
    if inter(a,b,c,e): return 0
    return min(seg_d(a,c,e),seg_d(b,c,e),seg_d(c,a,b),seg_d(e,a,b))
def dist(i,j):
    (n1,l1,k1,g1),(n2,l2,k2,g2)=i,j
    if l1!='b' and l2!='b' and l1!=l2: return 99
    if k1=='c' and k2=='c': return math.hypot(g1[0]-g2[0],g1[1]-g2[1])-g1[2]-g2[2]
    if k1=='s' and k2=='s': return segseg((g1[0],g1[1]),(g1[2],g1[3]),(g2[0],g2[1]),(g2[2],g2[3]))-g1[4]-g2[4]
    if k1=='s': i,j=j,i; g1,g2=g2,g1
    return seg_d((g1[0],g1[1]),(g2[0],g2[1]),(g2[2],g2[3]))-g1[2]-g2[4]
worst=99;bad=[]
for i,j in itertools.combinations(items,2):
    if i[0]==j[0]: continue
    dd=dist(i,j)
    if dd<worst: worst=dd
    if dd<0.2: bad.append((i[0],j[0],round(dd,3),i[3][:2],j[3][:2]))
print('min clearance different nets: %.3f mm'%worst, 'violations(<0.2):',len(bad)); print(bad[:10])
# connectiviteit (geometrisch)
par=list(range(len(items)))
def f(a):
    while par[a]!=a: par[a]=par[par[a]]; a=par[a]
    return a
for a,b in itertools.combinations(range(len(items)),2):
    if items[a][0]==items[b][0] and dist(items[a],items[b])<=0.0005: par[f(a)]=f(b)
for n,pts in d['nets'].items():
    idx=[k for k,it in enumerate(items) if it[0]==n and it[2]=='c' and it[3][2]==0.9]
    r={f(k) for k in idx}
    print(n,len(idx),'pads ->','VERBONDEN' if len(r)==1 else 'OPEN (%d delen)'%len(r))
