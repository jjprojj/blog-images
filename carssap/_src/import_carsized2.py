# carsized.com에서 크롬으로 딴 윤곽(좌표만) -> outlines.json (src 이미지는 저장하지 않음)
import json,sys
from simplify_outlines import simp
enc=json.load(open('outline_src/carsized2_enc.json'))
drop={'cadillac-escalade-4g','kgm-musso-q200','kgm-musso','hyundai-santafe-dm','kia-k5-jf'}
o=json.load(open('outlines.json'));n=0
for i,(h,p) in enc.items() if False else []: pass
for i,(h,p) in enc.items():
    if i in drop or (i in o and '--force' not in sys.argv): continue
    yb,wf,wr=[int(x)/1000 for x in h.split(',')]
    pts=[tuple(int(v)/1000 for v in q.split(',')) for q in p.split()]
    k=max(range(len(pts)),key=lambda j:pts[j][1]); pts=pts[k:]+pts[:k]   # 지붕 꼭대기에서 시작
    P=' '.join('%.3f,%.3f'%q for q in pts)
    o[i]={'yb':round(yb,3),'p':simp(P,yb),'wf':round(wf,3),'wr':round(wr,3),'src':'carsized.com','ar':0}
    n+=1
json.dump(o,open('outlines.json','w'),separators=(',',':'),ensure_ascii=False);print('added',n,'total',len(o))
