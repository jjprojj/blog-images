"""2026-12-27 작업: 냉각수, 음주운전, 워셔액 예시 그림(v2 어두운 스타일). build_week6.py 에서 가져다 쓴다."""
from art import svg, t
from illus5 import ill

BL, OR, Y, G, R, W = '#8ec0ff', '#ffb48f', '#ffd84d', '#7fe3b0', '#ff8a78', '#e8eefc'
BG, PANEL = '#0b1226', '#1b2a52'


def box(x, y, w, h, stroke, fill=PANEL, sw=6, rx=28):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def cross(cx, cy, r, c=R, sw=18):
    return f'<path d="M{cx-r},{cy-r} L{cx+r},{cy+r} M{cx+r},{cy-r} L{cx-r},{cy+r}" stroke="{c}" stroke-width="{sw}" stroke-linecap="round"/>'


def check(cx, cy, r, c=G, sw=18):
    return f'<path d="M{cx-r},{cy} L{cx-r/3},{cy+r*.7} L{cx+r},{cy-r*.7}" fill="none" stroke="{c}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>'


def tank(x, y, w, h, level, color):
    o = f'<rect x="{x+w/2-55}" y="{y-44}" width="110" height="50" rx="12" fill="#3a4670" stroke="{W}" stroke-width="5"/>'
    o += f'<rect x="{x}" y="{level}" width="{w}" height="{y+h-level}" rx="30" fill="{color}" opacity=".85"/>'
    o += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="46" fill="none" stroke="{W}" stroke-width="8"/>'
    return o


def coolant_tank():
    o = tank(310, 80, 340, 400, 270, '#2fae8a')
    for yy, name in ((180, 'MAX'), (370, 'MIN')):
        o += f'<path d="M290,{yy} L670,{yy}" stroke="{Y}" stroke-width="7" stroke-dasharray="18 10"/>' + t(695, yy + 20, 60, name, Y)
    o += f'<path d="M250,180 L250,370" stroke="{G}" stroke-width="12"/><path d="M230,180 L270,180 M230,370 L270,370" stroke="{G}" stroke-width="12"/>'
    o += t(220, 265, 52, '이 사이', G, 'end') + t(220, 325, 52, '정상', G, 'end')
    return svg(500, o)


def coolant_hot():
    o = tank(90, 130, 300, 330, 300, '#2fae8a')
    for x in (170, 240, 310):
        o += f'<path d="M{x},66 q-28,-24 0,-46 q28,-20 0,-40" transform="translate(0,20)" fill="none" stroke="{OR}" stroke-width="10" stroke-linecap="round"/>'
    o += cross(240, 300, 90, R, 30)
    o += box(470, 70, 500, 180, R) + t(720, 150, 58, '뜨거울 때', R, 'middle') + t(720, 220, 50, '열면 위험해요', W, 'middle')
    o += box(470, 290, 500, 190, G) + t(720, 370, 58, '다 식은 뒤', G, 'middle') + t(720, 440, 44, '두꺼운 헝겊으로 천천히', W, 'middle')
    return svg(500, o)


def coolant_mix():
    o = box(20, 20, 460, 470, G) + check(250, 110, 60) + t(250, 250, 66, '수돗물', W, 'middle') + t(250, 340, 66, '증류수', W, 'middle') + t(250, 440, 40, '부동액과 섞어 써요', G, 'middle')
    o += box(520, 20, 460, 470, R) + cross(750, 110, 45) + t(750, 250, 66, '지하수', W, 'middle') + t(750, 340, 66, '짠물', W, 'middle') + t(750, 440, 40, '쓰지 않아요', R, 'middle')
    return svg(510, o)


def bac_scale():
    o = f'<rect x="30" y="190" width="200" height="120" fill="#3a4670"/><rect x="230" y="190" width="340" height="120" fill="#ffa52e"/><rect x="570" y="190" width="400" height="120" fill="{R}"/>'
    o += t(130, 268, 46, '0.03 미만', W, 'middle') + t(400, 272, 64, '면허 정지', BG, 'middle') + t(770, 272, 64, '면허 취소', BG, 'middle')
    for x, v in ((230, '0.03%'), (570, '0.08%')):
        o += f'<path d="M{x},150 L{x},340" stroke="{Y}" stroke-width="9"/>' + t(x, 120, 70, v, Y, 'middle')
    o += t(400, 400, 46, '벌점 100점', W, 'middle')
    o += t(500, 40, 44, '혈중알코올농도', W, 'middle', 700)
    return svg(430, o)


def bac_table():
    o = ''
    rows = [('0.03~0.08%', '1년 이하', '500만 원 이하', '#ffa52e'), ('0.08~0.2%', '1~2년', '500만~1천만 원', OR), ('0.2% 이상', '2~5년', '1천만~2천만 원', R)]
    o += t(520, 45, 44, '징역', W, 'middle', 700) + t(820, 45, 44, '또는 벌금', W, 'middle', 700)
    for i, (a, b, c, col) in enumerate(rows):
        y = 70 + i * 150
        o += box(10, y, 980, 135, col, PANEL, 5, 22)
        o += t(195, y + 86, 52, a, col, 'middle') + t(520, y + 86, 52, b, W, 'middle') + t(820, y + 84, 43, c, W, 'middle')
    return svg(530, o)


def refuse_card():
    o = box(120, 20, 760, 440, R)
    o += t(500, 120, 58, '음주측정 거부', W, 'middle')
    o += t(500, 250, 92, '1~5년 징역', R, 'middle')
    o += t(500, 330, 48, '또는 벌금', W, 'middle')
    o += t(500, 420, 68, '500만~2천만 원', R, 'middle')
    return svg(480, o)


def bottle(x, label, col, sub):
    o = f'<rect x="{x+115}" y="30" width="90" height="60" rx="12" fill="{col}"/>'
    o += box(x, 80, 320, 380, col, PANEL, 8, 50)
    o += t(x + 160, 250, 76, label, col, 'middle') + t(x + 160, 340, 34, sub, W, 'middle')
    return o


def washer_pick():
    o = bottle(130, '겨울용', G, '추위에 덜 얼어요') + check(290, 415, 40)
    o += bottle(560, '여름용', R, '겨울엔 얼 수 있어요') + cross(720, 410, 32, R, 14)
    return svg(480, o)


def windshield(x, frost):
    o = f'<path d="M{x+60},80 L{x+340},80 L{x+400},300 L{x},300 Z" fill="{PANEL}" stroke="{W}" stroke-width="8" stroke-linejoin="round"/>'
    if frost:
        for cx, cy in ((x + 110, 160), (x + 210, 220), (x + 290, 140)):
            o += f'<path d="M{cx-34},{cy} L{cx+34},{cy} M{cx},{cy-34} L{cx},{cy+34} M{cx-24},{cy-24} L{cx+24},{cy+24} M{cx+24},{cy-24} L{cx-24},{cy+24}" stroke="{BL}" stroke-width="8" stroke-linecap="round"/>'
    else:
        for k in (110, 200, 290):
            o += f'<path d="M{x+k},270 q-30,-40 0,-80 q30,-40 0,-80" fill="none" stroke="{OR}" stroke-width="12" stroke-linecap="round"/>'
    return o


def washer_defrost():
    o = windshield(20, True) + windshield(580, False)
    o += f'<path d="M455,190 L540,190" stroke="{Y}" stroke-width="16"/><path d="M525,160 L565,190 L525,220 Z" fill="{Y}"/>'
    o += t(220, 380, 50, '① 차가운 유리', BL, 'middle') + t(780, 380, 50, '② 유리 데우기', OR, 'middle')
    o += t(500, 460, 56, '③ 그다음 워셔액 뿌리기', Y, 'middle')
    return svg(490, o)


def washer_no():
    items = [('워셔액 통에', '냉각수·부동액', '시야를 가리고 도장이 상해요'), ('통이 비었을 때', '워셔 작동', '펌프가 상해요'), ('유리·와이퍼를', '휘발유·시너로 닦기', '유기 용제는 쓰지 않아요')]
    o = ''
    for i, (a, b, c) in enumerate(items):
        y = 10 + i * 165
        o += box(10, y, 980, 150, R, PANEL, 5, 24) + cross(95, y + 75, 34, R, 16)
        o += t(180, y + 70, 50, f'{a} {b}', W) + t(180, y + 122, 38, c, R, 'start', 700)
    return svg(510, o)
