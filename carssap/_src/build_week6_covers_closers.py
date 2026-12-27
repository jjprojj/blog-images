import sys, json, re
SRC='/home/claude/bi/carssap/_src'
sys.path.insert(0,SRC)
import cards as C
from art import car, svg, t
from playwright.sync_api import sync_playwright
from PIL import Image
import io, os
CARS={c['id']:c for c in json.load(open(SRC+'/cars_snapshot.json'))['cars']}
NAVY='#14213d'
THEME={'cream':('#f3ead9','#17140f','#c2410c'),'white':('#ffffff','#111827','#1d4ed8'),'orange':('#ffd9bf','#231208','#b83a0a')}
def side(i,x,g,s,col,stroke):
    c=CARS[i]; return car(x,g,c['length'],c['height'],c['wheelbase'],c,col,s,.4,fill=col,stroke=stroke,sw=7,wincol='#fff',winop=.75)
def page(th,label,body,foot):
    bg,fg,ac=THEME[th]
    return (f'<meta charset="utf-8"><body style="margin:0"><div id="c" style="width:1080px;height:1350px;box-sizing:border-box;padding:70px 72px 64px;background:{bg};color:{fg};font-family:\'Noto Sans CJK KR\',sans-serif;word-break:keep-all;overflow:hidden;display:flex;flex-direction:column">'
      f'<div style="display:flex;justify-content:space-between;font-weight:900;font-size:30px;letter-spacing:6px;border-bottom:5px solid {fg};padding-bottom:20px"><span>CARSSAP</span><span>{label}</span></div>'
      f'{body}<div style="margin-top:auto">{foot}</div></div>')
def foot_cover(th,txt):
    return f'<div style="display:flex;justify-content:space-between;align-items:center;font-size:38px;font-weight:700"><span>{txt}</span><span style="display:flex;align-items:center;gap:16px;font-weight:900;border-bottom:5px solid {THEME[th][2]};padding-bottom:8px"><img src="{C.LOGO}" style="width:60px;height:60px;border-radius:14px">카쌉</span></div>'
def cta(txt,th): return f'<div style="background:{THEME[th][2]};color:#fff;border-radius:26px;padding:36px;font-size:56px;font-weight:900;text-align:center">{txt}</div>'
def h(txt,size=112,top=56): return f'<div style="font-size:{size}px;font-weight:900;line-height:1.2;letter-spacing:-4px;margin-top:{top}px">{txt}</div>'
def em(s,th): return f'<span style="color:{THEME[th][2]}">{s}</span>'
def lst(items,th):
    o='<div style="margin-top:48px">'
    for n,s in enumerate(items,1):
        o+=f'<div style="display:flex;gap:30px;align-items:center;background:#fff;color:#17140f;border-radius:24px;padding:28px 32px;margin-top:22px;border:3px solid #00000018"><div style="width:70px;height:70px;flex:none;border-radius:50%;background:{THEME[th][2]};color:#fff;display:grid;place-items:center;font-size:42px;font-weight:900">{n}</div><div style="font-size:46px;font-weight:700;line-height:1.3">{s}</div></div>'
    return o+'</div>'
def vsme(i,name,col,stroke):
    g=300
    o=side(i,20,g,.095,col,stroke)
    o+=f'<g transform="translate(525,0)" opacity="1">'+f'<path d="M20,285 L20,235 Q30,205 100,195 L160,135 Q175,122 205,122 L320,122 Q350,124 372,150 L405,195 Q440,205 440,235 L440,285 Z" fill="none" stroke="#555" stroke-width="7" stroke-dasharray="20 14"/>'+t(230,240,90,'?','#555','middle')+'</g>'
    o+=f'<line x1="10" x2="990" y1="{g}" y2="{g}" stroke="#333" stroke-width="5"/>'+t(250,365,46,name,stroke,'middle')+t(755,365,46,'내 차','#555','middle')
    return f'<div style="margin-top:80px">{svg(390,o)}</div>'
# covers
bg,fg,ac=THEME['cream']
tank=('<rect x="385" y="20" width="230" height="56" rx="14" fill="#17140f"/><rect x="300" y="70" width="400" height="390" rx="56" fill="#fff" stroke="#17140f" stroke-width="12"/>'
 '<path d="M306,270 L694,270 L694,400 Q694,454 640,454 L360,454 Q306,454 306,400 Z" fill="#2fae8a"/>'
 '<path d="M270,190 L730,190 M270,370 L730,370" stroke="#c2410c" stroke-width="8" stroke-dasharray="20 12" fill="none"/>'+t(765,210,56,'MAX','#c2410c')+t(765,390,56,'MIN','#c2410c'))
cv={}
cv[22]=page('cream','차 실용 정보',h(f'냉각수,<br>{em("언제 어떻게","cream")}<br>확인할까?',124)+f'<div style="margin-top:60px">{svg(480,tank)}</div>',foot_cover('cream','넘겨서 확인 →'))
pod=''
for x,hh,n,col in ((80,220,'2','#93b4f5'),(380,320,'1','#1d4ed8'),(680,160,'3','#c3d5fa')):
    pod+=f'<rect x="{x}" y="{460-hh}" width="240" height="{hh}" rx="16" fill="{col}"/>'+t(x+120,460-hh+100,90,n,'#fff','middle')+t(x+120,460-hh-30,90,'?','#111827','middle')
cv[24]=page('white','숫자로 보는 자동차',h(f'바퀴 간격이<br>{em("가장 긴","white")}<br>국산차는?',112,40)+f'<div style="font-size:130px;font-weight:900;color:#1d4ed8;margin-top:6px;letter-spacing:-4px">TOP 5</div>'+f'<div style="width:84%;margin:0 auto">{svg(480,pod)}</div>',foot_cover('white','옆으로 넘겨 보세요 →'))
night=('<circle cx="220" cy="190" r="150" fill="#14213d"/><circle cx="285" cy="140" r="130" fill="#ffd9bf"/>'
 '<path d="M420,190 L560,190" stroke="#231208" stroke-width="16"/><path d="M535,150 L585,190 L535,230" fill="none" stroke="#231208" stroke-width="16"/>'
 '<circle cx="780" cy="190" r="95" fill="#ff8a1f"/>')
import math
for k in range(8):
    a=k*math.pi/4; night+=f'<line x1="{780+125*math.cos(a):.0f}" y1="{190+125*math.sin(a):.0f}" x2="{780+165*math.cos(a):.0f}" y2="{190+165*math.sin(a):.0f}" stroke="#ff8a1f" stroke-width="18" stroke-linecap="round"/>'
night+=t(220,430,60,'어젯밤 한 잔','#231208','middle')+t(780,430,60,'오늘 아침 운전','#231208','middle')
cv[25]=page('orange','교통규칙 · 숙취운전',h(f'어제 마셨는데<br>{em("아침 운전","orange")}<br>괜찮을까?',128)+f'<div style="margin-top:110px">{svg(460,night)}</div>',foot_cover('orange','넘겨서 확인 →'))
def bottle(x,col,label): return (f'<rect x="{x+100}" y="20" width="120" height="50" rx="12" fill="#17140f"/><rect x="{x}" y="65" width="320" height="390" rx="48" fill="#fff" stroke="#17140f" stroke-width="12"/><rect x="{x+6}" y="230" width="308" height="219" rx="40" fill="{col}"/>'+t(x+160,380,120,label,'#fff','middle'))
cv[26]=page('cream','겨울 워셔액',h(f'겨울 워셔액,<br>{em("아무거나","cream")}<br>넣어도 될까?',124)+f'<div style="margin-top:80px">{svg(480,bottle(120,"#2563eb","?")+bottle(560,"#c2410c","?"))}</div>',foot_cover('cream','넘겨서 확인 →'))
# closers
cl={}
def save(th): return f'<div style="display:inline-block;align-self:flex-start;margin-top:48px;background:{THEME[th][2]};color:#fff;border-radius:99px;padding:12px 36px;font-size:40px;font-weight:900">저장해 두세요</div>'
cl[22]=page('cream','7 / 7',save('cream')+h('냉각수 확인<br>이 4가지만',104,28)+lst(['엔진이 <b>식었을 때</b> 확인','통의 <b>두 선 사이</b>면 정상','뜨거울 때 <b>뚜껑 열지 않기</b>','섞는 물은 <b>수돗물·증류수</b>'],'cream'),'<div style="font-size:32px;text-align:center;color:#6d6455">현대·기아 오너스 매뉴얼 안내 · 차종마다 달라요</div>')
cl[23]=page('white','7 / 7',h(f'내 차와 나란히 세우면<br>{em("어느 쪽이 더 길까?","white")}',88,80)+vsme('hyundai-kona','코나','#2563eb','#163a8a'),cta('카쌉에서 겹쳐 보기 →','white'))
cl[24]=page('white','7 / 7',h(f'내 차와 1위를 겹치면<br>{em("얼마나 다를까?","white")}',92,80)+vsme('hyundai-staria','스타리아','#2563eb','#163a8a'),cta('카쌉에서 골라 보기 →','white'))
cl[25]=page('orange','7 / 7',h(f'어제 술자리 있던<br>분께 {em("이 장을","orange")}<br>{em("보내 주세요","orange")}',112,70)+lst(['0.03% 이상이면 <b>음주운전</b>','자고 일어났어도 <b>마찬가지</b>','남은 것 같으면 <b>택시·대중교통</b>'],'orange'),'<div style="font-size:32px;text-align:center">도로교통법 기준 · 2026년 12월 확인</div>')
cl[26]=page('cream','7 / 7',save('cream')+h('겨울 워셔액<br>체크 4가지',104,28)+lst(['<b>겨울용</b>을 넣기','라벨의 <b>어는 온도</b> 확인','아주 추우면 <b>유리부터</b> 데우기','<b>냉각수·부동액</b>은 넣지 않기'],'cream'),'<div style="font-size:32px;text-align:center;color:#6d6455">현대·기아 오너스 매뉴얼 안내 · 차종마다 달라요</div>')
jobs=[(n,'01',x) for n,x in cv.items()]+[(n,'07',x) for n,x in cl.items()]
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1350})
    for n,f,x in jobs:
        pg.set_content(x); pg.wait_for_timeout(300)
        over=pg.evaluate("document.getElementById('c').scrollHeight")
        if over>1351: print('OVER',n,f,over)
        Image.open(io.BytesIO(pg.screenshot())).convert('RGB').save(f'/home/claude/bi/carssap/{n}/{f}.jpg',quality=88)
    b.close()
def sheet(names,path):
    sh=Image.new('RGB',(432*len(names),540),'#888')
    for i,(n,f) in enumerate(names): sh.paste(Image.open(f'/home/claude/bi/carssap/{n}/{f}.jpg').resize((430,538)),(i*432,0))
    sh.save(path)
sheet([(n,'01') for n in range(22,27)],'cv.jpg'); sheet([(n,'07') for n in range(22,27)],'cl.jpg')
