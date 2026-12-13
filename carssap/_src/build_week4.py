"""2026-12-14 주 (번호 12~16). 12는 내 차 찾기 퀴즈(build_quiz.py). 실행: python3 build_week4.py /tmp/w4"""
import sys, json, os, re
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
BL, OR = V.BL, V.OR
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
def wbq_d(A, B, na, nb): return wb2(A, B, na, nb, show=False, fs=54)
plans = {}
# 13 화 12/15 쏘렌토 vs 싼타페
A, B = D('kia-sorento'), D('hyundai-santafe')
fa = man(KM / 10.8 * FUEL); fb = man(KM / 11.0 * FUEL)
pa, pb = 3641, 3657
plans[13] = dict(
 cover=V.cover_vs(A, B, '쏘렌토', '싼타페', '쏘렌토와 싼타페<br><em>누가 더 클까?</em>', '겹쳐 보면 달라요. 어디가 얼마나?', []),
 mid=cmp_cards(A, B, '쏘렌토', '싼타페', ('길이는 싼타페가<br><span class="b">1.5cm</span> 더 길어요', '노란 부분이 길이 차이예요'), ('높이는 싼타페가<br><span class="b">2.5cm</span> 더 높아요', '점선이 지붕 높이예요')) + [
  V.tip_card(0, '바퀴 간격은<br><span class="y">똑같아요</span>', wb2(A, B, '쏘렌토', '싼타페'), ['둘 다 2,815mm예요', '보통 뒷좌석 무릎 공간은 바퀴 간격과 관계가 커요']),
  bars_card(5, f'1년 연료비는<br><span class="b">{fa - fb}만 원</span> 차이', f'연 15,000km, 휘발유 {FUEL:,}원/L 기준 · 가솔린 2.5 터보끼리', (fa, fb, f'{fa}만', f'{fb}만', '쏘렌토', '싼타페')),
  bars_card(6, f'시작가는<br><span class="b">{pb - pa}만 원</span> 차이', '가솔린 2.5 터보 5인승 기본 트림 기준 · 카쌉 데이터 2026년 11월', (pa, pb, f'{pa:,}만', f'{pb:,}만', '쏘렌토', '싼타페'))],
 quiz=closer('벤츠 S클래스와 모닝<br>길이 차이는 <span class="y">몇 cm?</span>', V.vs_art(D('benz-s-class'), D('kia-morning'), 'S클래스', '모닝'), '? cm', '카쌉에 있는 차 중에서'))
# 14 수 12/16 순위 가솔린 연비
R1 = [(1, '모닝', '14.7', 'kia-morning'), (2, '캐스퍼', '14.3', 'hyundai-casper'), (2, '아반떼', '14.3', 'hyundai-avante')]
R2 = [(4, '제타', '14.1', 'vw-jetta'), (5, 'K5', '13.7', 'kia-k5'), (5, '베뉴', '13.7', 'hyundai-venue')]
ga = man(KM / 14.7 * FUEL); gb = man(KM / 10.8 * FUEL)
plans[14] = dict(
 cover=V.cover_rank(D('kia-morning'), 'TOP 5', '', '가솔린 차 중<br><em>연비 1위</em>는?', '공인 연비로 줄 세워 봤어요', []),
 mid=[
  I(2, '<div class="mid">연비 좋은 가솔린차<br>1위부터 <span class="y">공동 2위</span></div>' + A_(V.rows_d(R1, D)) + '<div class="sm">숫자는 km/L, 클수록 좋아요</div>'),
  I(3, '<div class="mid">4위와 <span class="y">공동 5위</span></div>' + A_(V.rows_d(R2, D)) + '<div class="sm">현재 판매 중인 가솔린차 기준이에요</div>'),
  V.tip_card(0, '연비는 <span class="y">클수록</span><br>기름을 적게 써요', svg(300, t(500, 170, 140, '14.7km / 1L', '#ffd84d', 'middle') + t(500, 260, 56, '휘발유 1L로 갈 수 있는 거리', '#e8eefc', 'middle')), ['숫자가 큰 차일수록 같은 거리를 싸게 가요', '하이브리드·전기차는 따로 비교해요']),
  bars_card(5, f'1위 모닝은 1년 연료비<br><span class="y">{gb - ga}만 원</span> 덜 들어요', f'쏘렌토 가솔린 2.5 터보(10.8km/L)와 비교 · 연 15,000km, 휘발유 {FUEL:,}원/L 기준', (gb, ga, f'{gb}만', f'{ga}만', '쏘렌토', '모닝', '#8ea0c8', '#ffd84d')),
  V.tip_card(6, '내 연비는<br><span class="y">조금 달라요</span>', svg(300, t(500, 130, 80, '공인 연비 ≠ 내 연비', '#ffd84d', 'middle') + t(500, 230, 52, '정해진 조건에서 잰 값이에요', '#e8eefc', 'middle')), ['급가속, 짧은 거리, 겨울 난방이 많으면 줄 수 있어요', '순위는 차를 비교하는 기준으로 봐 주세요'])],
 quiz=closer('GV80과 레이<br>바퀴 간격 차이는?', wbq_d(D('genesis-gv80'), D('kia-ray'), 'GV80', '레이'), '? cm', '바퀴 중심 사이 간격이에요'))
# 15 목 12/17 실용 엔진오일
plans[15] = dict(
 cover=V.photo2(P + '107.jpg', '카쌉 · 차 실용 정보', '엔진오일 교환', '엔진오일<br>5천km마다<br><em>갈아야 할까?</em>', '정비소 말과 매뉴얼, 기준은 뭘까요', '넘겨서 확인'),
 mid=[
  V.steps2(P + '017.jpg', 2, '1단계 · 먼저 알기', '권하는 주기는<br><em>곳마다 달라요</em>', ['정비소마다 <em>권하는 주기</em>가 달라요', '그래서 <em>내 차 기준</em>부터 확인해요', '기준은 <em>사용설명서</em>에 있어요'], '차종마다 달라요. 사용설명서 확인'),
  V.steps2(P + '008.jpg', 3, '2단계 · 매뉴얼 기준', '매뉴얼은 <em>이렇게</em>', ['<em>일반 조건</em>: 15,000km 또는 12개월', '<em>가혹 조건</em>: 7,500km 또는 6개월', '<em>먼저 오는 쪽</em>이 기준이에요'], '현대·기아 매뉴얼 예시 · 차종마다 달라요'),
  V.steps2(P + '066.jpg', 4, '3단계 · 가혹 조건이란', '이런 주행이면<br><em>가혹 조건</em>', ['<em>짧은 거리</em>를 반복해서 달려요', '<em>교통 체증</em>과 <em>공회전</em>이 많아요', '<em>정지와 출발</em>이 잦거나 산길이 많아요'], '기아 매뉴얼의 가혹 조건 항목 중 일부'),
  V.steps2(P + '117.jpg', 5, 'TIP · 정비소에서', '이렇게 <em>물어보세요</em>', ['"제 차 <em>매뉴얼 주기</em>가 얼마예요?"', '"<em>마지막 교환</em>이 언제였죠?"', '"<em>꼭 지금</em> 해야 하나요?"'], '사용설명서 확인'),
  V.photo2(P + '115.jpg', '카쌉 · 차 실용 정보', '꼭 알아 두세요', '추천 오일이 아니면<br><em class="no">가혹 기준</em>이에요', '매뉴얼 안내예요. 어떤 오일을 넣었는지 확인하세요', '현대 매뉴얼 안내 · 2026년 12월 확인', False)],
 quiz=closer('카니발과 911<br>지붕 높이 차이는?', tall_d(D('kia-carnival'), D('porsche-911'), '카니발', '911'), '? cm', '같은 땅 위에 세워 보면'))
# 16 토 12/19 모델 Y vs 아이오닉 5
A, B = D('tesla-model-y'), D('hyundai-ioniq5')
fa = man(KM / 5.6 * KWH); fb = man(KM / 5.1 * KWH)
pa, pb = 4999, 4735
plans[16] = dict(
 cover=V.cover_vs(A, B, '모델 Y', '아이오닉 5', '모델 Y와 아이오닉 5<br><em>어디가 다를까?</em>', '겹쳐 보면 달라요. 어디가 얼마나?', []),
 mid=cmp_cards(A, B, '모델 Y', '아이오닉 5', ('길이는 모델 Y가<br><span class="a">13.5cm</span> 더 길어요', '노란 부분이 길이 차이예요'), ('높이는 모델 Y가<br><span class="a">1.9cm</span> 더 높아요', '점선이 지붕 높이예요')) + [
  V.tip_card(0, '바퀴 간격은<br>아이오닉 5가<br><span class="y">11cm</span> 더 길어요', wb2(A, B, '모델 Y', '아이오닉 5'), ['길이는 짧은데 바퀴 간격은 더 길어요', '보통 뒷좌석 무릎 공간이 넉넉해져요']),
  bars_card(5, f'1년 전기요금은<br><span class="b">{fb - fa}만 원</span> 차이', f'연 15,000km, 충전 {KWH}원/kWh 기준 · 공인 전비 5.6 대 5.1', (fa, fb, f'{fa}만', f'{fb}만', '모델 Y', '아이오닉 5')),
  bars_card(6, f'시작가는<br><span class="a">{pa - pb}만 원</span> 차이', '모델 Y 프리미엄 RWD, 아이오닉 5 스탠다드 2WD · 보조금 적용 전', (pa, pb, f'{pa:,}만', f'{pb:,}만', '모델 Y', '아이오닉 5'))],
 quiz=closer('제네시스 G90과 캐스퍼<br>길이 차이는 <span class="y">몇 cm?</span>', V.vs_art(D('genesis-g90'), D('hyundai-casper'), 'G90', '캐스퍼'), '? cm', '카쌉에 있는 차 중에서'))
os.makedirs(OUT, exist_ok=True)
for n, pl in plans.items():
    mid = [re.sub(r'>(\d)/\d<', lambda m, i=i: f'>{i + 2}/7<', c) for i, c in enumerate(pl['mid'])]
    assert len(mid) == 5, (n, len(mid))
    cards = [pl['cover']] + mid + [pl['quiz']]
    cards = [c.replace('<div class="cta">프로필 링크 · 카쌉에서 확인</div>', '') for c in cards]
    C.render(cards, os.path.join(OUT, str(n)))
    print(n, 'ok', len(cards))
