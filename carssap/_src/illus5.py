"""2026-12-20 실용 카드용 예시 그림(v2 어두운 스타일). build_week5.py 에서 가져다 쓴다."""
import cards as C
from art import svg, t

BL, OR, Y, G, R, W = '#8ec0ff', '#ffb48f', '#ffd84d', '#7fe3b0', '#ff8a78', '#e8eefc'
RUB, RUBS = '#2b3550', '#9fb0d8'   # 고무 색, 고무 윤곽


def ill(pg, kick, title, art, lines, note=''):
    ls = ''.join(f'<div class="sm" style="margin-top:1.4cqw;font-size:6.2cqw">{x}</div>' for x in lines)
    nt = f'<div class="sm" style="font-size:4.4cqw;opacity:.65;margin-top:auto">{note}</div>' if note else ''
    return C.slide('v2', f'<div class="top"><b>CARSSAP</b><span class="pg">{pg}/5</span></div>'
        f'<div style="display:inline-block;background:{Y};color:#0b1226;font-weight:900;font-size:4.4cqw;padding:.6cqw 3cqw;border-radius:6cqw;margin-top:1cqw;align-self:flex-start">{kick}</div>'
        f'<div class="mid" style="margin-top:1.6cqw;font-size:9.6cqw">{title}</div>' + C.art_box(art) + ls + nt)


def y(c, s): return f'<span style="color:{c}">{s}</span>'


# ---------- 타이어 ----------
def tread_bands():
    def block(x0, ys, label, lc, foot, fc):
        x1 = x0 + 440
        gx0, gx1 = x0 + 165, x0 + 275
        p = f'M{x0},{ys} L{gx0},{ys} L{gx0},330 L{gx1},330 L{gx1},{ys} L{x1},{ys} L{x1},450 L{x0},450 Z'
        o = f'<path d="{p}" fill="{RUB}" stroke="{RUBS}" stroke-width="5" stroke-linejoin="round"/>'
        o += f'<rect x="{gx0+35}" y="306" width="40" height="24" fill="{Y}"/>'
        o += t(x0 + 220, 55, 54, label, lc, 'middle')
        o += t(x0 + 220, 515, 46, foot, fc, 'middle')
        return o
    o = block(20, 200, '새 타이어', G, '밴드가 안 보여요', W)
    o += block(540, 306, '많이 닳은 타이어', R, '밴드가 드러나요', R)
    o += t(240, 135, 46, '표시밴드', Y, 'middle')
    o += f'<path d="M240,150 L240,272" stroke="{Y}" stroke-width="6" stroke-dasharray="10 8" fill="none"/><path d="M224,268 L240,300 L256,268 Z" fill="{Y}"/>'
    o += t(760, 235, 46, '표시밴드', Y, 'middle')
    o += f'<path d="M760,248 L760,268" stroke="{Y}" stroke-width="6" fill="none"/><path d="M744,262 L760,296 L776,262 Z" fill="{Y}"/>'
    return svg(550, o)


def depth_gauge():
    o = ''
    p = 'M20,170 L130,170 L130,380 L330,380 L330,170 L430,170 L430,490 L20,490 Z'
    o += f'<path d="{p}" fill="{RUB}" stroke="{RUBS}" stroke-width="5" stroke-linejoin="round"/>'
    o += f'<path d="M230,184 L230,368" stroke="{Y}" stroke-width="7"/><path d="M214,198 L230,168 L246,198 Z" fill="{Y}"/><path d="M214,354 L230,382 L246,354 Z" fill="{Y}"/>'
    o += f'<text transform="translate(196,276) rotate(-90)" font-size="46" font-weight="900" fill="{Y}" text-anchor="middle">홈 깊이</text>'
    o += t(225, 120, 44, '타이어 홈 단면', W, 'middle')
    gx, gw = 520, 130
    o += f'<rect x="{gx}" y="70" width="{gw}" height="285" fill="{G}" opacity=".85"/>'
    o += f'<rect x="{gx}" y="355" width="{gw}" height="41" fill="#ffa52e"/>'
    o += f'<rect x="{gx}" y="396" width="{gw}" height="94" fill="{R}"/>'
    o += f'<rect x="{gx}" y="70" width="{gw}" height="420" fill="none" stroke="{W}" stroke-width="4" rx="10"/>'
    o += t(gx + gw / 2, 42, 40, '남은 깊이', W, 'middle')
    o += t(gx + gw + 28, 135, 46, '새 타이어', G, 'start') + t(gx + gw + 28, 185, 36, '홈이 깊어요', W, 'start', 600)
    o += f'<text x="{gx+gw+28}" y="366" font-weight="900"><tspan font-size="50" fill="#ffa52e">2.4mm</tspan><tspan font-size="34" fill="{W}" dx="10">고속도로</tspan></text>'
    o += f'<text x="{gx+gw+28}" y="440" font-weight="900"><tspan font-size="50" fill="{R}">1.6mm</tspan><tspan font-size="34" fill="{W}" dx="10">일반도로</tspan></text>'
    o += f'<path d="M{gx-18},355 L{gx},355 M{gx-18},396 L{gx},396" stroke="{W}" stroke-width="4"/>'
    return svg(520, o)


def wear_patterns():
    def panel(x0, kind, lab, lc, sub, sc):
        w = 290
        if kind == 'even':
            top = f'{x0},180 L{x0+w},180'
        elif kind == 'side':
            top = f'{x0},245 L{x0+w},155'
        else:
            top = f'{x0},150 Q{x0+w/2},330 {x0+w},150'
        p = f'M{top} L{x0+w},400 L{x0},400 Z'
        o = f'<path d="{p}" fill="{RUB}" stroke="{RUBS}" stroke-width="5" stroke-linejoin="round"/>'
        o += f'<path d="M{x0},140 L{x0+w},140" stroke="{W}" stroke-width="4" stroke-dasharray="12 10" opacity=".7"/>'
        o += t(x0 + w / 2, 122, 34, '새 타이어 높이', W, 'middle', 600).replace('<text', '<text opacity=".75"')
        o += t(x0 + w / 2, 462, 54, lab, lc, 'middle') + t(x0 + w / 2, 515, 42, sub, sc, 'middle', 700)
        return o
    o = panel(25, 'even', '고르게', G, '정상이에요', W)
    o += panel(355, 'side', '한쪽만', R, '닳으면 교체', R)
    o += panel(685, 'mid', '가운데만', '#ffa52e', '공기압 확인', '#ffa52e')
    o += t(500, 55, 44, '타이어 면을 옆에서 자르면', W, 'middle', 700)
    return svg(540, o)


# ---------- 와이퍼 ----------
def _glass(x0, y0, w, h, streaks, pivot):
    o = f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="26" fill="#12305e" stroke="{BL}" stroke-width="5"/>'
    px, py = pivot
    if streaks:
        for i, r in enumerate((120, 165, 210, 255, 300)):
            o += f'<path d="M{px-r*.78:.0f},{py-r*.62:.0f} A{r},{r} 0 0 1 {px+r*.78:.0f},{py-r*.62:.0f}" fill="none" stroke="#dce8ff" stroke-width="{8 if i%2==0 else 5}" opacity=".75" stroke-linecap="round" clip-path="url(#cp{x0})"/>'
    return o


def wiper_view():
    o = t(500, 55, 46, '와이퍼가 지나간 유리를 보세요', W, 'middle', 700)
    for x0, streak, lab, lc, mark in ((20, False, '깨끗이 닦임', G, '✓'), (520, True, '줄이 남음', R, '✕')):
        o += f'<clipPath id="cp{x0}"><rect x="{x0}" y="90" width="460" height="300" rx="26"/></clipPath>'
        o += _glass(x0, 90, 460, 300, streak, (x0 + 230, 365))
        if not streak:
            o += f'<text x="{x0+300}" y="270" font-size="130" text-anchor="middle" fill="{G}" opacity=".4" font-weight="900">✓</text>'
        o += f'<path d="M{x0+230},365 L{x0+90},150" stroke="#e8eefc" stroke-width="13" stroke-linecap="round"/><circle cx="{x0+230}" cy="365" r="17" fill="#e8eefc"/>'
        o += t(x0 + 230, 460, 58, f'{mark} {lab}', lc, 'middle')
    return svg(500, o)


def wiper_symptoms():
    o = t(500, 55, 46, '이런 증상이 보이면 점검해요', W, 'middle', 700)
    cols = (170, 500, 830)
    def box(cx): return f'<rect x="{cx-140}" y="100" width="280" height="230" rx="22" fill="#12305e" stroke="{BL}" stroke-width="5"/>'
    cx = cols[0]; o += box(cx)
    for yy in (150, 200, 250):
        o += f'<path d="M{cx-105},{yy+25} Q{cx},{yy-30} {cx+105},{yy+25}" fill="none" stroke="#dce8ff" stroke-width="8" opacity=".8" stroke-linecap="round"/>'
    cx = cols[1]; o += box(cx)
    o += f'<path d="M{cx-110},215 L{cx+110},215" stroke="#e8eefc" stroke-width="15" stroke-linecap="round"/>'
    for dy in (-1, 1):
        o += f'<path d="M{cx-108},{215+dy*42} q18,-22 36,0 t36,0 t36,0 t36,0 t36,0 t36,0" fill="none" stroke="{Y}" stroke-width="7" stroke-linecap="round"/>'
    cx = cols[2]; o += box(cx)
    o += f'<path d="M{cx-115},285 L{cx+115},285" stroke="{BL}" stroke-width="5"/>'
    o += f'<path d="M{cx-115},285 Q{cx},190 {cx+115},285" fill="none" stroke="#e8eefc" stroke-width="15" stroke-linecap="round"/>'
    o += f'<path d="M{cx},202 L{cx},278" stroke="{R}" stroke-width="6" stroke-dasharray="8 8"/>'
    for c, n in zip(cols, ('줄이 남아요', '소음·떨림', '날이 휘었어요')):
        o += t(c, 395, 52, n, R, 'middle')
    return svg(430, o)


def wiper_clean():
    o = t(500, 50, 46, '날 끝 고무를 헝겊으로 닦아요', W, 'middle', 700)
    o += f'<rect x="120" y="150" width="760" height="36" rx="14" fill="#e8eefc"/><rect x="120" y="184" width="760" height="22" rx="8" fill="#10131c" stroke="{RUBS}" stroke-width="3"/>'
    o += f'<rect x="340" y="95" width="250" height="140" rx="40" fill="#f1d9b5" stroke="#b9996a" stroke-width="4" transform="rotate(-6 465 165)"/>'
    o += f'<path d="M650,125 l90,0 M650,170 l90,0 M650,215 l90,0" stroke="{Y}" stroke-width="9" stroke-linecap="round"/>'
    for dx in (170, 210, 260, 310):
        o += f'<path d="M{dx},85 q-10,22 0,34 q10,-12 0,-34 z" fill="{BL}" opacity=".95"/>'
    o += f'<rect x="30" y="270" width="440" height="190" rx="26" fill="rgba(127,227,176,.14)" stroke="{G}" stroke-width="4"/>'
    o += t(250, 345, 60, '○ 괜찮아요', G, 'middle') + t(250, 415, 48, '물 + 헝겊', W, 'middle', 700)
    o += f'<rect x="530" y="270" width="440" height="190" rx="26" fill="rgba(255,138,120,.14)" stroke="{R}" stroke-width="4"/>'
    o += t(750, 345, 60, '✕ 안 돼요', R, 'middle') + t(750, 415, 42, '비눗물·휘발유·시너', W, 'middle', 700)
    return svg(480, o)


# ---------- 공기압 ----------
def label_place():
    o = '<g transform="translate(50,0)">' + f'<rect x="90" y="40" width="230" height="440" rx="95" fill="#1a2a52" stroke="{BL}" stroke-width="6"/>'
    o += f'<rect x="125" y="115" width="160" height="95" rx="26" fill="#0b1226" stroke="{BL}" stroke-width="3"/><rect x="125" y="305" width="160" height="80" rx="26" fill="#0b1226" stroke="{BL}" stroke-width="3"/>'
    for cx, cy in ((90, 130), (320, 130), (90, 385), (320, 385)):
        o += f'<rect x="{cx-18}" y="{cy-42}" width="36" height="84" rx="12" fill="#e8eefc"/>'
    o += f'<path d="M92,250 L26,222" stroke="{OR}" stroke-width="11" stroke-linecap="round"/>'
    o += t(-30, 205, 34, '운전석 문', OR, 'start')
    o += f'<circle cx="92" cy="275" r="24" fill="{Y}" stroke="#0b1226" stroke-width="4"/>'
    o += f'<path d="M116,275 L400,262" stroke="{Y}" stroke-width="6" stroke-dasharray="10 8"/>'
    o += t(40, 525, 42, '운전석 옆 기둥', Y, 'start')
    o += '</g>'
    o += f'<rect x="450" y="90" width="520" height="340" rx="28" fill="#f3f6fb" stroke="{Y}" stroke-width="6"/>'
    o += t(710, 170, 54, '타이어 공기압', '#0b1226', 'middle')
    o += f'<path d="M480,195 L940,195" stroke="#0b1226" stroke-width="3"/>'
    o += t(500, 280, 56, '앞', '#0b1226', 'start') + t(930, 280, 62, '○○○', '#c0392b', 'end')
    o += t(500, 365, 56, '뒤', '#0b1226', 'start') + t(930, 365, 62, '○○○', '#c0392b', 'end')
    o += t(710, 410, 32, '숫자는 차종마다 달라요', '#445', 'middle', 700)
    o += t(710, 55, 44, '라벨은 여기에 붙어 있어요', W, 'middle', 700)
    return svg(560, o)


def cold_rules():
    def row(y0, ok, a, b):
        c = G if ok else R
        bg = 'rgba(127,227,176,.13)' if ok else 'rgba(255,138,120,.14)'
        o = f'<rect x="20" y="{y0}" width="960" height="165" rx="28" fill="{bg}" stroke="{c}" stroke-width="4"/>'
        o += f'<circle cx="110" cy="{y0+82}" r="50" fill="{c}"/>' + t(110, y0 + 104, 64, '○' if ok else '✕', '#0b1226', 'middle')
        o += t(195, y0 + 82, 60, a, W, 'start') + t(195, y0 + 138, 42, b, c, 'start', 700)
        return o
    o = row(10, True, '3시간 넘게 세워 둔 뒤', '차가운 타이어예요')
    o += row(195, True, '1.6km 안만 달린 뒤', '이것도 차가운 타이어예요')
    o += row(380, False, '방금 달리고 난 직후', '공기압이 4~6psi 높게 나와요')
    return svg(555, o)


def tire_profiles():
    def tire(cx, rx, ry, patch, col, lab, sub, worn):
        gy = 400
        cy = gy - ry
        o = f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#1b2340" stroke="{RUBS}" stroke-width="14"/>'
        o += f'<ellipse cx="{cx}" cy="{cy}" rx="{rx*.45:.0f}" ry="{ry*.45:.0f}" fill="#0b1226" stroke="#c7d3f0" stroke-width="5"/>'
        o += f'<path d="M{cx-patch},{gy+6} L{cx+patch},{gy+6}" stroke="{col}" stroke-width="13" stroke-linecap="round"/>'
        for wx in worn:
            o += f'<circle cx="{cx+wx}" cy="{gy+6}" r="13" fill="{R}"/>'
        o += t(cx, 468, 54, lab, col, 'middle') + t(cx, 518, 38, sub, W, 'middle', 700)
        return o
    o = f'<path d="M10,406 L990,406" stroke="#6b7aa3" stroke-width="3"/>'
    o += tire(170, 125, 115, 110, R, '낮으면', '과다 마모·연비 저하', (-100, 100))
    o += tire(500, 112, 138, 68, G, '적정', '라벨 숫자대로', ())
    o += tire(830, 98, 152, 40, '#ffa52e', '높으면', '중앙 마모·제동거리↑', (0,))
    o += t(500, 50, 44, '타이어를 앞에서 본 모양', W, 'middle', 700)
    return svg(540, o)


def tpms_cold():
    o = ''
    for ang in (0, 60, 120):
        o += f'<g transform="translate(190,240) rotate({ang})"><path d="M0,-115 L0,115" stroke="{BL}" stroke-width="13" stroke-linecap="round"/><path d="M-27,-82 L0,-55 L27,-82 M-27,82 L0,55 L27,82" fill="none" stroke="{BL}" stroke-width="10" stroke-linecap="round"/></g>'
    o += t(190, 440, 46, '기온이 내려가면', BL, 'middle')
    o += f'<path d="M330,240 L405,240" stroke="{W}" stroke-width="11" stroke-linecap="round"/><path d="M388,208 L424,240 L388,272" fill="none" stroke="{W}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>'
    o += f'<circle cx="680" cy="240" r="190" fill="#10131c" stroke="{Y}" stroke-width="6"/>'
    o += f'<path d="M575,345 L575,215 Q575,120 680,120 Q785,120 785,215 L785,345 L742,345 Q742,280 680,280 Q618,280 618,345 Z" fill="#ffb020"/>'
    o += t(680, 250, 105, '!', '#10131c', 'middle', 900)
    o += t(680, 500, 46, '저압 타이어 경고등', Y, 'middle')
    return svg(540, o)
