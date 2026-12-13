"""번호 16 (토 12/19) 교통규칙: 회전교차로. 크기 비교를 줄여 섞는 규칙(12/13). 실행: python3 build_w4_traffic.py /tmp/w4t"""
import sys, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import cards as C, cards2 as V
OUT = sys.argv[1]; P = '../photos/'
L = '카쌉 · 교통규칙'
cover = V.photo2(P + '075.jpg', L, '신호등 없는 교차로', '회전교차로,<br><em>들어갈까</em><br>기다릴까?', '많은 운전자가 헷갈려요', '넘겨서 확인')
mid = [
 V.steps2(P + '020.jpg', 2, '정답부터', '<em>돌고 있는 차</em>가 먼저예요',
   ['들어가기 전에 <em>서행</em>해요', '<em>이미 도는 차</em>에게 길을 내줘요', '지나간 뒤 <em>틈이 보이면</em> 들어가요'], '서울시 미디어허브 안내 기준'),
 V.photo2(P + '075.jpg', L, '사고가 나면', '양보 없이 진입하면<br>과실 <em>80%</em>', '진입 차 기준이에요. 서행하지 않았다면 <em>90%</em>까지', '서울시 미디어허브 안내 기준 · 2026년 12월', False),
 V.steps2(P + '030.jpg', 4, 'TIP · 습관으로', '들어가기 전 <em>세 가지</em>',
   ['속도를 <em>먼저 줄여요</em>', '<em>도는 차</em>가 있는지 봐요', '앞차가 들어가도 <em>내 차는 다시</em> 확인해요'], '도로교통법 안내 기준'),
 V.steps2(P + '058.jpg', 5, '한 줄 정리', '이것만 <em>기억</em>해요',
   ['<em>도는 차</em>가 먼저예요', '들어가기 전에 <em>서행</em>해요', '양보 안 하면 <em>과실이 커져요</em>'], '서울시 미디어허브 안내 기준'),
 V.photo2(P + '042.jpg', L, '이러면 위험해요', '도는 차 앞<br><em class="no">끼어들기</em>는 안 돼요', '신호등이 없어서 <em class="no">더 조심</em>해야 해요', '', False)]
close = V.photo2(P + '020.jpg', L, '여러분은요?', '회전교차로<br><em>어디가 가장<br>헷갈려요?</em>', '들어갈 때 · 나올 때 · 차선 고를 때', '카쌉에서 더 보기')
cards = [cover] + [re.sub(r'>(\d)/\d<', lambda m, i=i: f'>{i + 2}/7<', c) for i, c in enumerate(mid)] + [close]
cards = [c.replace('<div class="cta">프로필 링크 · 카쌉에서 확인</div>', '') for c in cards]
os.makedirs(OUT, exist_ok=True); C.render(cards, OUT); print('ok', len(cards))
