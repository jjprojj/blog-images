"""2026-12-28 주 (번호 22~26). 실행: python3 build_week6.py <출력폴더> [번호,..]  (/tmp/w/cars.json 필요)"""
import sys, json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from art import *
import cards as C, cards2 as V
import illus6 as X
from illus5 import ill
ONLY = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else None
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
def rows_s(rows):
    o = ''
    for i, (rk, nm, v, cid) in enumerate(rows):
        c = D(cid); y0 = i * 170 + 10
        o += f'<circle cx="54" cy="{y0+80}" r="36" fill="#ffd84d"/>' + t(54, y0 + 96, 42, rk, '#0b1226', 'middle')
        o += V.car(105, y0 + 135, c['L'], c['H'], c['wb'], c, '#2f7be0', .049, .5, fill='#2f7be0', stroke=BL, sw=3, wincol='#0b1226', winop=.3)
        o += t(405, y0 + 100, 56, nm, '#fff') + t(985, y0 + 104, 80, v, '#ffd84d', 'end')
    return svg(len(rows) * 170 + 10, o)
L = '카쌉 · 차 실용 정보'
# 22 월 12/28 실용 냉각수
plans[22] = dict(
 cover=V.photo2(P + '104.jpg', L, '냉각수(부동액)', '냉각수,<br><em>언제 어떻게</em><br>확인할까?', '보닛을 열면 보이는 그 통이에요', '넘겨서 확인'),
 mid=[
  ill(2, '1단계 · 눈금 보기', '선 두 개<br><span class="y">사이</span>면 돼요', X.coolant_tank(), ['엔진이 <span class="y">차가울 때</span> 확인해요', '차에 따라 F와 L로 적혀 있어요'], '현대·기아 오너스 매뉴얼 안내 · 차종마다 달라요'),
  ill(3, '2단계 · 조심', '뜨거울 때는<br><span style="color:#ff8a78">뚜껑 열지 않기</span>', X.coolant_hot(), [], '현대·기아 오너스 매뉴얼 안내'),
  ill(4, '3단계 · 부족하면', '섞는 <span class="y">물</span>도<br>가려야 해요', X.coolant_mix(), ['비율은 내 차 매뉴얼에 맞춰요'], '현대·기아 오너스 매뉴얼 안내 · 차종마다 달라요'),
  V.photo2(P + '046.jpg', L, '꼭 알아 두세요', '냉각수가 없으면<br><em class="no">달리지 마세요</em>', '워터펌프 고장이나 엔진 손상의 원인이 될 수 있어요', '기아 오너스 매뉴얼 안내 · 2026년 12월 확인', False),
  V.steps2(P + '057.jpg', 6, 'TIP · 정비소에서', '이렇게 <em>물어보세요</em>', ['"지금 <em>어는점</em>이 몇 도예요?"', '"보충이면 돼요, <em>교체</em>해야 해요?"', '"제 차 교체 <em>주기</em>는 언제예요?"'], '차종마다 달라요. 사용설명서 확인')],
 quiz=closer('포터와 그랜저,<br>어느 쪽이 <span class="y">더 길까?</span>', V.vs_art(D('hyundai-porter'), D('hyundai-grandeur'), '포터', '그랜저'), '? cm', '길이 차이를 맞혀 보세요'))
# 23 화 12/29 코나 vs 셀토스
A, B = D('hyundai-kona'), D('kia-seltos')
fa = man(KM / 13.6 * FUEL); fb = man(KM / 12.5 * FUEL)
pa, pb = 2393, 2512
plans[23] = dict(
 cover=V.cover_vs(A, B, '코나', '셀토스', '코나와 셀토스<br><em>누가 더 클까?</em>', '겹쳐 보면 보여요. 어디가 얼마나?', []),
 mid=cmp_cards(A, B, '코나', '셀토스', ('길이는 셀토스가<br><span class="b">8cm</span> 더 길어요', '노란 부분이 길이 차이예요'), ('높이는 셀토스가<br><span class="b">2cm</span> 더 높아요', '점선이 지붕 높이예요')) + [
  V.tip_card(0, '바퀴 간격은<br>셀토스가 <span class="b">3cm</span> 길어요', wb2(A, B, '코나', '셀토스'), ['뒷좌석 무릎 공간은 바퀴 간격 영향이 커요', '앉아 보고 고르는 게 가장 정확해요']),
  bars_card(5, f'1년 연료비는<br><span class="b">{fb - fa}만 원</span> 차이', f'연 15,000km, 휘발유 {FUEL:,}원/L · 코나 2.0, 셀토스 1.6 터보', (fa, fb, f'{fa}만', f'{fb}만', '코나', '셀토스')),
  bars_card(6, f'시작가는<br><span class="b">{pb - pa}만 원</span> 차이', '가솔린 가장 낮은 등급 기준 · 카쌉 데이터 2026년 11월', (pa, pb, f'{pa:,}만', f'{pb:,}만', '코나', '셀토스'))],
 quiz=closer('레이와 G클래스<br>지붕 높이 차이는?', tall_d(D('benz-g-class'), D('kia-ray'), 'G클래스', '레이'), '? cm', '같은 땅 위에 세워 보면'))
# 24 수 12/30 순위 바퀴 간격
R1 = [(1, '스타리아', '3,275', 'hyundai-staria'), (2, 'G90', '3,180', 'genesis-g90'), (3, '아이오닉 9', '3,130', 'hyundai-ioniq9')]
R2 = [(4, 'EV9', '3,100', 'kia-ev9'), (5, '카니발', '3,090', 'kia-carnival')]
plans[24] = dict(
 cover=V.cover_rank(D('genesis-g90'), 'TOP 5', '', '바퀴 간격이<br><em>가장 긴</em><br>국산차는?', '앞바퀴와 뒷바퀴 사이를 줄 세워 봤어요', []),
 mid=[
  I(2, '<div class="mid">바퀴 간격<br>1위부터 <span class="y">3위</span></div>' + A_(rows_s(R1)) + '<div class="sm">숫자는 mm, 클수록 길어요</div>'),
  I(3, '<div class="mid">4위와 <span class="y">5위</span></div>' + A_(rows_s(R2)) + '<div class="sm">현대·기아·제네시스 승용 기준</div>'),
  V.tip_card(0, '바퀴 간격이 길면<br><span class="y">실내에 유리해요</span>', wb2(D('hyundai-staria'), D('genesis-g90'), '스타리아', 'G90'), ['좌석 배치에 따라서도 달라요', '트럭과 단종이 정해진 K9은 뺐어요']),
  bars_card(5, '1위와 5위는<br><span class="y">18.5cm</span> 차이', '스타리아 3,275mm, 카니발 3,090mm', (3275, 3090, '3,275', '3,090', '스타리아', '카니발', '#ffd84d', '#8ea0c8')),
  V.tip_card(6, '길면 좋기만<br><span class="y">할까요?</span>', svg(300, t(500, 130, 68, '실내는 넉넉해지기 쉽고', '#ffd84d', 'middle') + t(500, 240, 68, '좁은 길에선 크게 돌아요', '#e8eefc', 'middle')), ['좁은 주차장을 자주 가면 시승해 보세요', '회전 반경은 차마다 따로 확인해요'])],
 quiz=closer('S클래스와 스타리아,<br>바퀴 간격은 <span class="y">누가 길까?</span>', wbq_d(D('benz-s-class'), D('hyundai-staria'), 'S클래스', '스타리아'), '? cm', '바퀴 중심 사이 간격이에요'))
# 25 목 12/31 교통규칙 숙취운전
plans[25] = dict(
 cover=V.photo2(P + '128.jpg', L, '교통규칙 · 숙취운전', '어제 마셨는데<br><em>아침 운전</em><br>괜찮을까?', '연말 다음 날, 꼭 알아 두세요', '넘겨서 확인'),
 mid=[
  ill(2, '1단계 · 기준', '<span class="y">0.03%</span>부터<br>음주운전이에요', X.bac_scale(), ['전날 마신 술이 남아 있어도 같아요'], '도로교통법 기준 · 2026년 12월 확인'),
  ill(3, '2단계 · 처벌', '수치에 따라<br><span class="y">벌칙</span>이 달라요', X.bac_table(), [], '도로교통법 제148조의2 · 2026년 12월 확인'),
  ill(4, '3단계 · 측정', '측정을 <span style="color:#ff8a78">거부해도</span><br>처벌돼요', X.refuse_card(), [], '도로교통법 제148조의2 · 2026년 12월 확인'),
  V.photo2(P + '075.jpg', L, '가장 좋은 방법', '조금이라도 남았으면<br><em class="no">운전하지 마세요</em>', '잠을 잤어도 수치가 남아 있으면 음주운전이에요', '대중교통·택시를 타요', False),
  V.steps2(P + '030.jpg', 6, 'TIP · 마시기 전에', '미리 <em>정해</em> 두세요', ['다음 날 <em>아침 일정</em>을 먼저 확인해요', '차 없이 갈 <em>길</em>을 미리 찾아요', '애매하면 <em>운전대</em>를 잡지 않아요'], '2026년 12월 확인')],
 quiz=closer('디펜더와 카니발<br>길이 차이는 <span class="y">몇 cm?</span>', V.vs_art(D('landrover-defender'), D('kia-carnival'), '디펜더', '카니발'), '? cm', '카쌉에 있는 차 중에서'))
# 26 토 1/2 실용 워셔액
plans[26] = dict(
 cover=V.photo2(P + '026.jpg', L, '겨울 워셔액', '겨울 워셔액,<br><em>아무거나</em><br>넣어도 될까?', '추운 날 앞유리가 뿌옇게 얼 수 있어요', '넘겨서 확인'),
 mid=[
  ill(2, '1단계 · 고르기', '겨울엔<br><span class="y">겨울용</span>을 넣어요', X.washer_pick(), ['라벨에서 <span class="y">어는 온도</span>도 확인해요'], '기아 오너스 매뉴얼 안내 · 2026년 12월 확인'),
  ill(3, '2단계 · 뿌리기 전', '아주 추우면<br><span class="y">유리부터</span> 데워요', X.washer_defrost(), ['주행 중에 얼면 앞이 안 보여 위험해요'], '현대 오너스 매뉴얼 안내 · 차종마다 달라요'),
  ill(4, '3단계 · 하지 말 것', '이건<br><span style="color:#ff8a78">안 돼요</span>', X.washer_no(), [], '현대 오너스 매뉴얼 안내'),
  V.photo2(P + '031.jpg', L, '자주 확인해요', '양이 줄면<br><em>미리 채우세요</em>', '통 위치와 뚜껑은 사용설명서에서 확인해요', '현대 오너스 매뉴얼 안내 · 차종마다 달라요', False),
  V.steps2(P + '039.jpg', 6, 'TIP · 채우기 전에', '이 순서로<br><em>확인</em>해요', ['워셔액 통 <em>위치</em>를 설명서에서 찾아요', '제품의 <em>겨울용</em> 표시를 봐요', '채운 뒤 <em>뚜껑</em>을 잘 닫아요'], '차종마다 달라요. 사용설명서 확인')],
 quiz=closer('랭글러와 모델 Y,<br>어느 쪽이 <span class="y">더 길까?</span>', V.vs_art(D('jeep-wrangler'), D('tesla-model-y'), '랭글러', '모델 Y'), '? cm', '길이 차이를 맞혀 보세요'))
os.makedirs(OUT, exist_ok=True)
for n, pl in plans.items():
    if ONLY and n not in ONLY: continue
    mid = [re.sub(r'>(\d)/\d<', lambda m, i=i: f'>{i + 2}/7<', c) for i, c in enumerate(pl['mid'])]
    assert len(mid) == 5, (n, len(mid))
    cards = [pl['cover']] + mid + [pl['quiz']]
    cards = [c.replace('<div class="cta">프로필 링크 · 카쌉에서 확인</div>', '') for c in cards]
    C.render(cards, os.path.join(OUT, str(n)))
    print(n, 'ok', len(cards))
