"""outline_src/dimensions_out.json(dim_extract.py 결과, 좌표만)을 outlines.json 에 병합. 바닥 휠 돌출은 yb 로 눌러 평평하게."""
import json
D=json.load(open('outline_src/dimensions_out.json'))
drop={'jeep-wrangler','tesla-cybertruck','bmw-x3','audi-a6','audi-q5','benz-cla','mini-cooper'}  # 세대가 달라 쓰지 않음/잘못 추출
o=json.load(open('outlines.json'));n=0
for sid,v in D.items():
    if sid in drop or sid in o or not v.get('wheels_ok'): continue
    P=[tuple(map(float,q.split(','))) for q in v['p'].split()]
    yb=v['yb']; P=[(x,max(y,yb)) for x,y in P]
    Q=[P[0]]
    for p in P[1:]:
        if abs(p[0]-Q[-1][0])>1e-4 or abs(p[1]-Q[-1][1])>1e-4: Q.append(p)
    a=sum(Q[i][0]*Q[(i+1)%len(Q)][1]-Q[(i+1)%len(Q)][0]*Q[i][1] for i in range(len(Q)))/2
    if a>0: Q=Q[::-1]
    i=max(range(len(Q)),key=lambda j:Q[j][1]);Q=Q[i:]+Q[:i]
    o[sid]={'yb':round(yb,3),'p':' '.join('%g,%g'%(round(x,4),round(y,4)) for x,y in Q),'wf':round(v['wf'],3),'wr':round(v['wr'],3),'src':'dimensions.com:'+v['slug'],'ar':v['ar']}
    n+=1
json.dump(o,open('outlines.json','w'),ensure_ascii=False,separators=(',',':'))
print('added',n,'total',len(o))
