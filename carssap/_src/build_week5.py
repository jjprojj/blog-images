"""2026-12-21 주 (번호 17~21). 실행: python3 build_week5.py /tmp/w5"""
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
L = '카쌉 · 차 실용 정보'
# 17 월 12/21 실용 타이어 마모
plans[17] = dict(
 cover=V.photo2(P + '016.jpg', L, '타이어 마모', '타이어 홈<br><em>얼마나 남으면</em><br>바꿔야 할까?', '매뉴얼에 나온 기준을 확인해 봤어요', '넘겨서 확인'),
 mid=[
  V.steps2(P + '043.jpg', 2, '1단계 · 어디서 볼까', '마모는<br><em>이 표시</em>로 봐요', ['홈 안의 <em>표시밴드</em>를 봐요', '닳으면 <em>밴드가 드러나요</em>', '보이면 <em>교체</em>해요'], '현대 오너스 매뉴얼 안내'),
  V.steps2(P + '088.jpg', 3, '2단계 · 남은 홈 깊이', '홈 깊이<br><em>기준 숫자</em>', ['일반도로 <em>1.6mm</em> 이하', '고속도로 <em>2.4mm</em> 이하', '<em>여러 곳</em> 재 보세요'], '현대 매뉴얼 · 차종마다 달라요'),
  V.steps2(P + '120.jpg', 4, '3단계 · 이런 모양이면', '이런 모습은<br><em>바로 점검</em>', ['<em>한쪽만 닳으면</em> 바로 교체', '<em>돌출부</em>가 있으면 교체', '<em>컵 모양 마모</em>는 점검'], '현대 매뉴얼 · 콘티넨탈 안내'),
  V.steps2(P + '029.jpg', 5, 'TIP · 정비소에서', '이렇게 <em>물어보세요</em>', ['"홈 깊이가 <em>몇 mm</em>예요?"', '"<em>편마모</em>는 없나요?"', '"<em>꼭 지금</em> 교체해야 하나요?"'], '차종마다 달라요. 사용설명서 확인'),
  V.photo2(P + '060.jpg', L, '꼭 알아 두세요', '닳은 타이어는<br><em class="no">제동력</em>이 떨어져요', '완전히 마모되면 브레이크, 조향, 구동력이 낮아진다고 안내해요', '현대 오너스 매뉴얼 안내 · 2026년 12월 확인', False)],
 quiz=closer('레인지로버와 미니 쿠퍼<br>길이 차이는 <span class="y">몇 cm?</span>', V.vs_art(D('landrover-range-rover'), D('mini-cooper'), '레인지로버', '쿠퍼'), '? cm', '카쌉에 있는 차 중에서'))
# 18 화 12/22 투싼 vs 스포티지
A, B = D('hyundai-tucson'), D('kia-sportage')
fa = man(KM / 12.5 * FUEL); fb = man(KM / 12.3 * FUEL)
pa, pb = 2844, 2944
plans[18] = dict(
 cover=V.cover_vs(A, B, '투싼', '스포티지', '투싼과 스포티지<br><em>어디가 다를까?</em>', '겹쳐 보면 달라요. 어디가 얼마나?', []),
 mid=cmp_cards(A, B, '투싼', '스포티지', ('길이는 스포티지가<br><span class="b">4.5cm</span> 더 길어요', '노란 부분이 길이 차이예요'), ('높이는 투싼이<br><span class="a">0.5cm</span> 더 높아요', '점선이 지붕 높이예요')) + [
  V.tip_card(0, '바퀴 간격은<br><span class="y">똑같아요</span>', wb2(A, B, '투싼', '스포티지'), ['둘 다 2,755mm예요', '보통 뒷좌석 무릎 공간은 바퀴 간격과 관계가 커요']),
  bars_card(5, f'1년 연료비는<br><span class="b">{fb - fa}만 원</span> 차이', f'연 15,000km, 휘발유 {FUEL:,}원/L 기준 · 가솔린 1.6 터보끼리', (fa, fb, f'{fa}만', f'{fb}만', '투싼', '스포티지')),
  bars_card(6, f'시작가는<br><span class="b">{pb - pa}만 원</span> 차이', '가솔린 1.6 터보 가장 낮은 등급 기준 · 카쌉 데이터 2026년 11월', (pa, pb, f'{pa:,}만', f'{pb:,}만', '투싼', '스포티지'))],
 quiz=closer('타호와 모닝<br>길이 차이는 <span class="y">몇 cm?</span>', V.vs_art(D('chevrolet-tahoe-gen5'), D('kia-morning'), '타호', '모닝'), '? cm', '카쌉에 있는 차 중에서'))
# 19 수 12/23 순위 국산 전기차 주행거리
R1 = [(1, '아이오닉 6', '562', 'hyundai-ioniq6'), (2, 'EV4', '533', 'kia-ev4'), (3, '아이오닉 9', '532', 'hyundai-ioniq9')]
R2 = [(4, 'EV6', '502', 'kia-ev6'), (5, 'EV9', '501', 'kia-ev9'), (5, 'EV3', '501', 'kia-ev3')]
plans[19] = dict(
 cover=V.cover_rank(D('hyundai-ioniq6'), 'TOP 5', '', '국산 전기차<br><em>한 번 충전</em>으로<br>가장 멀리 가는 차는?', '롱레인지 사양 주행거리로 줄 세워 봤어요', []),
 mid=[
  I(2, '<div class="mid">한 번 충전 주행거리<br>1위부터 <span class="y">3위</span></div>' + A_(V.rows_d(R1, D)) + '<div class="sm">숫자는 km, 클수록 멀리 가요</div>'),
  I(3, '<div class="mid">4위와 <span class="y">공동 5위</span></div>' + A_(V.rows_d(R2, D)) + '<div class="sm">국산 전기 승용·SUV 롱레인지 기준이에요</div>'),
  V.tip_card(0, '주행거리는<br><span class="y">사양마다</span> 달라요', svg(300, t(500, 130, 80, 'EV4 17인치 533km', '#ffd84d', 'middle') + t(500, 240, 80, 'EV4 19인치 502km', '#e8eefc', 'middle')), ['휠 크기, 구동 방식에 따라 달라져요', '순위는 가장 긴 사양 기준이에요']),
  bars_card(5, '1위와 공동 5위는<br><span class="y">61km</span> 차이', '아이오닉 6 562km, EV9·EV3 501km', (562, 501, '562km', '501km', '아이오닉 6', 'EV3', '#ffd84d', '#8ea0c8')),
  V.tip_card(6, '내 주행거리는<br><span class="y">조금 달라요</span>', svg(300, t(500, 130, 80, '공인 주행거리 ≠ 내 주행거리', '#ffd84d', 'middle') + t(500, 230, 52, '정해진 조건에서 잰 값이에요', '#e8eefc', 'middle')), ['날씨와 운전 습관에 따라 달라질 수 있어요', '차를 비교하는 기준으로 봐 주세요'])],
 quiz=closer('스타리아와 캐스퍼<br>바퀴 간격 차이는?', wbq_d(D('hyundai-staria'), D('hyundai-casper'), '스타리아', '캐스퍼'), '? cm', '바퀴 중심 사이 간격이에요'))
# 20 목 12/24 실용 와이퍼
plans[20] = dict(
 cover=V.photo2(P + '047.jpg', L, '와이퍼 교체', '와이퍼<br><em>몇 개월마다</em><br>갈아야 할까?', '매뉴얼에는 개월 수가 없어요', '넘겨서 확인'),
 mid=[
  V.steps2(P + '062.jpg', 2, '1단계 · 먼저 알기', '교체 시기는<br><em>상태</em>로 봐요', ['<em>개월 수</em>는 안 나와 있어요', '<em>닦이는 상태</em>로 판단해요', '선이 남으면 <em>점검</em>해요'], '현대·기아 오너스 매뉴얼 기준'),
  V.steps2(P + '024.jpg', 3, '2단계 · 이럴 때 바꿔요', '이런 증상이<br><em>있다면</em>', ['유리에 <em>선이 남아요</em>', '<em>소음·떨림</em>이 있어요', '블레이드가 <em>휘었어요</em>'], '기아 오너스 매뉴얼 교체 기준'),
  V.steps2(P + '087.jpg', 4, '3단계 · 먼저 닦아 보세요', '바꾸기 전에<br><em>이것부터</em>', ['<em>물</em> 뿌리고 헝겊으로 닦아요', '<em>비눗물</em>은 쓰지 않아요', '<em>휘발유·시너</em>도 안 돼요'], '현대 오너스 매뉴얼 안내'),
  V.photo2(P + '025.jpg', L, '겨울에는', '언 유리에서<br><em class="no">와이퍼부터</em> 켜지 마세요', '유리와 블레이드가 얼었다면 <em class="no">완전히 녹인 뒤</em>에 써요', '현대·기아 오너스 매뉴얼 안내 · 2026년 12월 확인', False),
  V.steps2(P + '131.jpg', 6, 'TIP · 정비소에서', '이렇게 <em>물어보세요</em>', ['"지금 <em>상태</em>가 어때요?"', '"우리 차 <em>규격</em>이 뭐예요?"', '"<em>교체 공임</em>은 얼마예요?"'], '차종마다 규격이 달라요. 사용설명서 확인')],
 quiz=closer('무쏘와 아반떼<br>지붕 높이 차이는?', tall_d(D('kgm-musso'), D('hyundai-avante'), '무쏘', '아반떼'), '? cm', '같은 땅 위에 세워 보면'))
# 21 토 12/26 코나 vs 셀토스
A, B = D('hyundai-kona'), D('kia-seltos')
fa = man(KM / 13.6 * FUEL); fb = man(KM / 12.5 * FUEL)
pa, pb = 2393, 2512
plans[21] = dict(
 cover=V.cover_vs(A, B, '코나', '셀토스', '코나와 셀토스<br><em>누가 더 클까?</em>', '겹쳐 보면 달라요. 어디가 얼마나?', []),
 mid=cmp_cards(A, B, '코나', '셀토스', ('길이는 셀토스가<br><span class="b">8cm</span> 더 길어요', '노란 부분이 길이 차이예요'), ('높이는 셀토스가<br><span class="b">2cm</span> 더 높아요', '점선이 지붕 높이예요')) + [
  V.tip_card(0, '바퀴 간격은<br>셀토스가<br><span class="y">3cm</span> 더 길어요', wb2(A, B, '코나', '셀토스'), ['코나 2,660mm, 셀토스 2,690mm예요', '보통 뒷좌석 무릎 공간은 바퀴 간격과 관계가 커요']),
  bars_card(5, f'1년 연료비는<br><span class="b">{fb - fa}만 원</span> 차이', f'연 15,000km, 휘발유 {FUEL:,}원/L 기준 · 코나 가솔린 2.0, 셀토스 가솔린 1.6 터보', (fa, fb, f'{fa}만', f'{fb}만', '코나', '셀토스')),
  bars_card(6, f'시작가는<br><span class="b">{pb - pa}만 원</span> 차이', '각 차 가장 낮은 가솔린 등급 기준 · 카쌉 데이터 2026년 11월', (pa, pb, f'{pa:,}만', f'{pb:,}만', '코나', '셀토스'))],
 quiz=closer('G클래스와 911<br>지붕 높이 차이는?', tall_d(D('benz-g-class'), D('porsche-911'), 'G클래스', '911'), '? cm', '같은 땅 위에 세워 보면'))
os.makedirs(OUT, exist_ok=True)
for n, pl in plans.items():
    mid = [re.sub(r'>(\d)/\d<', lambda m, i=i: f'>{i + 2}/7<', c) for i, c in enumerate(pl['mid'])]
    assert len(mid) == 5, (n, len(mid))
    cards = [pl['cover']] + mid + [pl['quiz']]
    cards = [c.replace('<div class="cta">프로필 링크 · 카쌉에서 확인</div>', '') for c in cards]
    C.render(cards, os.path.join(OUT, str(n)))
    print(n, 'ok', len(cards))
