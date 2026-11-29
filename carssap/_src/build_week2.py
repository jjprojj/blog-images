import sys, json, os
sys.path.insert(0, os.path.dirname(__file__))
from art import *
import cards as C
OUT = sys.argv[1]
P = '../photos/'
cars = {c['id']: c for c in json.load(open('/tmp/claude-0/-home-claude/3652d4d0-4560-5f07-94a5-712e177f3ee5/scratchpad/shape/cars_min.json'))}
def D(i):
    c = dict(cars[i]); c['L'] = c['length']; c['H'] = c['height']; c['wb'] = c['wheelbase']; return c
def S(cls, inner): return C.slide(cls, inner)
def top(l, n): return C.top(l, n)
def art_(x): return C.art_box(x)
CM = '카쌉 · 자동차 크기 비교'; RK = '카쌉 · 숫자로 보는 자동차'
def cta(t='프로필 링크 · 카쌉에서 확인'): return f'<div class="cta">{t}</div>'
# ---------- 3: 아반떼 vs 셀토스 ----------
A, B = D('hyundai-avante'), D('kia-seltos')
ov = lambda a, b, na, nb, fo=.2: overlay(a, b, a, b, names=(na, nb), fo=fo)[0]
p3 = [
 S('cmp', top(CM,1)+'<div class="big">아반떼 vs 셀토스<br>크기 겹쳐 보기</div>'+art_(ov(A,B,'아반떼','셀토스'))),
 S('cmp', top(CM,2)+'<div class="mid">길이는 아반떼가<br><span class="a">33.5cm</span> 더 길어요</div>'+art_(stack(A,B,A,B,('아반떼','셀토스')))+'<div class="sm">노란 부분이 길이 차이예요</div>'),
 S('cmp', top(CM,3)+'<div class="mid">높이는 셀토스가<br><span class="b">17.5cm</span> 더 높아요</div>'+art_(roofs(A,B,A,B,('아반떼','셀토스')))+'<div class="sm">점선이 지붕 높이예요</div>'),
 S('cmp', top(CM,4)+'<div class="mid">1년 연료비는<br><span class="b">26만 원</span> 차이</div>'+art_(bars(0,0,178,204,'178만','204만','아반떼','셀토스'))+'<div class="sm">연 15,000km, 휘발유 1,700원/L 기준</div>'),
 S('cmp', top(CM,5)+'<div class="mid">시작가는<br><span class="b">114만 원</span> 차이</div>'+art_(bars(0,0,2398,2512,'2,398만','2,512만','아반떼','셀토스'))+cta())]
# ---------- 6: 캐스퍼 vs 레이 ----------
A, B = D('hyundai-casper'), D('kia-ray')
p6 = [
 S('cmp', top(CM,1)+'<div class="big">캐스퍼 vs 레이<br>크기 겹쳐 보기</div>'+art_(ov(A,B,'캐스퍼','레이'))),
 S('cmp', top(CM,2)+'<div class="mid">길이는<br><span class="a">똑같아요</span></div>'+art_(stack(A,B,A,B,('캐스퍼','레이')))+'<div class="sm">둘 다 3,595mm예요</div>'),
 S('cmp', top(CM,3)+'<div class="mid">높이는 레이가<br><span class="b">12.5cm</span> 더 높아요</div>'+art_(roofs(A,B,A,B,('캐스퍼','레이')))+'<div class="sm">점선이 지붕 높이예요</div>'),
 S('cmp', top(CM,4)+'<div class="mid">앞뒤 바퀴 간격은<br>레이가 <span class="b">12cm</span> 더 길어요</div>'+art_(bars(0,0,2400,2520,'2,400','2,520','캐스퍼','레이'))+'<div class="sm">단위는 mm예요</div>'),
 S('cmp', top(CM,5)+'<div class="mid">1년 연료비는<br><span class="b">20만 원</span> 차이</div>'+art_(bars(0,0,178,198,'178만','198만','캐스퍼','레이'))+cta())]
# ---------- 4: 하이브리드 TOP5 ----------
def rowsvg2(rows, hi=None):
    o = ''
    for i, (rk, nm, v, cid) in enumerate(rows):
        c = D(cid); y = i*170+10
        if hi == i: o += f'<rect x="10" y="{y}" width="980" height="160" rx="26" fill="#fff" fill-opacity=".55"/>'
        o += f'<circle cx="64" cy="{y+80}" r="36" fill="#1a1a1a"/>'+t(64,y+96,42,rk,YEL,'middle')
        o += car(105,y+135,c['L'],c['H'],c['wb'],c,'#f7f7f7',.058*4765/4765*1.0,.95,sw=2.5,stroke='#444')
        o += t(395,y+98,60,nm,'#1a1a1a')+t(975,y+102,86,v,'#1a1a1a','end')
    return svg(len(rows)*170+10, o)
R = {'rk':[(1,'아반떼','21.2','hyundai-avante'),(2,'프리우스','20.9','toyota-prius'),(3,'니로','20.2','kia-niro')],
     'r4':[(4,'코나','19.8','hyundai-kona'),(4,'K5','19.8','kia-k5')]}
av = {'id':'generic-sedan','body':'세단','length':4700,'height':1470,'wheelbase':2760}; av['L']=4700; av['H']=1470; av['wb']=2760
cov = car(70,360,av['L'],av['H'],av['wb'],av,'#1a1a1a',860/av['L'],.16,sw=5)+f'<line x1="40" x2="960" y1="360" y2="360" stroke="#1a1a1a" stroke-opacity=".5" stroke-width="4"/>'
p4 = [
 S('rank', top(RK,1)+'<div class="big">하이브리드<br>연비 TOP 5</div>'+art_(svg(440,cov+t(500,440,120,'21.2','#1a1a1a','middle')))+'<div class="sm">아반떼 하이브리드, 단위 km/L</div>'),
 S('rank', top(RK,2)+'<div class="mid">연비 좋은 차<br>1위부터 3위</div>'+art_(rowsvg2(R['rk']))+'<div class="sm">숫자는 km/L, 클수록 좋아요</div>'),
 S('rank', top(RK,3)+'<div class="mid">4위는 공동이에요</div>'+art_(rowsvg2(R['r4'],0 if False else None))+'<div class="sm">코나와 K5가 19.8로 같아요</div>'),
 S('rank', top(RK,4)+'<div class="mid">아반떼 연료비<br>1년 <b>58만 원</b> 절약</div>'+art_(bars(0,0,178,120,'178만','120만','가솔린','하이브리드','#555','#1a1a1a',fill='#1a1a1a'))+'<div class="sm">연 15,000km, 휘발유 1,700원/L 기준</div>'),
 S('rank', top(RK,5)+'<div class="mid">대신 시작가는<br><b>544만 원</b> 더 비싸요</div>'+art_(bars(0,0,544,58,'544만','58만','추가 가격','연 절약','#1a1a1a','#555',fill='#1a1a1a'))+'<div class="sm">연료비로 메우려면 약 9년이 걸려요</div>'+'<div class="cta">프로필 링크 · 카쌉에서 확인</div>')]
# ---------- 실용 ----------
def prac(photos, f, a, b, c, d, e):
    return [C.photo_cover(P+photos[0], *f[0:0]) ] 
p2 = [
 C.photo_cover(P+'070.jpg','카쌉 · 차 실용 정보','겨울 아침','앞유리<br>성에 <em>제거</em>','뜨거운 물은 <em class="no">안 돼요</em>','저장해 두세요'),
 C.photo_steps(P+'061.jpg','2/5','1단계 · 따뜻한 바람','<em>따뜻한</em> 바람',['시동 걸고 <em>성에 제거</em> 버튼을 눌러요','바람이 <em>따뜻해질 때까지</em> 기다려요','앞유리가 <em>맑아지면</em> 출발해요']),
 C.photo_big(P+'113.jpg','3/5','2단계 · 절대 안 돼요','뜨거운 물은<br><em class="no">쓰지 마세요</em>','찬 유리가 갑자기 달궈지면 <em class="no">갈라질 수</em> 있어요',blur=False),
 C.photo_steps(P+'006.jpg','4/5','3단계 · 얼음 밀어내기','얼음 <em>밀어내기</em>',['<em>플라스틱 긁개</em>만 써요','<em>가장자리</em>부터 살살 밀어요','옆유리, 거울, <em>지붕</em>도 치워요']),
 C.photo_cover(P+'096.jpg','카쌉 · 차 실용 정보','와이퍼가 얼었다면','녹은 뒤에<br><em>켜세요</em>','얼어 있을 때 켜면 <em class="no">고무가 상해요</em>','사용설명서 확인')]
p5 = [
 C.photo_cover(P+'020.jpg','카쌉 · 차 실용 정보','사고가 났다면','당황하지<br>말고<br><em>이 순서로</em>','차를 멈추고 <em>사람부터</em> 살펴요','저장해 두세요'),
 C.photo_steps(P+'050.jpg','2/5','1단계 · 안전부터','멈추고 <em>살피기</em>',['바로 <em>차를 세워요</em>','다친 사람이 있으면 <em>119</em>에 신고해요','<em>비상등</em>을 켜고 안전한 곳으로 피해요']),
 C.photo_steps(P+'105.jpg','3/5','2단계 · 현장 남기기','<em>사진</em>과 <em>연락처</em>',['<em>번호판, 파손 부위</em>, 현장을 찍어요','상대 <em>이름, 연락처</em>, 차량번호','<em>목격자</em> 연락처도 받아요']),
 C.photo_steps(P+'138.jpg','4/5','3단계 · 연락하기','<em>보험사</em>에 먼저',['내 <em>보험사</em>에 먼저 알려요','다친 사람이 있거나 도망가면 <em>112</em>도','인정해도 <em class="no">바로 떠나지</em> 마세요']),
 C.photo_cover(P+'036.jpg','카쌉 · 차 실용 정보','고속도로라면','가드레일<br><em>밖으로</em>','차가 안 움직이면 한국도로공사 <em>1588-2504</em>','사용설명서 확인')]
for n, cs in ((2,p2),(3,p3),(4,p4),(5,p5),(6,p6)):
    C.render(cs, os.path.join(OUT, str(n)))
print('done')
