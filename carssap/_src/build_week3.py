"""2026-12-07 주 (번호 7~11) 카드 7장씩. 실행: python3 build_week3.py /tmp/w3  (live cars.json은 /tmp/w/cars.json)"""
import sys, json, os, re, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from art import *
import cards as C, cards2 as V
OUT = sys.argv[1]
cars = {c['id']: c for c in json.load(open('/tmp/w/cars.json'))['cars']}
V._O = json.load(open(os.path.join(HERE, 'outlines.json')))
def D(i):
    c = dict(cars[i]); c['L'] = c['length']; c['H'] = c['height']; c['wb'] = c['wheelbase']; return c
P = '../photos/'
I = V.inner; A_ = C.art_box
FUEL = 1800; KWH = 324; KM = 15000
def man(x): return round(x / 10000)

def cmp_cards(A, B, na, nb, t2, t3):
    return [
     I(2, f'<div class="mid">{t2[0]}</div>' + A_(V.stack_d(A, B, na, nb)) + f'<div class="sm">{t2[1]}</div>'),
     I(3, f'<div class="mid">{t3[0]}</div>' + A_(V.roofs_d(A, B, na, nb)) + f'<div class="sm">{t3[1]}</div>')]
def bars_card(pg, title, sub, args, cta=False):
    return I(pg, f'<div class="mid">{title}</div>' + A_(V.bars_d(*args)) + f'<div class="sm">{sub}</div>', cta)

def closer(q, art, big, sub):
    return C.slide('v2', '<div class="top"><b>CARSSAP</b><span class="pg">7/7</span></div>'
      f'<div class="mid" style="margin-top:3cqw">{q}</div>' + A_(art)
      + f'<div class="mid" style="margin-top:1cqw;font-size:10cqw;color:#ffd84d;text-align:center">{big}</div><div class="sm" style="text-align:center">{sub}</div>'
      + '<div class="cta" style="margin-top:3cqw">정답은 카쌉에서 확인 →</div>')
BL, OR = V.BL, V.OR
def tall_d(A, B, na, nb):
    s = 800 / max(A['L'], B['L']); g = int(max(A['H'], B['H']) * s) + 30
    o = V.car(70, g, A['L'], A['H'], A['wb'], A, '#2f7be0', s, .4, fill='#2f7be0', stroke=BL, sw=6, wincol='#0b1226', winop=.3) + V.car(70, g, B['L'], B['H'], B['wb'], B, '#ff7a3d', s, .25, fill='#ff7a3d', stroke=OR, sw=6, wincol='#0b1226', winop=.3) + V._g(g)
    for col, H in ((BL, A['H']), (OR, B['H'])):
        y = g - H * s; o += f'<line x1="40" x2="960" y1="{y:.1f}" y2="{y:.1f}" stroke="{col}" stroke-width="5" stroke-dasharray="16 10"/>'
    o += t(60, g + 80, 54, na, BL) + t(940, g + 80, 54, nb, OR, 'end')
    return svg(g + 110, o)
def wb2(A, B, na, nb, show=True, fs=44, x0=60):
    s = 860 / max(A['L'], B['L']); g = int(max(A['H'], B['H']) * s) + 30
    o = V.car(x0, g, A['L'], A['H'], A['wb'], A, '#2f7be0', s, .4, fill='#2f7be0', stroke=BL, sw=6, wincol='#0b1226', winop=.3) + V.car(x0, g, B['L'], B['H'], B['wb'], B, '#ff7a3d', s, .3, fill='#ff7a3d', stroke=OR, sw=6, wincol='#0b1226', winop=.3) + V._g(g)
    for c, col, dy in ((A, BL, 40), (B, OR, 76)):
        w = V._O[c['id']]; xf = x0 + c['L'] * s * w['wf']; xr = x0 + c['L'] * s * w['wr']; y = g + dy
        o += f'<line x1="{xf:.1f}" x2="{xr:.1f}" y1="{y}" y2="{y}" stroke="{col}" stroke-width="8"/>'
        for x in (xf, xr): o += f'<line x1="{x:.1f}" x2="{x:.1f}" y1="{g+8}" y2="{y}" stroke="{col}" stroke-width="3" stroke-dasharray="6 6"/>'
    la = f'{na} {A["wb"]:,}mm' if show else na; lb = f'{nb} {B["wb"]:,}mm' if show else nb
    ly = g + 160
    o += t(60, ly, fs, la, BL) + t(940, ly + (54 if show else 0), fs, lb, OR, 'end')
    return svg(ly + 70 if show else ly + 30, o)
def wbq_d(A, B, na, nb):
    return wb2(A, B, na, nb, show=False, fs=54)
def two_num(a, b, la, lb):
    o = '<rect x="40" y="30" width="430" height="380" rx="28" fill="#ffd84d"/><rect x="530" y="30" width="430" height="380" rx="28" fill="none" stroke="#6b7aa3" stroke-width="6"/>'
    o += t(255, 120, 52, la, '#0b1226', 'middle') + t(255, 270, 84, a, '#0b1226', 'middle')
    o += t(745, 120, 52, lb, '#e8eefc', 'middle') + t(745, 270, 120, b, '#e8eefc', 'middle')
    return svg(440, o)

plans = {}
# ---------------- 7 (월 12/7) 교통규칙: 우회전 ----------------
plans[7] = dict(
 cover=V.photo2(P + '085.jpg', '카쌉 · 교통규칙', '횡단보도 앞 우회전', '초록불에<br><em>우회전</em>, 그냥<br>가도 될까?', '많은 운전자가 헷갈려요', '넘겨서 확인'),
 mid=[
  V.steps2(P + '084.jpg', 2, '정답부터', '<em>사람</em>이 먼저예요',
    ['<em>건너는 사람</em>이 있으면 멈춰요', '<em>건너려는 사람</em>도 기다려요', '다 건넌 뒤에 <em>우회전</em>해요'], '경찰·정책브리핑 안내 기준'),
  V.steps2(P + '139.jpg', 3, '신호가 달라도', '신호와 <em>상관없이</em>',
    ['신호 <em>초록</em>이어도 사람이 오면 멈춰요', '신호 <em>빨강</em>이어도 건너는 중이면 멈춰요', '어느 쪽이든 <em>사람이 먼저</em>예요'], '경찰·정책브리핑 안내 기준'),
  V.photo2(P + '085.jpg', '카쌉 · 교통규칙', '걸리면', '범칙금 <em>6만 원</em><br>벌점 <em>10점</em>', '승용차 기준이에요. 승합차는 범칙금 7만 원', '2026년 12월 기준', False),
  V.steps2(P + '072.jpg', 5, 'TIP · 어린이보호구역', '<em>스쿨존</em> 규칙',
    ['신호등 없는 횡단보도는 <em>사람이 없어도</em> 멈춰요', '교차로든 아니든 <em>똑같아요</em>', '주변을 <em>천천히</em> 살펴요'], '도로교통법 안내 기준'),
  V.photo2(P + '078.jpg', '카쌉 · 교통규칙', '이러면 위반이에요', '사람이 있는데<br><em class="no">슬쩍 지나가면</em> 안 돼요', '서행만 하고 지나가도 <em class="no">단속</em>될 수 있어요', '', False)],
 quiz=closer('스타리아와 911<br>지붕 높이 차이는?', tall_d(D('hyundai-staria'), D('porsche-911'), '스타리아', '911'), '? cm', '카쌉에 있는 차 중에서'))

# ---------------- 8 (화 12/8) 크기 비교: 카니발 vs 팰리세이드 ----------------
A, B = D('kia-carnival'), D('hyundai-palisade')
fa = man(KM / 9.0 * FUEL); fb = man(KM / 9.7 * FUEL)
pa, pb = 3686, 4478
plans[8] = dict(
 cover=V.cover_vs(A, B, '카니발', '팰리세이드', '카니발이<br>팰리세이드보다<br><em>길다고?</em>', '겹쳐 보면 달라요. 어디가 얼마나?', []),
 mid=cmp_cards(A, B, '카니발', '팰리세이드',
   ('길이는 카니발이<br><span class="a">9.5cm</span> 더 길어요', '노란 부분이 길이 차이예요'),
   ('높이는 팰리세이드가<br><span class="b">3.0cm</span> 더 높아요', '점선이 지붕 높이예요')) + [
  V.tip_card(0, '바퀴 간격이 길면<br><span class="y">실내가 넓어요</span>', wb2(A, B, '카니발', '팰리세이드'), ['바퀴 간격은 카니발이 12cm 더 길어요', '보통 뒷좌석 무릎 공간이 넉넉해져요']),
  bars_card(5, f'1년 연료비는<br><span class="b">{fa - fb}만 원</span> 차이', f'연 15,000km, 휘발유 {FUEL:,}원/L 기준 · 가솔린끼리', (fa, fb, f'{fa}만', f'{fb}만', '카니발', '팰리세이드')),
  bars_card(6, f'시작가는<br><span class="b">{pb - pa}만 원</span> 차이', '카니발 가솔린 3.5, 팰리세이드 가솔린 2.5 터보 기준', (pa, pb, f'{pa:,}만', f'{pb:,}만', '카니발', '팰리세이드'))],
 quiz=closer('사이버트럭과 캐스퍼<br>바퀴 간격 차이는?', wbq_d(D('tesla-cybertruck'), D('hyundai-casper'), '사이버트럭', '캐스퍼'), '? cm', '바퀴 중심 사이 간격이에요'))

# ---------------- 9 (수 12/9) 순위: 전기차 전비 TOP 5 ----------------
ca = man(KM / 5.8 * KWH); gb = man(KM / 14.3 * FUEL)
R1 = [(1, '모델 3', '5.8', 'tesla-model-3'), (1, 'EV4', '5.8', 'kia-ev4'), (1, '캐스퍼 EV', '5.8', 'hyundai-casper-electric')]
R2 = [(4, '모델 Y', '5.6', 'tesla-model-y'), (4, '모델 Y L', '5.6', 'tesla-model-y-l')]
extra = (4470 - 4470)
cpe = 2847; av = 2398
plans[9] = dict(
 cover=V.cover_rank(D('hyundai-casper-electric'), 'TOP 5', '', '전기차 <em>전비 1위</em>는<br>어떤 차일까?', '1kWh로 가장 멀리 가는 차를 찾아봤어요', []),
 mid=[
  I(2, '<div class="mid">전비 좋은 차<br><span class="y">공동 1위</span>는 3대</div>' + A_(V.rows_d(R1, D)) + '<div class="sm">숫자는 km/kWh, 클수록 좋아요</div>'),
  I(3, '<div class="mid">4위도 <span class="y">공동</span>이에요</div>' + A_(V.rows_d(R2, D)) + '<div class="sm">공인 전비 5.6으로 같아요</div>'),
  V.tip_card(0, '전비는 <span class="y">클수록</span><br>전기를 적게 써요', svg(300, t(500, 170, 140, '5.8km / 1kWh', '#ffd84d', 'middle') + t(500, 260, 56, '전기 1kWh로 갈 수 있는 거리', '#e8eefc', 'middle')), ['전비 숫자가 큰 차일수록 같은 거리를 싸게 가요', '충전 요금은 충전소마다 달라요']),
  bars_card(5, f'1년 연료비<br><span class="y">{gb - ca}만 원</span> 절약', f'연 15,000km, 충전 {KWH}원/kWh, 휘발유 {FUEL:,}원/L 가정', (gb, ca, f'{gb}만', f'{ca}만', '아반떼 가솔린', '캐스퍼 EV', '#8ea0c8', '#ffd84d')),
  bars_card(6, f'대신 시작가는<br><span class="y">{cpe - av}만 원</span> 더 비싸요', f'연료비 절약 {gb - ca}만 원으로 메우면 약 {(cpe - av) / (gb - ca):.1f}년이 걸려요', (cpe - av, gb - ca, f'{cpe - av}만', f'{gb - ca}만', '추가 가격', '연 절약', '#8ea0c8', '#ffd84d'))],
 quiz=closer('EQS와 캐스퍼 EV<br>길이 차이는 <span class="y">몇 cm?</span>', V.vs_art(D('benz-eqs'), D('hyundai-casper-electric'), 'EQS', '캐스퍼 EV'), '? cm', '카쌉에 있는 전기차끼리'))

# ---------------- 10 (목 12/10) 실용: 겨울 시동 방전 ----------------
plans[10] = dict(
 cover=V.photo2(P + '052.jpg', '카쌉 · 차 실용 정보', '겨울 아침 시동', '시동이 안 걸리면<br><em>이것부터</em>', '방전일 때 당황하지 않는 순서', '넘겨서 확인'),
 mid=[
  V.steps2(P + '005.jpg', 2, '1단계 · 먼저 하기', '<em>끄고</em> 살피기',
    ['<em>실내등, 오디오</em> 등을 꺼요', '배터리가 <em>부풀었으면</em> 만지지 말아요', '모르면 <em>긴급출동</em>을 불러요']),
  V.steps2(P + '071.jpg', 3, '2단계 · 점프 연결', '<em>순서</em>가 중요해요',
    ['<em>+ 집게</em>: 방전 차 → 도와줄 차', '<em>- 집게</em>: 도와줄 차 → 방전 차 <em>충전 단자</em>', '도와줄 차 시동 <em>몇 분 뒤</em> 내 차 시동']),
  V.photo2(P + '048.jpg', '카쌉 · 차 실용 정보', '꼭 지켜요', '집게끼리<br><em class="no">닿으면</em> 안 돼요', '+와 - 집게가 닿으면 <em class="no">불꽃</em>이 튈 수 있어요. 얼었거나 액이 적은 배터리는 점프 금지', '사용설명서 확인', False),
  V.steps2(P + '086.jpg', 5, '3단계 · 시동이 걸리면', '<em>뺄 때</em>도 순서가 있어요',
    ['<em>- 케이블</em>부터 빼요', '그다음 <em>+ 케이블</em>을 빼요', '왜 방전됐는지 모르면 <em>정비소 점검</em>을 받아요']),
  V.steps2(P + '092.jpg', 6, 'TIP · 방전 막으려면', '내리기 <em>전에</em>',
    ['<em>실내등, 미등</em> 꺼졌는지 봐요', '<em>블랙박스</em> 주차 녹화·저전압 차단 설정 확인', '시동이 느려졌다면 <em>한파 전 점검</em>'])],
 quiz=closer('에스컬레이드와 레이<br>길이 차이는 <span class="y">몇 cm?</span>', V.vs_art(D('cadillac-escalade'), D('kia-ray'), '에스컬레이드', '레이'), '? cm', '카쌉에 있는 차 중에서'))

# ---------------- 11 (토 12/12) 크기 비교: 쏘나타 vs 그랜저 ----------------
A, B = D('hyundai-sonata'), D('hyundai-grandeur')
fa = man(KM / 12.6 * FUEL); fb = man(KM / 11.6 * FUEL)
pa, pb = 2866, 4245
yrs = (pb - pa) / (fb - fa)
plans[11] = dict(
 cover=V.cover_vs(B, A, '그랜저', '쏘나타', '그랜저는 쏘나타보다<br><em>얼마나 클까?</em>', '한 체급 위, 겹쳐 보면 보여요', []),
 mid=cmp_cards(B, A, '그랜저', '쏘나타',
   ('길이는 그랜저가<br><span class="a">14cm</span> 더 길어요', '노란 부분이 길이 차이예요'),
   ('높이는 그랜저가<br><span class="a">1.5cm</span> 더 높아요', '점선이 지붕 높이예요')) + [
  bars_card(4, f'1년 연료비는<br><span class="a">{fb - fa}만 원</span> 차이', f'연 15,000km, 휘발유 {FUEL:,}원/L 기준 · 가솔린끼리', (fb, fa, f'{fb}만', f'{fa}만', '그랜저', '쏘나타')),
  bars_card(5, f'시작가는<br><span class="a">{pb - pa:,}만 원</span> 차이', '그랜저 가솔린 2.5, 쏘나타 가솔린 2.0 기준', (pb, pa, f'{pb:,}만', f'{pa:,}만', '그랜저', '쏘나타')),
  V.tip_card(0, '가격 차이를<br><span class="y">연료비로 메우면?</span>', two_num(f'{pb - pa:,}만', f'{fb - fa}만', '시작가 차이', '1년 연료비 차이'), [f'{pb - pa:,}만 원 ÷ {fb - fa}만 원', '70년이 넘게 걸려요. 연료비로는 메우기 어려워요'])],
 quiz=closer('스타리아와 모닝<br>바퀴 간격 차이는?', wbq_d(D('hyundai-staria'), D('kia-morning'), '스타리아', '모닝'), '? cm', '바퀴 중심 사이 간격이에요'))

os.makedirs(OUT, exist_ok=True)
for n, pl in plans.items():
    mid = [re.sub(r'>(\d)/\d<', lambda m, i=i: f'>{i + 2}/7<', c) for i, c in enumerate(pl['mid'])]
    assert len(mid) == 5, (n, len(mid))
    cards = [pl['cover']] + mid + [pl['quiz']]
    cards = [c.replace('<div class="cta">프로필 링크 · 카쌉에서 확인</div>', '') for c in cards]
    C.render(cards, os.path.join(OUT, str(n)))
    print(n, 'ok', len(cards))
print(dict(g11yrs=yrs, ca=ca, gb=gb, fuel8=(fa, fb)))
