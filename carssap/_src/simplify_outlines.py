import json,math,numpy as np
def rdp(P,e):
    if len(P)<3:return P
    a,b=np.array(P[0]),np.array(P[-1]);d=b-a;n=np.hypot(*d)
    dist=[abs(d[0]*(p[1]-a[1])-d[1]*(p[0]-a[0]))/n if n else np.hypot(*(np.array(p)-a)) for p in P[1:-1]]
    i=int(np.argmax(dist))
    if dist[i]>e:
        l=rdp(P[:i+2],e);r=rdp(P[i+1:],e);return l[:-1]+r
    return [P[0],P[-1]]
def despur(r,yb,m=.03):
    out=[]
    for p in r:
        if out and p[1]<yb+m and p[0]>out[-1][0] and (p[1]<yb+m) and (out[-1][1]<yb+m or p[0]>.5):
            if out[-1][1]>=yb+m: out.append((out[-1][0]-.02,yb))
            continue
        out.append(p)
    return out
def simp(p,yb,sig=3.0,eps=.0075,n=240):
    P=np.array([[float(v) for v in t.split(',')] for t in p.split()])
    Q=np.vstack([P,P[:1]]);seg=np.hypot(*np.diff(Q,axis=0).T);s=np.r_[0,np.cumsum(seg)];L=s[-1]
    t=np.linspace(0,L,n,endpoint=False);X=np.interp(t,s,Q[:,0]);Y=np.interp(t,s,Q[:,1])
    k=np.arange(-12,13);g=np.exp(-k**2/(2*sig**2));g/=g.sum()
    def sm(a):return sum(g[i]*np.roll(a,-kk) for i,kk in enumerate(k))
    X,Y=sm(X),sm(Y);Y=np.maximum(Y,yb)
    pts=list(zip(X,Y));pts=pts+[pts[0]]
    h=len(pts)//2;a=rdp(pts[:h+1],eps);b=rdp(pts[h:],eps);r=a[:-1]+b[:-1]
    r=despur(r,yb)
    return ' '.join('%.3f,%.3f'%(x,y) for x,y in r)
if __name__=='__main__':
    o=json.load(open('outline_src/outlines_detailed_backup.json'))
    for k,v in o.items():v['p']=simp(v['p'],v['yb'])
    json.dump(o,open('outlines.json','w'),separators=(',',':'),ensure_ascii=False)
    print(sum(len(v['p'].split()) for v in o.values())/len(o))
