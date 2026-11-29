import sys,json,os,shutil
sys.path.insert(0,os.path.dirname(__file__))
from art import *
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
 ('앞뒤 바퀴 간격은<br>레이가 <span class="b">12cm</span> 더 길어요','단위는 mm예요',(2400,2520,'2,400','2,520','캐스퍼','레이')),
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
cov={3:1,6:2,4:3,2:4,5:5}
for n,cs in plans.items():
    d=os.path.join(OUT,str(n)); C.render(cs,d+'_t')
    os.makedirs(d,exist_ok=True)
    shutil.copy(f'/tmp/v2/0{cov[n]}.jpg',d+'/01.jpg')
    for k in range(4): shutil.move(f'{d}_t/0{k+1}.jpg',f'{d}/0{k+2}.jpg')
    shutil.rmtree(d+'_t')
print('ok')
