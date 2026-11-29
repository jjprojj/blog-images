import sys,json,os,shutil
sys.path.insert(0,os.path.dirname(__file__))
from art import *
import re,json as _j
import cards as C, cards2 as V
OUT=sys.argv[1]
cars={c['id']:c for c in json.load(open('/tmp/claude-0/-home-claude/3652d4d0-4560-5f07-94a5-712e177f3ee5/scratchpad/shape/cars_min.json'))}
def D(i):
    c=dict(cars[i]);c['L']=c['length'];c['H']=c['height'];c['wb']=c['wheelbase'];return c
P='../photos/'
I=V.inner; A_=C.art_box
def cmp_(n,A,B,na,nb,t2,t3,t4,t5):
    return [
     I(2,f'<div class="mid">{t2[0]}</div>'+A_(V.stack_d(A,B,na,nb))+f'<div class="sm">{t2[1]}</div>'),
     I(3,f'<div class="mid">{t3[0]}</div>'+A_(V.roofs_d(A,B,na,nb))+f'<div class="sm">{t3[1]}</div>'),
     I(4,f'<div class="mid">{t4[0]}</div>'+A_(V.bars_d(*t4[2]))+f'<div class="sm">{t4[1]}</div>'),
     I(5,f'<div class="mid">{t5[0]}</div>'+A_(V.bars_d(*t5[2]))+f'<div class="sm">{t5[1]}</div>',True)]
plans={}
WB=True
A,B=D('hyundai-avante'),D('kia-seltos')
plans[3]=cmp_(3,A,B,'아반떼','셀토스',
 ('길이는 아반떼가<br><span class="a">33.5cm</span> 더 길어요','노란 부분이 길이 차이예요'),
 ('높이는 셀토스가<br><span class="b">17.5cm</span> 더 높아요','점선이 지붕 높이예요'),
 ('1년 연료비는<br><span class="b">26만 원</span> 차이','연 15,000km, 휘발유 1,700원/L 기준',(178,204,'178만','204만','아반떼','셀토스')),
 ('시작가는<br><span class="b">114만 원</span> 차이','아반떼 가솔린 2.0, 셀토스 가솔린 1.6 터보 기준',(2398,2512,'2,398만','2,512만','아반떼','셀토스')))
A,B=D('hyundai-casper'),D('kia-ray')
plans[6]=cmp_(6,A,B,'캐스퍼','레이',
 ('길이는<br><span class="y">똑같아요</span>','둘 다 3,595mm예요'),
 ('높이는 레이가<br><span class="b">12.5cm</span> 더 높아요','점선이 지붕 높이예요'),
 ('앞뒤 바퀴 간격은<br>레이가 <span class="b">12cm</span> 더 길어요','x',(2400,2520,'2,400','2,520','캐스퍼','레이')),
 ('1년 연료비는<br><span class="b">20만 원</span> 차이','연 15,000km, 휘발유 1,700원/L 기준',(178,198,'178만','198만','캐스퍼','레이')))
R1=[(1,'아반떼','21.2','hyundai-avante'),(2,'프리우스','20.9','toyota-prius'),(3,'니로','20.2','kia-niro')]
R2=[(4,'코나','19.8','hyundai-kona'),(4,'K5','19.8','kia-k5')]
plans[4]=[
 I(2,'<div class="mid">연비 좋은 차<br>1위부터 3위</div>'+A_(V.rows_d(R1,D))+'<div class="sm">숫자는 km/L, 클수록 좋아요</div>'),
 I(3,'<div class="mid">4위는 <span class="y">공동</span>이에요</div>'+A_(V.rows_d(R2,D))+'<div class="sm">코나와 K5가 19.8로 같아요</div>'),
 I(4,'<div class="mid">아반떼 연료비<br>1년 <span class="y">58만 원</span> 절약</div>'+A_(V.bars_d(178,120,'178만','120만','가솔린','하이브리드','#8ea0c8','#ffd84d'))+'<div class="sm">연 15,000km, 휘발유 1,700원/L 기준</div>'),
 I(5,'<div class="mid">대신 시작가는<br><span class="y">544만 원</span> 더 비싸요</div>'+A_(V.bars_d(544,58,'544만','58만','추가 가격','연 절약','#8ea0c8','#ffd84d'))+'<div class="sm">연료비로 메우려면 약 9년이 걸려요</div>',True)]
plans[2]=[
 V.steps2(P+'061.jpg',2,'1단계 · 따뜻한 바람','<em>따뜻한</em> 바람',['시동 걸고 <em>성에 제거</em> 버튼을 눌러요','바람이 <em>따뜻해질 때까지</em> 기다려요','앞유리가 <em>맑아지면</em> 출발해요']),
 V.photo2(P+'113.jpg','카쌉 · 차 실용 정보','2단계 · 절대 안 돼요','뜨거운 물은<br><em class="no">쓰지 마세요</em>','찬 유리가 갑자기 달궈지면 <em class="no">갈라질 수</em> 있어요','',False),
 V.steps2(P+'006.jpg',4,'3단계 · 얼음 밀어내기','얼음 <em>밀어내기</em>',['<em>플라스틱 긁개</em>만 써요','<em>가장자리</em>부터 살살 밀어요','옆유리, 거울, <em>지붕</em>도 치워요']),
 V.photo2(P+'096.jpg','카쌉 · 차 실용 정보','와이퍼가 얼었다면','녹은 뒤에<br><em>켜세요</em>','얼어 있을 때 켜면 <em class="no">고무가 상해요</em>','사용설명서 확인')]
plans[5]=[
 V.steps2(P+'050.jpg',2,'1단계 · 안전부터','멈추고 <em>살피기</em>',['바로 <em>차를 세워요</em>','다친 사람이 있으면 <em>119</em>에 신고해요','<em>비상등</em>을 켜고 안전한 곳으로 피해요']),
 V.steps2(P+'105.jpg',3,'2단계 · 현장 남기기','<em>사진</em>과 <em>연락처</em>',['<em>번호판, 파손 부위</em>, 현장을 찍어요','상대 <em>이름, 연락처</em>, 차량번호','<em>목격자</em> 연락처도 받아요']),
 V.steps2(P+'138.jpg',4,'3단계 · 연락하기','<em>보험사</em>에 먼저',['내 <em>보험사</em>에 먼저 알려요','다친 사람이 있거나 도망가면 <em>112</em>도','인정해도 <em class="no">바로 떠나지</em> 마세요']),
 V.photo2(P+'036.jpg','카쌉 · 차 실용 정보','고속도로라면','가드레일<br><em>밖으로</em>','차가 안 움직이면 한국도로공사 <em>1588-2504</em>','사용설명서 확인')]
_O=_j.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'outlines.json')))
V._O=_O
A3,B3=D('hyundai-avante'),D('kia-seltos'); A6,B6=D('hyundai-casper'),D('kia-ray')
def ins(n,pos,card): plans[n].insert(pos,card)
ins(6,3,V.tip_card(0,'바퀴 간격이 길면<br><span class="y">실내가 넓어요</span>',V.wb_d(A6,B6,'캐스퍼','레이'),['보통 뒷좌석 무릎 공간이 넉넉해져요','단, 천장 높이와 좌석 구조도 영향을 줘요']))
ins(3,2,V.tip_card(0,'셀토스는 <span class="y">기계식</span><br>주차장 확인',V.park_d(A3,B3,'아반떼','셀토스'),['기계식 주차장은 높이 제한이 있어요','입구 표지의 제한 높이를 꼭 보세요']))
ins(4,2,V.tip_card(0,'하이브리드는<br><span class="y">시내</span>에서 더 유리해요',V.city_d(),['멈췄다 가는 길에서 전기모터가 도와줘요','내 주행이 시내 위주인지 먼저 떠올려요']))
ins(2,1,V.steps2(P+'070.jpg',0,'TIP · 더 빨리 걷어내려면','<em>에어컨</em>도 켜세요',['성에 제거 때 <em>에어컨(A/C)</em>도 켜요','공기 순환은 <em>외부 공기</em>로 두어요','습기가 빨리 마르고 <em>김 서림</em>도 줄어요'],'차종마다 달라요. 사용설명서 확인').replace('0/5','0/6'))
ins(5,3,V.steps2(P+'020.jpg',0,'TIP · 잊기 쉬운 것','<em>블랙박스</em> 영상',['사고 영상은 <em>바로 백업</em>해요','메모리카드를 계속 쓰면 <em>덮어써져요</em>','영상은 <em>보험 접수</em> 때 도움이 돼요'],'차종마다 달라요. 사용설명서 확인').replace('0/5','0/6'))
for _n in plans:
    plans[_n]=[re.sub(r'>(\d)/[56]<',lambda m,i=i:f'>{i+2}/6<',c) for i,c in enumerate(plans[_n])]
_c=plans[6][2]
plans[6][2]=I(4,'<div class="mid">앞뒤 바퀴 간격은<br>레이가 <span class="b">12cm</span> 더 길어요</div>'+A_(V.wb_d(A6,B6,'캐스퍼','레이'))+'<div class="sm">선이 앞뒤 바퀴 중심 사이 간격이에요</div>').replace('4/5','4/6')
plans[6][3]=V.tip_card(5,'바퀴가 더 바깥에 있으면<br><span class="y">실내가 넓어요</span>',V.wheels_d(A6,B6,'캐스퍼','레이'),['노란 부분이 바퀴 위치 차이예요','보통 뒷좌석 무릎 공간이 넉넉해져요'])
def closer(q,art,big,sub):
    return C.slide('v2','<div class="top"><b>CARSSAP</b><span class="pg">7/7</span></div>'
      f'<div class="mid" style="margin-top:3cqw">{q}</div>'+A_(art)
      +f'<div class="mid" style="margin-top:1cqw;font-size:10cqw;color:#ffd84d;text-align:center">{big}</div><div class="sm" style="text-align:center">{sub}</div>'
      +'<div class="cta" style="margin-top:3cqw">정답은 카쌉에서 확인 →</div>')
G=V.BL
def tall_d(A,B,na,nb):
    s=800/max(A['L'],B['L']); g=int(max(A['H'],B['H'])*s)+30
    o=V.car(70,g,A['L'],A['H'],A['wb'],A,'#2f7be0',s,.4,fill='#2f7be0',stroke=V.BL,sw=6,wincol='#0b1226',winop=.3)+V.car(70,g,B['L'],B['H'],B['wb'],B,'#ff7a3d',s,.25,fill='#ff7a3d',stroke=V.OR,sw=6,wincol='#0b1226',winop=.3)+V._g(g)
    for col,H in ((V.BL,A['H']),(V.OR,B['H'])):
        y=g-H*s; o+=f'<line x1="40" x2="960" y1="{y:.1f}" y2="{y:.1f}" stroke="{col}" stroke-width="5" stroke-dasharray="16 10"/>'
    o+=t(60,g+80,54,na,V.BL)+t(940,g+80,54,nb,V.OR,'end')
    return svg(g+110,o)
def len2_d(S,Bg,ns,nb):
    s=900/(2*S['L']); h=Bg['H']*s; g1=int(S['H']*s)+30; g2=g1+int(Bg['H']*s)+90
    o=V.car(50,g1,S['L'],S['H'],S['wb'],S,'#2f7be0',s,.4,fill='#2f7be0',stroke=V.BL,sw=6,wincol='#0b1226',winop=.3)+V.car(50+S['L']*s,g1,S['L'],S['H'],S['wb'],S,'#2f7be0',s,.4,fill='#2f7be0',stroke=V.BL,sw=6,wincol='#0b1226',winop=.3)+V._g(g1)
    o+=V.car(50,g2,Bg['L'],Bg['H'],Bg['wb'],Bg,'#ff7a3d',s,.4,fill='#ff7a3d',stroke=V.OR,sw=6,wincol='#0b1226',winop=.3)+V._g(g2)
    o+=t(60,g2+60,50,f'{nb}',V.OR)+t(940,g1+60,50,f'{ns} 2대',V.BL,'end')
    return svg(g2+80,o)
CY,CA,GC,P9=D('tesla-cybertruck'),D('hyundai-casper'),D('benz-g-class'),D('porsche-911')
LEN=closer('가장 큰 차와 가장 작은 차<br>길이 차이는 <span class="y">몇 cm?</span>',V.vs_art(CY,CA,'제일 큰 차','제일 작은 차'),'? cm','카쌉에 있는 차 중에서')
HGT=closer('스포츠카와 G클래스<br>지붕 높이 차이는?',tall_d(GC,P9,'G클래스','911'),'? cm','같은 땅 위에 세워 보면')
TWO=closer('경차 2대를 이어 세우면<br>가장 큰 트럭보다 <span class="y">길까?</span>',len2_d(CA,CY,'캐스퍼','사이버트럭'),'?','이어 붙인 길이 vs 트럭 길이')
CL={3:LEN,6:HGT,4:TWO,2:HGT,5:LEN}
for _n in plans:
    plans[_n]=[c.replace('<div class="cta">프로필 링크 · 카쌉에서 확인</div>','') for c in plans[_n]]
    plans[_n].append(CL[_n])
    plans[_n]=[re.sub(r'>(\d)/[567]<',lambda m:f'>{m.group(1)}/7<',c) for c in plans[_n]]
cov={3:1,6:2,4:3,2:4,5:5}
for n,cs in plans.items():
    d=os.path.join(OUT,str(n)); C.render(cs,d+'_t')
    os.makedirs(d,exist_ok=True)
    shutil.copy(f'/tmp/v2/0{cov[n]}.jpg',d+'/01.jpg')
    for k in range(6): shutil.move(f'{d}_t/0{k+1}.jpg',f'{d}/0{k+2}.jpg')
    shutil.rmtree(d+'_t')
print('ok')
