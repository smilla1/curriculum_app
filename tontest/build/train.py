# Aufruf: python3 train.py <Praefix der Ausgabe von merkmale.mjs>. Prueft mit ausgelassenen Sprechern, schreibt modell.js.
import json,glob,os,sys,numpy as np,warnings;warnings.filterwarnings('ignore')
from sklearn.neural_network import MLPClassifier
from sklearn.preprocessing import StandardScaler
from joblib import Parallel,delayed
R=[r for f in sorted(glob.glob(sys.argv[1]+'.*')) for r in json.load(open(f))]
print('verwertbar',sum(r['s'] is not None for r in R),len(R));R=[r for r in R if r['s']]
G=np.array([r['id'].split('|')[0] for r in R]);B=np.array([g.split('_')[0] for g in G]);Y=np.array([int(r['id'][-1])-1 for r in R])
H=np.array([r['s']['hoehe'] for r in R]);E=np.array([r['s']['laut'] for r in R])/15;S=np.array([r['s']['stimme'] for r in R]);D=np.array([r['s']['dauer'] for r in R])*2
def lage(i):q=H[i].ravel();return np.median(q),max(1.5,(np.percentile(q,90)-np.percentile(q,10))/2)
def F(i,l):z=(H[i]-l[0])/l[1];return np.c_[z,E[i],S[i],D[i],np.ptp(z,axis=1),np.gradient(z,axis=1)]
def kal(rng,g,n=2):return lage(np.concatenate([rng.choice(np.where((G==g)&(Y==t))[0],n,replace=False) for t in range(4)]))
def bau(gs,rng,m=4):
    X=[];y=[]
    for g in gs:
        i=np.where(G==g)[0]
        for _ in range(m):X.append(F(i,kal(rng,g)));y.append(Y[i])
    return np.concatenate(X),np.concatenate(y)
def fit(gs,seed):
    X,y=bau(gs,np.random.default_rng(seed));sc=StandardScaler().fit(X)
    return sc,MLPClassifier((32,),alpha=3,max_iter=60,early_stopping=True,random_state=seed).fit(sc.transform(X),y)
def pred(ms,X):return sum(m.predict_proba(s.transform(X)) for s,m in ms)/len(ms)
SP=['chen','davin','yue','han'];alle=sorted(set(G))
def los(s):
    ms=[fit([g for g in alle if not g.startswith(s)],k) for k in range(3)];o=[];rng=np.random.default_rng(9)
    for g in alle:
        if g.startswith(s):
            i=np.where(G==g)[0]
            for _ in range(10):o.append((g,pred(ms,F(i,kal(rng,g))),Y[i]))
    return o
if __name__=='__main__':
    O=[o for r in Parallel(4)(delayed(los)(s) for s in SP) for o in r]
    for g in alle:
        P=[(p,y) for h,p,y in O if h==g];a=[np.mean(p.argmax(1)==y) for p,y in P];p=np.concatenate([p for p,_ in P]);y=np.concatenate([y for _,y in P]);t=p[np.arange(len(y)),y];w=p[np.arange(4)[None]!=y[:,None]]
        print(f'{g:13s} Mittel {np.mean(a):.3f} min {min(a):.3f} je Ton {[round(float(np.mean(p.argmax(1)[y==k]==k)),2) for k in range(4)]} <.25 richtig {np.mean(t<.25):.3f} falsch {np.mean(w<.25):.3f} | >=.5 richtig {np.mean(t>=.5):.3f} falsch {np.mean(w>=.5):.3f}')
    ms=[fit(alle,k) for k in range(3)];r=lambda a:np.round(a,4).tolist()
    M=[dict(mw=r(s.mean_),sd=r(s.scale_),w1=r(m.coefs_[0]),b1=r(m.intercepts_[0]),w2=r(m.coefs_[1]),b2=r(m.intercepts_[1])) for s,m in ms]
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','modell.js'),'w').write('// Erzeugt von tontest/build/train.py. Drei kleine Netze, Ausgabe: Ton 1 bis 4.\nexport default '+json.dumps(M,separators=(',',':'))+';\n')
