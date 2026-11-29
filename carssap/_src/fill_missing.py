# 카쌉사이즈에 없는 차: 직접 그린 윤곽(치수 기반 손도안) + 같은 모델 다른 세대/형제차 윤곽 대체
import json
o=json.load(open('outlines.json'))
C={c['id']:c for c in json.load(open('cars_snapshot.json'))['cars']}
def poly(i,pts,wf,wr,yb=.04,wheelR=None):
    L,H=C[i]['length'],C[i]['height']
    # pts: 앞 범퍼 아래(첫 점)~뒤 범퍼 아래(마지막 점 중 y>=.2H인 마지막 점)까지만 사용, 하단은 새로 생성
    k=max(j for j,q in enumerate(pts) if q[0]>L*.9 and q[1]>=.2*H)
    top=pts[:k+1]; fb=pts[0][1]; rb=top[-1][1]
    ybm=yb*H; xf=wf*L; xr=wr*L
    bot=[(xr+.062*L+.012*L,.30*H*0+rb*.0+ (rb+ybm)/2),(xr+.062*L,ybm),(xf-.062*L,ybm),(xf-.062*L-.012*L,(fb+ybm)/2)]
    bot=[(L-(L-xr)*0 - .0*L, rb)]*0+[(xr+.062*L+.014*L,(rb+ybm)/2),(xr+.062*L,ybm),(xf-.062*L,ybm),(xf-.062*L-.014*L,(fb+ybm)/2)]
    pts=top+bot
    P=[(x/L,y/H) for x,y in pts]
    k=max(range(len(P)),key=lambda j:P[j][1]);P=P[k:]+P[:k]
    o[i]={'yb':yb,'p':' '.join('%.3f,%.3f'%q for q in P),'wf':wf,'wr':wr,'src':'hand:dimensions','ar':0}
def bottom(L,x0,x1,w1,w2):  # 뒤쪽 범퍼 하단 -> 바퀴 -> 앞쪽 범퍼 하단 (뒤에서 앞으로)
    return [(L-x0,.04)]
def box(i,top,rear_pts,front_pts,wf,wr):
    L,H=C[i]['length'],C[i]['height']
    B=lambda x:x
    pts=front_pts+top+rear_pts
    # 하단: 뒤 범퍼 아래 -> 뒤바퀴 -> 앞바퀴 -> 앞 범퍼 아래
    yb=.04*H
    xr=wr*L; xf=wf*L; r=.19*H
    pts+= [(L-170,.25*H),(xr+r*1.05,.12*H),(xr+r*.6,yb),(xf-r*.6,yb),(xf-r*1.05,.12*H),(170,.25*H)]
    return pts
# 랭글러 JL (언리미티드, 하드탑)
i='jeep-wrangler';L,H=4785,1801
poly(i,[(0,430),(0,700),(60,780),(110,1010),(170,1070),(950,1095),(1010,1120),(1330,1801),(1700,1801),(4150,1801),(4330,1740),(4470,1650),(4785,1640),(4785,620),(4640,450)]
 +[(4400,330),(3650,170),(3300,72),(1300,72),(950,170),(700,330),(300,360)],.176,.804,yb=.04)
# 벤츠 G클래스
i='benz-g-class'
poly(i,[(0,480),(0,830),(80,900),(110,1240),(260,1265),(1050,1275),(1110,1300),(1360,1985),(4560,1985),(4690,1940),(4740,1850),(4865,1780),(4865,620),(4740,430),(4400,320),(3700,170),(3350,72),(1400,72),(1000,170),(700,320),(300,380)],.181,.775)
# 그랜드 스타렉스
i='hyundai-grand-starex-tq'
poly(i,[(0,420),(0,820),(50,980),(230,1210),(620,1300),(1000,1700),(1250,1925),(4900,1925),(5090,1850),(5150,1700),(5150,560),(5000,420),(4400,320),(3700,170),(3350,72),(1500,72),(1150,170),(800,320),(300,350)],.175,.796)
# 포터 II / 봉고 III (캡오버 트럭)
for i,wf,wr in (('hyundai-porter',.153,.671),('kia-bongo',.153,.665)):
    poly(i,[(0,470),(0,1200),(50,1360),(170,1420),(560,1970),(1500,1970),(1590,1930),(1620,1480),(1700,1450),(5040,1450),(5100,1400),(5100,520),(4950,420),(4300,300),(3600,170),(3250,72),(1700,72),(1250,170),(900,300),(300,380)],wf,wr)
# 형제차/다른 세대 윤곽으로 대체 (모양 근사)
proxy={'hyundai-nexo':'hyundai-tucson','lexus-es':'lexus-es-7th','vw-touareg-7p':'vw-touareg','benz-glc-x253':'benz-glc',
'mini-countryman':'chevrolet-trax','genesis-g80-dh':'genesis-g80','kgm-tivoli':'chevrolet-trax','kgm-korando':'hyundai-tucson-tl',
'kgm-rexton':'kgm-torres','kgm-musso':'kgm-musso-ev','kgm-musso-q200':'kgm-musso-ev','hyundai-grandeur-ig':'hyundai-grandeur',
'hyundai-veloster-js':'hyundai-avante-ad','hyundai-accent-rb':'hyundai-avante-ad','hyundai-maxcruz':'hyundai-santafe-tm',
'hyundai-ioniq9':'kia-ev9','hyundai-santafe-dm':'hyundai-santafe-tm','kia-k5-jf':'kia-k5','kia-k7':'kia-k8','kia-tasman':'ford-ranger',
'renault-filante':'hyundai-santafe','chevrolet-trax-u200':'chevrolet-trax','toyota-alphard':'toyota-sienna','lexus-lm':'toyota-sienna',
'lincoln-navigator':'lincoln-navigator-4g'}
for k,v in proxy.items():
    if k in o and o[k].get('src','').startswith('hand'):continue
    d=dict(o[v]);d['src']='proxy:'+v;o[k]=d
json.dump(o,open('outlines.json','w'),separators=(',',':'),ensure_ascii=False);print(len(o),sum(1 for c in C if c not in o))
