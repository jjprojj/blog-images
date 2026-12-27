from w6v3_base import *
J={}
BLUE,BL,ORG,OL='#3b82f6','#9cc7ff','#ff7a3d','#ffc2a1'
K,S='hyundai-kona','kia-seltos'; k,s_=CARS[K],CARS[S]
def V(inner,h=690,w=936): return f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}">{inner}</svg>'
def T(x,y,sz,txt,col,a='middle'): return t(x,y,sz,txt,col,a)
def ground(g,col='#6b7aa3'): return f'<line x1="30" x2="906" y1="{g}" y2="{g}" stroke="{col}" stroke-width="5"/>'
sc=840/max(k['length'],s_['length']); X=48
def legend(y,a,b): return f'<circle cx="150" cy="{y}" r="16" fill="{BL}"/>'+T(180,y+15,44,a,BL,'start')+f'<circle cx="520" cy="{y}" r="16" fill="{OL}"/>'+T(550,y+15,42,b,OL,'start')
def over(g,a=K,b=S,s=sc,x=X): return side(a,x,g,s,BLUE,BL,.35)+side(b,x,g,s,ORG,OL,.3)
n=23
# 1 표지
J[n,1]=card(n,'크기 비교',f'코나와 셀토스<br>{em(n,"누가 더 클까?")}',panel(n,V(over(500)+ground(500)+legend(600,'코나','셀토스'))),'겹쳐 보면 어디가 얼마나 다른지 보여요','옆으로 넘겨 보세요 →')
# 2 길이
def st(y,i,c,l,name,lc): return T(48,y-int(CARS[i]['height']*sc*.76)-30,42,f'{name} {CARS[i]["length"]:,}mm',lc,'start')+side(i,X,y,sc*.76,c,l,.45)+ground(y)
lo=X+k['length']*sc*.76; hi=X+s_['length']*sc*.76
J[n,2]=card(n,'길이',f'길이는 셀토스가<br>{em(n,"8cm")} 더 길어요',panel(n,V(f'<rect x="{lo:.0f}" y="40" width="{hi-lo:.0f}" height="610" fill="#ffd84d"/>'+st(300,K,BLUE,BL,'코나',BL)+st(650,S,ORG,OL,'셀토스',OL))),'노란 부분이 두 차의 길이 차이예요')
# 3 높이
g=520; ya=g-k['height']*sc; yb=g-s_['height']*sc
hl=lambda y,c: f'<line x1="30" x2="906" y1="{y:.1f}" y2="{y:.1f}" stroke="{c}" stroke-width="5" stroke-dasharray="18 12"/>'
J[n,3]=card(n,'높이',f'높이는 셀토스가<br>{em(n,"2cm")} 더 높아요',panel(n,V(over(g)+ground(g)+hl(ya,BL)+hl(yb,OL)+legend(610,f'코나 {k["height"]:,}mm',f'셀토스 {s_["height"]:,}mm'))),'점선이 두 차의 지붕 높이예요')
# 4 바퀴 간격
import cards2 as V2
V2._O=json.load(open(SRC+'/outlines.json'))
g=420; o=over(g)+ground(g)
for i,c,dy in ((K,BL,50),(S,OL,100)):
    w=V2._O[i]; L=CARS[i]['length']; a=X+L*sc*w['wf']; b=X+L*sc*w['wr']
    o+=f'<line x1="{a:.1f}" x2="{b:.1f}" y1="{g+dy}" y2="{g+dy}" stroke="{c}" stroke-width="12"/>'+''.join(f'<line x1="{x:.1f}" x2="{x:.1f}" y1="{g+dy-20}" y2="{g+dy+20}" stroke="{c}" stroke-width="7"/>' for x in (a,b))
J[n,4]=card(n,'TIP',f'바퀴 간격은<br>셀토스가 {em(n,"3cm")} 길어요',panel(n,V(o+legend(610,'코나 2,660mm','셀토스 2,690mm'))),'뒷좌석 무릎 공간에 영향이 커요','앉아 보고 고르는 게 가장 정확해요')
# 5,6 막대 + 차
def bars(a,b,la,lb):
    m=max(a,b); o=''
    for x,v,l,name,i,c,lc in ((90,a,la,'코나',K,BLUE,BL),(516,b,lb,'셀토스',S,ORG,OL)):
        hh=340*v/m; y=480-hh
        o+=f'<rect x="{x+35}" y="{y:.0f}" width="260" height="{hh:.0f}" rx="18" fill="{lc}"/>'+T(x+165,y-28,76,l,lc)+side(i,x+5,620,320/CARS[i]['length'],c,lc,.5)+T(x+165,672,42,name,'#fff')
    return V(o)
J[n,5]=card(n,'연료비',f'1년 연료비는<br>{em(n,"17만 원")} 차이',panel(n,bars(199,216,'199만','216만')),'코나 2.0이 덜 들어요','연 15,000km, 휘발유 1,800원/L · 코나 2.0, 셀토스 1.6 터보')
J[n,6]=card(n,'시작가',f'시작가는<br>{em(n,"119만 원")} 차이',panel(n,bars(2393,2512,'2,393만','2,512만')),'코나가 더 낮아요','가솔린 가장 낮은 등급 기준 · 카쌉 데이터 2026년 11월')
# 7 마지막
def mine(x,g,w,col):
    s=w/440
    return f'<g transform="translate({x},{g-285*s}) scale({s})"><path d="M20,285 L20,235 Q30,205 100,195 L160,135 Q175,122 205,122 L320,122 Q350,124 372,150 L405,195 Q440,205 440,235 L440,285 Z" fill="none" stroke="{col}" stroke-width="9" stroke-dasharray="24 16"/></g>'
def chips(n,items):
    bg,fg,ac,pn,mu=TH[n]
    return '<div style="display:flex;gap:18px;margin-top:22px">'+''.join(f'<div style="flex:1;background:{pn};border-radius:28px;padding:22px 8px;text-align:center"><div style="font-size:32px;font-weight:700;color:{mu}">{a}</div><div style="font-size:60px;font-weight:900;color:{ac};margin-top:4px">{b}</div></div>' for a,b in items)+'</div>'
def closer(n,i,name,col,lc,items,btn):
    g=370; L=CARS[i]['length']; s=840/L
    o=side(i,48,g,s,col,lc,.55)+mine(70,g,780,TH[n][1])+ground(g)+T(468,g-110,120,'?',TH[n][1])+f'<circle cx="190" cy="425" r="15" fill="{lc}"/>'+T(218,439,40,name,TH[n][1],'start')+T(560,439,40,'┅  내 차',TH[n][1],'start')
    return panel(n,V(o,470),0,480)+chips(n,items)
J[n,7]=card(n,'내 차 비교',f'내 차와 겹쳐 보면<br>{em(n,"얼마나 다를까?")}',closer(23,K,'코나',BLUE,BL,[('길이','8cm'),('높이','2cm'),('1년 연료비','17만 원')],''),'프로필 링크 카쌉에서 내 차를 골라 겹쳐 보세요','위 숫자는 코나와 셀토스의 차이예요')
# ===== 24 순위
n=24; NAVY='#111827'
R=[('1','스타리아',3275,'hyundai-staria'),('2','G90',3180,'genesis-g90'),('3','아이오닉 9',3130,'hyundai-ioniq9'),('4','EV9',3100,'kia-ev9'),('5','카니발',3090,'kia-carnival')]
A,AL='#1d4ed8','#163a8a'
def num(x,y,r,v,c='#1d4ed8'): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'+T(x,y+r*.38,int(r*1.1),v,'#fff')
o=''
for x,h,rk,c in ((90,250,'2','#93b4f5'),(348,360,'1','#1d4ed8'),(606,190,'3','#c3d5fa')):
    o+=f'<rect x="{x}" y="{600-h}" width="240" height="{h}" rx="18" fill="{c}"/>'+T(x+120,600-h+115,100,rk,'#fff')+T(x+120,600-h-30,110,'?',NAVY)
J[n,1]=card(n,'TOP 5',f'바퀴 간격이 가장 긴<br>{em(n,"국산차는?")}',panel(n,V(o)),'앞바퀴와 뒷바퀴 사이를 줄 세워 봤어요','옆으로 넘겨 보세요 →')
def row(i,y,h):
    rk,nm,v,cid=R[i]
    return num(62,y+h/2,36,rk)+side(cid,125,y+h*.74,250/CARS[cid]['length'],'#3b82f6',AL,.35)+T(410,y+h/2+18,52,nm,NAVY,'start')+T(894,y+h/2+24,72,f'{v:,}','#1d4ed8','end')
def rows(ix,h): 
    return V(''.join(row(i,20+k_*h,h)+(f'<line x1="30" x2="906" y1="{20+(k_+1)*h}" y2="{20+(k_+1)*h}" stroke="#dbe2f0" stroke-width="3"/>' if k_<len(ix)-1 else '') for k_,i in enumerate(ix)))
J[n,2]=card(n,'1위 ~ 3위',f'가장 긴 차는<br>{em(n,"스타리아")}예요',panel(n,rows([0,1,2],216)),'단위는 mm, 숫자가 클수록 길어요','현대·기아·제네시스 승용 기준')
J[n,3]=card(n,'한눈에 보기',f'TOP 5를<br>{em(n,"한 장으로")}',panel(n,rows([0,1,2,3,4],130)),'저장해 두고 비교해 보세요','트럭과 단종이 정해진 K9은 뺐어요 · G90은 기본형')
g=420; a,b='hyundai-staria','genesis-g90'; s=840/CARS[a]['length']
o=side(a,48,g,s,'#3b82f6',AL,.3)+side(b,48,g,s,'#ff7a3d','#b83a0a',.3)+ground(g,'#9aa6c0')
for i,c,dy in ((a,AL,50),(b,'#b83a0a',100)):
    w=V2._O[i]; L=CARS[i]['length']; p=48+L*s*w['wf']; q=48+L*s*w['wr']
    o+=f'<line x1="{p:.1f}" x2="{q:.1f}" y1="{g+dy}" y2="{g+dy}" stroke="{c}" stroke-width="12"/>'+''.join(f'<line x1="{x:.1f}" x2="{x:.1f}" y1="{g+dy-20}" y2="{g+dy+20}" stroke="{c}" stroke-width="7"/>' for x in (p,q))
o+=f'<circle cx="120" cy="610" r="16" fill="{AL}"/>'+T(150,625,44,'스타리아 3,275',AL,'start')+f'<circle cx="580" cy="610" r="16" fill="#b83a0a"/>'+T(610,625,44,'G90 3,180','#b83a0a','start')
J[n,4]=card(n,'TIP',f'바퀴 간격이 길면<br>{em(n,"실내에 유리해요")}',panel(n,V(o)),'좌석 배치에 따라서도 달라요')
o=''
for x,cid,nm,v,c in ((60,'hyundai-staria','스타리아',3275,'#1d4ed8'),(500,'kia-carnival','카니발',3090,'#93b4f5')):
    h=340*v/3275
    o+=f'<rect x="{x+60}" y="{480-h:.0f}" width="260" height="{h:.0f}" rx="18" fill="{c}"/>'+T(x+190,480-h-28,72,f'{v:,}','#1d4ed8')+side(cid,x+20,620,340/CARS[cid]['length'],'#3b82f6',AL,.35)+T(x+190,672,42,nm,NAVY)
J[n,5]=card(n,'1위와 5위',f'두 차의 차이는<br>{em(n,"18.5cm")}',panel(n,V(o)),'스타리아 3,275mm, 카니발 3,090mm','막대는 바퀴 간격(mm)')
def pc(ic,col,head,sub):
    return f'<div style="height:333px;border-radius:36px;background:#fff;box-shadow:0 12px 34px rgba(0,0,0,.10);display:flex;align-items:center;gap:40px;padding:0 48px;box-sizing:border-box"><div style="width:170px;height:170px;flex:none;border-radius:50%;background:{col};color:#fff;display:grid;place-items:center;font-size:56px;font-weight:900">{ic}</div><div><div style="font-size:64px;font-weight:900;line-height:1.25">{head}</div><div style="font-size:36px;font-weight:700;color:#5b6478;margin-top:12px">{sub}</div></div></div>'
J[n,6]=card(n,'TIP',f'길면 좋기만<br>{em(n,"할까요?")}',pc('장점','#1d4ed8','실내가<br>넉넉해지기 쉬워요','좌석 배치에 따라 달라요')+'<div style="height:24px"></div>'+pc('주의','#c2410c','좁은 길에선<br>크게 돌 수 있어요','회전 반경은 차마다 확인해요'),'좁은 주차장을 자주 가면 시승해 보세요')
J[n,7]=card(n,'내 차 비교',f'내 차와 1위를 겹치면<br>{em(n,"얼마나 다를까?")}',closer(24,'hyundai-staria','스타리아','#3b82f6',AL,[('길이',f'{CARS["hyundai-staria"]["length"]:,}'),('높이',f'{CARS["hyundai-staria"]["height"]:,}'),('바퀴 간격','3,275')],''),'프로필 링크 카쌉에서 내 차를 골라 겹쳐 보세요','위 숫자는 스타리아 크기(mm)')
render(J); sheet([23,24],'s.jpg')
