import re,json,sys,urllib.request,numpy as np
from svgpathtools import svg2paths
S='/tmp/dimsvg/'  # 원본 SVG는 저장소에 두지 않는다(저작권). 임시 폴더에만 받는다
M={ # site id -> dimensions.com slug
'genesis-g70':'genesis-g70-ik','genesis-g80':'genesis-g80-rg3-2nd-gen','genesis-g90':'genesis-g90-rs4-2nd-gen',
'tesla-model-3':'tesla-model-3-2023','tesla-model-3-pre2024':'tesla-model-3-2017','tesla-model-y-pre2025':'tesla-model-y',
'tesla-model-s':'tesla-model-s','tesla-model-s-pre2021':'tesla-model-s','tesla-model-x':'tesla-model-x','tesla-model-x-pre2021':'tesla-model-x','tesla-cybertruck':'tesla-cybertruck',
'bmw-x3':'bmw-x3-g01','bmw-x3-g01':'bmw-x3-g01','bmw-5-series':'bmw-5-series-i5-g60-8th-gen','bmw-1-series':'bmw-1-series-f70-4th-gen',
'bmw-2-series-gran-coupe':'bmw-2-series-gran-coupe-f74-2nd-gen','bmw-3-series':'bmw-3-series-g20-7th-gen','bmw-4-series':'bmw-4-series-gran-coupe-g26-2nd-gen',
'bmw-i4':'bmw-4-series-gran-coupe-g26-2nd-gen','bmw-7-series':'bmw-7-series-i7-g70-7th-gen','bmw-x1':'bmw-x1-u11','bmw-x4':'bmw-x4-g02','bmw-x5':'bmw-x5-g05',
'bmw-x6':'bmw-x6-g06','bmw-x7':'bmw-x7-g07','bmw-ix':'bmw-ix-i20',
'benz-e-class':'mercedes-benz-e-class-w214-6th-gen','benz-c-class':'mercedes-benz-c-class-w206-5th-gen','benz-s-class':'mercedes-benz-s-class-w223',
'benz-a-class':'mercedes-benz-a-class-v177-4th-gen','benz-cla':'mercedes-benz-cla-c118-2nd-gen','benz-eqe':'mercedes-benz-eqe-v295','benz-eqs':'mercedes-benz-eqs-v297','benz-gle':'mercedes-benz-gle',
'audi-a3':'audi-a3-8y-4th-gen','audi-a5':'audi-a5-b10-3rd-gen','audi-a6-c8':'audi-a6-type-4k-5th-gen','audi-a6':'audi-a6-type-4k-5th-gen','audi-a8':'audi-a8-d5-4th-gen',
'audi-q3':'audi-q3-f3','audi-q5-fy':'audi-q5-fy','audi-q5':'audi-q5-fy','audi-q7':'audi-q7-4m','audi-q8':'audi-q8',
'vw-golf':'volkswagen-golf-cd1-8th-gen','vw-jetta':'volkswagen-jetta-a7-7th-gen',
'porsche-911':'porsche-911-carrera-992-8th-gen','porsche-cayenne':'porsche-cayenne-9y0','porsche-macan-95b':'porsche-macan-95b','porsche-taycan':'porsche-taycan-type-9j1','porsche-panamera':'porsche-panamera-976-3rd-gen',
'volvo-xc40':'volvo-xc40','volvo-xc60':'volvo-xc60','volvo-xc90':'volvo-xc90','volvo-s60':'volvo-s60-3rd-gen','volvo-s90':'volvo-s90','volvo-v60-cross-country':'volvo-v60-cross-country-2nd-gen','volvo-ex30':'volvo-ex30',
'lexus-es-7th':'lexus-es-xz10-7th-gen','toyota-camry':'toyota-camry-xv80','toyota-prius-xw50':'toyota-prius-2016','toyota-rav4-xa50':'toyota-rav4-xa50','toyota-crown':'toyota-crown-s235','toyota-highlander':'toyota-highlander-xu70',
'honda-accord':'honda-accord-cy1-11th-gen','ford-mustang':'ford-mustang-7th-gen','ford-mustang-s550':'ford-mustang-gt-2015','ford-ranger':'ford-ranger-p703-5th-gen','jeep-wrangler':'jeep-wrangler','cadillac-escalade':'cadillac-escalade',
'chevrolet-colorado':'chevrolet-colorado-3rd-gen','chevrolet-spark-m400':'chevrolet-spark-m400-4th-gen','kia-soul':'kia-soul-sk3','kia-seltos-sp2':'kia-seltos-sp2','polestar-2':'polestar-2',
'hyundai-avante-cn7':'hyundai-elantra-cny-7th-gen','mini-cooper':'mini-cooper-2014',
}
def get(u):
    return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=30).read().decode()
def rdp(P,e):
    P=np.asarray(P);n=len(P);keep=np.zeros(n,bool);keep[0]=keep[-1]=True;st=[(0,n-1)]
    while st:
        a,b=st.pop()
        if b<=a+1: continue
        d=P[b]-P[a];L=np.hypot(*d)
        seg=P[a+1:b]-P[a]
        dist=np.abs(seg[:,0]*d[1]-seg[:,1]*d[0])/L if L>0 else np.hypot(*seg.T)
        i=dist.argmax()
        if dist[i]>e: k=a+1+i;keep[k]=True;st+=[(a,k),(k,b)]
    return P[keep]
def sample(path):
    pts=[]
    for seg in path:
        n=max(2,int(seg.length()/1.0)+1)
        for t in np.linspace(0,1,n,endpoint=False): z=seg.point(t);pts.append((z.real,z.imag))
    return np.array(pts)
def extract(slug):
    h=get('https://www.dimensions.com/element/'+slug)
    us=[u for u in dict.fromkeys(re.findall(r'https://cdn\.prod\.website-files\.com[^"\')\s]+\.svg',h)) if 'slot' in u]
    if not us: return None
    s=get(us[0]);open(S+slug+'.svg','w').write(s)
    paths,_=svg2paths(S+slug+'.svg')
    return paths,us[0]
import cv2
def despike(Q,ar):
    Wd=1400;Hd=int(Wd/ar)+2
    im=np.zeros((Hd,Wd),np.uint8)
    pts=np.c_[Q[:,0]*(Wd-2)+1,(1-Q[:,1])*(Hd-2)+1].astype(np.int32)
    cv2.fillPoly(im,[pts],255)
    im=cv2.morphologyEx(im,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)))
    cs,_=cv2.findContours(im,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
    c=max(cs,key=cv2.contourArea)[:,0,:].astype(float)
    x=(c[:,0]-c[:,0].min())/np.ptp(c[:,0]);y=(c[:,1].max()-c[:,1])/np.ptp(c[:,1])
    return np.c_[x,y]
def proc(path,ar_true):
    best=None
    for sp in path.continuous_subpaths():
        P=sample(sp)
        if len(P)<20: continue
        w=np.ptp(P[:,0]);h=np.ptp(P[:,1])
        if best is None or w*h>best[0]: best=(w*h,P,w,h)
    _,P,w,h=best
    x=(P[:,0]-P[:,0].min())/w;y=(P[:,1].max()-P[:,1])/h
    return np.c_[x,y],w/h
def bottom_profile(Q,nb=300):
    b=np.full(nb,np.nan)
    idx=np.minimum((Q[:,0]*nb).astype(int),nb-1)
    for i in range(nb):
        m=Q[idx==i,1]
        if len(m): b[i]=m.min()
    # fill nan by interpolation
    xs=np.arange(nb);ok=~np.isnan(b);b=np.interp(xs,xs[ok],b[ok]);return b
def wheels(Q):
    nb=300;b=bottom_profile(Q,nb)
    thr=0.025;low=b<thr
    runs=[];i=0
    while i<nb:
        if low[i]:
            j=i
            while j<nb and low[j]: j+=1
            runs.append((i,j));i=j
        else:i+=1
    runs=[r for r in runs if (r[1]-r[0])>=3]
    if len(runs)>=2:
        # choose two runs: widest in front half and rear half
        c=[((a+bb)/2/nb,bb-a) for a,bb in runs]
        left=[r for r in c if r[0]<0.5];right=[r for r in c if r[0]>=0.5]
        if left and right:
            wf=max(left,key=lambda r:r[1])[0];wr=max(right,key=lambda r:r[1])[0]
            lo=int(wf*nb);hi=int(wr*nb)
            yb=float(np.median(b[lo+(hi-lo)//5:hi-(hi-lo)//5]))
            return wf,wr,max(yb,0.0),True
    return None,None,None,False
def orient(Q):
    top=lambda a,bm:np.mean([Q[(Q[:,0]>=a)&(Q[:,0]<bm)][:,1].max()]) 
    l=top(0.0,0.2);r=top(0.8,1.0)
    return l<r  # front (lower) on the left already?
if __name__=='__main__':
    cars={c['id']:c for c in json.load(open('/home/claude/blog-images/carssap/_src/cars_snapshot.json'))['cars']}
    out={}
    for sid,slug in M.items():
        try:
            r=extract(slug)
            if not r: print('NOSVG',sid,slug);continue
            paths,u=r
            c=cars[sid];art=c['length']/c['height'] if c.get('length') and c.get('height') else None
            cand=[]
            for k,p in enumerate(paths):
                for sp in p.continuous_subpaths():
                    b=sp.bbox()
                    if b[1]-b[0]<250 or b[3]-b[2]<20 or b[1]-b[0]>1400: continue
                    Q,ar=proc(sp,art);cand.append((k,Q,ar))
            k,Q,ar=min(cand,key=lambda t:abs(t[2]-art))
            if abs(ar-art)>0.12*art: print('REJECT',sid,ar,art);continue
            Q=despike(Q,ar)
            flip=not orient(Q)
            if flip: Q=np.c_[1-Q[:,0],Q[:,1]][::-1]
            wf,wr,yb,okw=wheels(Q)
            eps=0.0022
            R=rdp(Q,eps)
            out[sid]=dict(slug=slug,k=k,ar=round(ar,2),art=round(art,2) if art else None,flip=bool(flip),wheels_ok=okw,wf=wf,wr=wr,yb=yb,n=len(R),
                 p=' '.join('%g,%g'%(round(a,4),round(b,4)) for a,b in R))
            print(sid,slug,'k',k,'ar',round(ar,2),'true',round(art,2) if art else None,'flip',flip,'wheels',okw,wf,wr,yb,'n',len(R),flush=True)
        except Exception as e: print('ERR',sid,slug,repr(e)[:100],flush=True)
    json.dump(out,open(S+'dim_out.json','w'))
