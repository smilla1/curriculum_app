# Erzeugt karten.json aus dem npm-Paket world-atlas (Natural Earth, gemeinfrei). P = entpackter Paketordner; braucht shapely.
import json,math
P='/tmp/geo/x_world-atlas-2.0.2/package/'
def lade(f):
    d=json.load(open(P+f)); s,t=d['transform']['scale'],d['transform']['translate']; A=[]
    for a in d['arcs']:
        x=y=0; r=[]
        for p in a: x+=p[0]; y+=p[1]; r.append((x*s[0]+t[0],y*s[1]+t[1]))
        A.append(r)
    def ring(ix):
        o=[]
        for i in ix: a=A[i] if i>=0 else A[~i][::-1]; o+=a[1:] if o else a
        o=o[:-1]; u=[o[0]]
        for a,b in o[1:]: u.append((a+360*round((u[-1][0]-a)/360),b))
        return u
    out={}
    for g in d['objects']['countries']['geometries']:
        ps=[g['arcs']] if g['type']=='Polygon' else g.get('arcs',[]); out[g['properties']['name']]=[ring(p[0]) for p in ps]
    return out
def fl(r): return abs(sum(r[i][0]*r[(i+1)%len(r)][1]-r[(i+1)%len(r)][0]*r[i][1] for i in range(len(r))))/2
def dp(p,e):
    if len(p)<3: return p
    a,b=p[0],p[-1]; L=math.hypot(b[0]-a[0],b[1]-a[1]) or 1e-9
    m,k=max(((abs((b[0]-a[0])*(a[1]-q[1])-(a[0]-q[0])*(b[1]-a[1]))/L if L>1e-8 else math.hypot(q[0]-a[0],q[1]-a[1])),i) for i,q in enumerate(p[1:-1],1))
    return dp(p[:k+1],e)[:-1]+dp(p[k:],e) if m>e else [a,b]
def einf(r,e):
    if len(r)<4: return r
    k=max(range(len(r)),key=lambda i:math.hypot(r[i][0]-r[0][0],r[i][1]-r[0][1])); q=dp(r[:k+1],e)[:-1]+dp(r[k:]+[r[0]],e)[:-1]; return q
W=lade('countries-110m.json'); M=lade('countries-50m.json'); H=lade('countries-10m.json')
AF="Algeria Angola Benin Botswana Burkina_Faso Burundi Cameroon Central_African_Rep. Chad Congo Dem._Rep._Congo Djibouti Egypt Eq._Guinea Eritrea Ethiopia Gabon Gambia Ghana Guinea Guinea-Bissau Côte_d'Ivoire Kenya Lesotho Liberia Libya Madagascar Malawi Mali Mauritania Morocco Mozambique Namibia Niger Nigeria Rwanda Senegal Sierra_Leone Somalia Somaliland South_Africa S._Sudan Sudan eSwatini Tanzania Togo Tunisia Uganda W._Sahara Zambia Zimbabwe".replace('_',' ')
split=lambda s:s
def L(s): return [x.replace('_',' ') for x in s.split()]
AF=L("Algeria Angola Benin Botswana Burkina_Faso Burundi Cameroon Central_African_Rep. Chad Congo Dem._Rep._Congo Djibouti Egypt Eq._Guinea Eritrea Ethiopia Gabon Gambia Ghana Guinea Guinea-Bissau Côte_d'Ivoire Kenya Lesotho Liberia Libya Madagascar Malawi Mali Mauritania Morocco Mozambique Namibia Niger Nigeria Rwanda Senegal Sierra_Leone Somalia Somaliland South_Africa S._Sudan Sudan eSwatini Tanzania Togo Tunisia Uganda W._Sahara Zambia Zimbabwe")
SA=L("Argentina Bolivia Brazil Chile Colombia Ecuador Falkland_Is. Guyana Paraguay Peru Suriname Uruguay Venezuela")
NA=L("Canada United_States_of_America Mexico Guatemala Belize Honduras El_Salvador Nicaragua Costa_Rica Panama Cuba Haiti Dominican_Rep. Jamaica Puerto_Rico Bahamas Trinidad_and_Tobago Greenland")
OZ=L("Australia New_Zealand Papua_New_Guinea Fiji Solomon_Is. Vanuatu New_Caledonia")
EU=L("Albania Austria Belarus Belgium Bosnia_and_Herz. Bulgaria Croatia Czechia Denmark Estonia Finland France Germany Greece Hungary Iceland Ireland Italy Kosovo Latvia Lithuania Luxembourg Macedonia Moldova Montenegro Netherlands Norway Poland Portugal Romania Serbia Slovakia Slovenia Spain Sweden Switzerland Ukraine United_Kingdom")
def halb(r,x,links):
    o=[]; ok=lambda p:(p[0]<=x)==links
    for i,p in enumerate(r):
        q=r[(i+1)%len(r)]
        if ok(p): o.append(p)
        if ok(p)!=ok(q): t=(x-p[0])/(q[0]-p[0]); o.append((x,p[1]+t*(q[1]-p[1])))
    return o
kont={k:[] for k in('af','sa','na','oz','eu','as','ant')}
for n,rs in W.items():
    if n=='Antarctica': kont['ant']+=rs; continue
    if n=='Russia':
        for r in rs: 
            for a,k in((True,'eu'),(False,'as')):
                h=halb(r,60,a)
                if len(h)>2 and max(p[0] for p in r)>-100: kont[k].append(h)
        continue
    k=next((k for k,l in(('af',AF),('sa',SA),('na',NA),('oz',OZ),('eu',EU)) if n in l),'as')
    if n=='France': rs=[r for r in rs if r[0][0]>-20]; kont['sa']+=[r for r in W[n] if r[0][0]<-20]
    kont[k]+=rs
R1=lambda r,n:[[round(a,n),round(b,n)] for a,b in r]
out={'welt':{k:[R1(einf(r,.6),1) for r in v if fl(r)>2] for k,v in kont.items()}}
LAND=dict(de='Germany',at='Austria',ch='Switzerland',fr='France',gb='United Kingdom',it='Italy',es='Spain',nl='Netherlands',pl='Poland',gr='Greece',ru='Russia',se='Sweden',cn='China',jp='Japan',kr='South Korea',**{'in':'India'},th='Thailand',vn='Vietnam',sg='Singapore',id='Indonesia',mn='Mongolia',tr='Turkey',tw='Taiwan',hk='Hong Kong')
def clip(r,b):
    for ax,v,gr in((0,b[0],1),(0,b[2],0),(1,b[1],1),(1,b[3],0)):
        o=[]; ok=lambda p:p[ax]>=v if gr else p[ax]<=v
        for i,p in enumerate(r):
            q=r[(i+1)%len(r)]
            if ok(p): o.append(p)
            if ok(p)!=ok(q): t=(v-p[ax])/(q[ax]-p[ax]); z=[p[0]+t*(q[0]-p[0]),p[1]+t*(q[1]-p[1])]; z[ax]=v; o.append(tuple(z))
        r=o
        if len(r)<3: return []
    return r
for c,n in LAND.items():
    D=H if c in('sg','hk','nl','tw') else M; rs=sorted(D[n],key=fl,reverse=True)
    if c=='fr': rs=[r for r in rs if r[0][0]>-20 and r[0][1]>40 and r[0][0]<15]
    if c=='es': rs=[r for r in rs if r[0][1]>35]
    if c=='nl': rs=[r for r in rs if r[0][1]>50]
    if c=='cn': rs=[r for r in rs if r[0][1]>17]
    if c=='ru': rs=[r for r in rs if r[0][0]>0]
    if c=='jp': rs=[r for r in rs if r[0][1]>30]
    g=fl(rs[0]); rs=[r for r in rs if fl(r)>g*.004]
    lat=sum(p[1] for p in rs[0])/len(rs[0]); k=math.cos(math.radians(lat if c!='ru' else 60)); pr=lambda r:[(a*k,b) for a,b in r]; rs=[pr(r) for r in rs]
    xs=[p[0] for r in rs for p in r]; ys=[p[1] for r in rs for p in r]; cx,cy=(min(xs)+max(xs))/2,(min(ys)+max(ys))/2; h=max(max(xs)-min(xs),max(ys)-min(ys))/2*1.18; e=h*.007
    bb=(cx-h,cy-h,cx+h,cy+h); f=lambda r:R1([((a-cx)/h,(b-cy)/h) for a,b in r],3)
    nb=[]
    for m,rr in D.items():
        if m==n: continue
        for r in rr:
            from shapely.geometry import Polygon,box as B
            if len(r)<4: continue
            g_=Polygon(pr(r)).buffer(0).intersection(B(*bb)).simplify(e).buffer(0)
            for t in getattr(g_,'geoms',[g_]):
                if t.geom_type=='Polygon' and t.area>h*h*.003: nb.append(f(list(t.exterior.coords)[:-1]))
    out[c]=dict(land=[f(einf(r,e)) for r in rs],um=nb)
json.dump(out,open('/home/user/curriculum_app/wolken/build/symbole/karten.json','w'),separators=(',',':'))
print({k:(len(v.get('land',[])),len(v.get('um',[]))) for k,v in out.items() if k!='welt'}, {k:len(v) for k,v in out['welt'].items()})
