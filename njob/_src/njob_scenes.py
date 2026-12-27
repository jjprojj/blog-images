"""장면·문서 모양 카드 생성기 (1080x1350 JPEG). 2026-12-27 뮤즈 상의 후 추가.
형식: chat(퇴근 후 9시) / receipt(통장 영수증) / cal(세 칸 체크) / badge(설명형, 사원증)
사용: NJOB_FONT=... python3 njob_scenes.py 출력폴더루트   (POSTS의 번호 폴더에 01.jpg~ 저장)
카드 내용은 POSTS를 고쳐 쓴다. 숫자는 공식 자료로 확인한 것만."""
import os, sys
from playwright.sync_api import sync_playwright

FONT = os.environ['NJOB_FONT']
CSS = """@font-face{font-family:P;src:url('file://%s');font-weight:100 900}
*{margin:0;padding:0;box-sizing:border-box;font-family:P;letter-spacing:-.02em}
body{width:1080px;height:1350px;overflow:hidden;word-break:keep-all}
.c{width:1080px;height:1350px;padding:64px 72px 56px;display:flex;flex-direction:column}
.top{display:flex;justify-content:space-between;align-items:center;font-size:32px;font-weight:700}
.logo{font-size:38px;font-weight:900}
.mid{flex:1;display:flex;flex-direction:column;justify-content:center;gap:34px;min-height:0}
.ft{display:flex;justify-content:space-between;font-size:29px;font-weight:600;opacity:.65}
h1{font-size:88px;line-height:1.22;font-weight:900;letter-spacing:-.04em}
h2{font-size:70px;line-height:1.25;font-weight:900;letter-spacing:-.035em}
.note{font-size:34px;line-height:1.45;opacity:.7;font-weight:500}
b.r{color:#e24a2e}
/* chat */
.chat{background:#ded3e6;color:#17202b}
.who{display:flex;gap:24px;align-items:flex-start}
.av{flex:0 0 128px;height:128px;border-radius:52px;background:#4a3d57;color:#fff;font-size:40px;font-weight:800;display:grid;place-items:center}
.bb{background:#fff;border-radius:40px;padding:36px 44px;font-size:50px;font-weight:700;line-height:1.45;max-width:780px}
.me{align-self:flex-end;background:#ffd93d;border-radius:40px;padding:34px 46px;font-size:48px;font-weight:800;line-height:1.4;max-width:800px}
.input{background:#fff;border-radius:60px;padding:34px 46px;font-size:36px;color:#8a96a3;margin-bottom:24px}
.chip{align-self:flex-start;background:#4a3d57;color:#fff;border-radius:99px;padding:8px 26px;font-size:30px;font-weight:700}
/* receipt */
.rc{background:#1c2430;color:#fff}
.paper{background:#fbfaf6;color:#1b1b1b;padding:54px 56px 80px;clip-path:polygon(0 0,100%% 0,100%% calc(100%% - 30px),95%% 100%%,90%% calc(100%% - 30px),85%% 100%%,80%% calc(100%% - 30px),75%% 100%%,70%% calc(100%% - 30px),65%% 100%%,60%% calc(100%% - 30px),55%% 100%%,50%% calc(100%% - 30px),45%% 100%%,40%% calc(100%% - 30px),35%% 100%%,30%% calc(100%% - 30px),25%% 100%%,20%% calc(100%% - 30px),15%% 100%%,10%% calc(100%% - 30px),5%% 100%%,0 calc(100%% - 30px))}
.ph{text-align:center;font-size:44px;font-weight:900}
.hr{border-top:4px dashed #bbb;margin:34px 0}
.ln{display:flex;justify-content:space-between;align-items:center;gap:30px;font-size:46px;font-weight:700;line-height:1.35;margin:30px 0}
.ln b{font-weight:900;white-space:nowrap}
.ln small{display:block;font-size:31px;font-weight:500;color:#777}
.circ{border:7px solid #e24a2e;border-radius:50%%;padding:4px 40px;color:#e24a2e}
.pt{font-size:44px;line-height:1.6;font-weight:700}
/* calendar / paper check */
.cal{background:#f3efe6;color:#1b1b1b}
.box{background:#fff;border-radius:34px;box-shadow:0 14px 40px #0002;overflow:hidden}
.mh{background:#24406b;color:#fff;font-size:46px;font-weight:900;padding:28px 44px}
.gr{display:grid;grid-template-columns:repeat(7,1fr);padding:22px;text-align:center}
.gr i{font-style:normal;font-size:30px;color:#999}
.gr div{height:92px;display:flex;align-items:center;justify-content:center;font-size:42px;font-weight:600;color:#333}
.gr div.m{font-weight:900;color:#fff}
.gr div.m span{width:84px;height:84px;border-radius:50%%;background:#e24a2e;display:grid;place-items:center}
.day{display:grid;grid-template-columns:210px 1fr;align-items:stretch}
.day .d{background:#e24a2e;color:#fff;display:flex;flex-direction:column;justify-content:center;align-items:center;font-size:92px;font-weight:900;line-height:1}
.day .d small{font-size:32px;margin-bottom:10px}
.day .t{padding:38px 40px;font-size:46px;font-weight:800;line-height:1.4}
.day .t small{display:block;font-size:33px;font-weight:500;color:#666;margin-top:8px}
.ck{display:grid;grid-template-columns:72px 1fr;gap:30px;align-items:center;padding:36px 44px;border-bottom:2px solid #eee;font-size:46px;font-weight:700;line-height:1.4}
.ck:before{content:"";width:64px;height:64px;border:5px solid #24406b;border-radius:14px}
.link{font-size:34px;line-height:1.55;font-weight:700;text-align:center}
/* badge */
.bd{background:#191a1c;color:#fbf9f4}
.ids{display:flex;justify-content:center;gap:54px}
.id{width:390px;height:520px;background:#fbf9f4;color:#191a1c;border-radius:34px;padding:32px;text-align:center;position:relative}
.id .hole{width:130px;height:24px;border-radius:12px;background:#191a1c;margin:0 auto 40px}
.id .face{width:170px;height:170px;border-radius:50%%;background:#d8d3c6;margin:0 auto;position:relative;overflow:hidden}
.id .face:before{content:"";position:absolute;left:55px;top:34px;width:60px;height:60px;border-radius:50%%;background:#8a867b}
.id .face:after{content:"";position:absolute;left:28px;top:102px;width:114px;height:100px;border-radius:50%%;background:#8a867b}
.id h3{font-size:56px;font-weight:900;margin-top:36px}
.id p{font-size:32px;color:#6d6a62;margin-top:8px}
.id em{position:absolute;left:0;right:0;bottom:0;height:64px;border-radius:0 0 34px 34px;background:#f5b301}
.row{display:flex;justify-content:space-between;align-items:center;background:#fbf9f4;color:#191a1c;border-radius:28px;padding:40px 46px;font-size:50px;font-weight:800}
.row small{display:block;font-size:32px;font-weight:500;color:#6d6a62}
.row b{font-size:56px;font-weight:900;white-space:nowrap}
.row.h{background:#f5b301}
.y{color:#f5b301}
""" % FONT

def page(cls, tag, body, n, total, foot='smartmyjob.com'):
    return ('<!doctype html><meta charset=utf-8><style>%s</style><div class="c %s"><div class="top"><span class="logo">N잡계산소</span><span>%s</span></div>'
            '<div class="mid">%s</div><div class="ft"><span>%s</span><span>%d / %d</span></div></div>') % (CSS, cls, tag, body, foot, n, total)

def boss(t): return '<div class="who"><div class="av">팀장</div><div class="bb">%s</div></div>' % t
def info(t): return '<div class="who"><div class="av">N잡</div><div class="bb">%s</div></div>' % t
def me(t): return '<div class="me">%s</div>' % t
def rc(title, inner): return '<h2>%s</h2><div class="paper">%s</div>' % (title, inner)
def ln(l, r, s=''): return '<div class="ln"><span>%s%s</span><b>%s</b></div>' % (l, '<small>%s</small>' % s if s else '', r)
def day(d, t, s): return '<div class="box day"><div class="d"><small>1월</small>%s</div><div class="t">%s<small>%s</small></div></div>' % (d, t, s)
def checks(xs): return '<div class="box">%s</div>' % ''.join('<div class="ck"><div>%s</div></div>' % x for x in xs)
def ids():
    one = '<div class="id"><div class="hole"></div><div class="face"></div><h3>%s</h3><p>%s</p><em></em></div>'
    return '<div class="ids">%s%s</div>' % (one % ('본업', '첫 번째 사원증'), one % ('투잡', '두 번째 사원증'))
def calendar():
    g = ''.join('<i>%s</i>' % d for d in '일월화수목금토')
    for i in range(42):
        n = i - 4  # 2027-01-01 금요일
        s = str(n) if 1 <= n <= 31 else ''
        g += '<div class="m"><span>%s</span></div>' % s if n in (15, 17, 19) else '<div>%s</div>' % s
    return '<div class="box"><div class="mh">2027년 1월</div><div class="gr">%s</div></div>' % g

SWIPE = '옆으로 넘겨보세요 →'
# (번호): (css, 상단 꼬리표, [(본문, 왼쪽 아래 글)])
POSTS = {
16: ('chat', '퇴근 후 9시 · 1화', [
    ('<span class="chip">예시 상황</span>' + boss('<span style="font-size:76px;font-weight:900">주말에<br>뭐 하세요?</span>') + me('…') +
     '<h1>새해 부업,<br>말하기 전에<br>볼 것</h1><div class="input">메시지를 입력하세요 |</div>', SWIPE),
    (me('부업 시작하려는데<br>뭐부터 봐야 해?') + info('회사 <b class="r">취업규칙과 근로계약서</b>부터 열어요') + info('겸업(다른 일) 조항 문구를 찾아요') + '<p class="note">회사마다 규정이 달라요.</p>', ''),
    (me('조항이 있으면<br>못 하는 거야?') + info('두 종류가 있어요') + info('<b class="r">금지형</b><br>겸업 자체를 막아요. 예외가 있는지 봐요') + info('<b class="r">허가·신고형</b><br>알리면 할 수 있어요. 절차를 확인해요'), ''),
    (me('말하기 전에<br>뭘 적어 둘까?') + info('① 어떤 일인지<br>② 언제 하는지<br>③ 언제부터 얼마나<br>④ 본업과 겹치거나 회사 자원을 쓰는지') + info('신청 방법과 <b class="r">담당 부서</b>도 확인해요'), ''),
    ('<span class="chip">허가·신고형일 때 말 꺼내는 예시</span>' + me('팀장님, 퇴근 뒤에 하려는 일이 있어요. 회사 규정상 어떤 절차가 필요한지 여쭤봐도 될까요?') + info('받은 답은 <b class="r">글로 남겨</b> 두세요.<br>애매하면 인사 담당자에게 문서로 물어봐요') + '<p class="note">2026년 12월 기준 · 일반적인 정보이며 법률 상담이 아니에요.</p>', ''),
    ('<h2>저장해 두는<br>말하기 전 체크</h2>' + checks(['취업규칙·근로계약서의 겸업 조항', '금지형인지 허가·신고형인지', '일·시간·기간·겹치는 점 메모', '답을 글로 남기기']) +
     '<div class="link">내 부업이 걸릴지 궁금하면<br>겸업금지 위반 위험도 체크<br>바로가기 링크는 프로필에 있어요</div>', ''),
]),
15: ('rc', '통장 영수증 · 1화', [
    ('<h1>2026년에 번<br>부업 소득,<br>건보료엔 언제?</h1><div class="paper"><div class="ph">영 수 증</div><div class="hr"></div>' + ln('번 해', '2026년') + ln('소득 종류', '월급 말고') + ln('반영되는 달', '<span class="circ">?</span>') + '</div>', SWIPE),
    (rc('따로 붙는 선', '<div class="ph">월급 말고 번 돈 (연)</div><div class="hr"></div><div class="ph" style="font-size:150px">2,000<span style="font-size:70px">만 원</span></div><div class="hr"></div><p class="pt">이자·배당·사업·근로·연금·기타소득을 합쳐 이 선을 <b class="r">넘으면</b> 직장가입자가 건보료를 따로 내요. 비과세 소득은 빼요.</p>'), '국민건강보험법 시행령 제41조 · 2026년 12월 기준'),
    (rc('언제 소득으로<br>계산할까?', ln('2027년 1~10월', '2025년 소득') + ln('<b class="r">2027년 11~12월</b>', '<b class="r">2026년 소득</b>') + ln('<b class="r">2028년 1~10월</b>', '<b class="r">2026년 소득</b>') + '<div class="hr"></div><p class="pt" style="font-size:34px;color:#666">연금소득은 기준 연도가 달라요.</p>'), '국민건강보험법 시행령 제41조 · 2026년 12월 기준'),
    (rc('월급 건보료와<br>다른 점', ln('월급 건보료', '월급 기준', '회사와 함께 내요') + '<div class="hr"></div>' + ln('따로 붙는 건보료', '월급 말고 소득', '직장가입자가 내요') + '<div class="hr"></div>' + ln('2027년 보험료율', '7.19%', '2026년과 같아요')), '국민건강보험법 제76조 · 정책브리핑 · 2026년 12월 기준'),
    (rc('빈칸에 내 숫자를<br>넣어 볼까?', ln('부업 소득', '______') + ln('따로 내는 건보료', '<span class="circ">?</span>') + '<div class="hr"></div><p class="pt" style="text-align:center">투잡 건강보험료 계산기<br>바로가기 링크는 프로필에 있어요</p>') + '<p class="note">소득 종류마다 반영 방식이 다를 수 있어요. 고지서와 공단 안내로 확인해 주세요. 세무 상담이 아니에요.</p>', ''),
]),
14: ('cal', '세 칸 체크 · 1화', [
    ('<h1>1월 연말정산<br>달력에 적을 <b class="r">세 칸</b></h1>' + calendar(), SWIPE),
    ('<h2>이 세 날만 적어요</h2>' + day('15', '간소화 서비스 열림', '조회해서 빠진 자료 찾기') + day('17', '의료비 신고 마감', '안 뜨는 의료비는 15~17일 신고센터에') + day('19', '일괄제공 동의 마감', '회사가 일괄제공을 쓸 때') , '국세청 2026년 12월 안내'),
    ('<h2>간소화에 안 뜨면<br>끝이 아니에요</h2>' + checks(['조회해서 <b class="r">빠진 것</b>을 찾기', '발급기관에서 증빙 받기<br><span style="font-size:34px;font-weight:500;color:#666">학원비는 교육비납입증명서 (공제 대상 수강료만)</span>', '회사에 따로 제출하기']), '정책브리핑 2026년 12월 16일 안내'),
    ('<h2>저장해 두는<br>세 칸 체크</h2>' + checks(['12월 31일: 올해 공제분은 이날까지', '1월 15일: 간소화 조회<br>(의료비 신고 15~17일)', '1월 19일: 일괄제공 동의']) +
     '<div class="link">회사가 두 곳이면<br>이중근로 연말정산 계산기<br>바로가기 링크는 프로필에 있어요</div><p class="note" style="text-align:center">일반적인 정보이며 세무 상담이 아니에요.</p>', ''),
]),
13: ('bd', '부업 기본', [
    ('<h1>사원증이 두 개면<br>4대보험도<br><span class="y">두 번 들까?</span></h1>' + ids(), SWIPE),
    ('<h2>먼저 보는 선</h2><div style="font-size:340px;font-weight:900;line-height:1" class="y">60<span style="font-size:110px">시간</span></div><p style="font-size:54px;line-height:1.55;font-weight:700">한 달 소정근로시간(일하기로 정한 시간)이 60시간 미만이면 건강보험·국민연금 직장가입에서 원칙적으로 빠져요</p><p class="note">국민연금은 예외가 있어요. 근로계약으로 일하는 경우의 설명이에요.</p>', '4대사회보험 정보연계센터 · 2026년 12월 기준'),
    ('<h2>두 곳에서 일하면?</h2>' + ''.join('<div class="row%s"><span>%s<small>%s</small></span><b>%s</b></div>' % r for r in [('', '국민연금', '가입 대상이면', '각 사업장'), ('', '건강보험', '가입 대상이면', '각 사업장'), (' h', '고용보험', '두 곳이어도', '한 곳만'), ('', '산재보험', '근로시간과 상관없이', '각 사업장')]), '4대사회보험 정보연계센터 · 2026년 12월 기준'),
    ('<h2>고용보험은<br>어느 곳?</h2><p style="font-size:52px;line-height:1.7;font-weight:700">① 월평균보수가 많은 곳<br>② 같으면 정한 근로시간이 긴 곳<br>③ 그것도 같으면 내가 고른 곳</p><div class="row h" style="display:block;font-size:44px;line-height:1.5">예외: 고용보험은 60시간 미만이어도 3개월 이상 계속 일하면 대상</div><div class="row" style="display:block;font-size:44px;line-height:1.5">예외: 국민연금은 여러 곳을 합쳐 60시간 이상이면 신청해 가입 가능</div>', '4대사회보험 정보연계센터 · 국민연금공단'),
    ('<h1>두 번째 일,<br>건보료는<br>얼마일까?</h1><div class="row h" style="display:block;text-align:center;font-size:56px">투잡 건강보험료 계산기<small>내 소득을 넣어 확인해 보세요</small></div><div class="row" style="justify-content:center;font-size:46px">바로가기 링크는 프로필에 있어요</div><p class="note">프리랜서(사업소득) 계약은 기준이 다를 수 있어요. 세무 상담이 아니에요.</p>', ''),
]),
}

def render(root, ids_=None):
    tmp = os.path.join(root, '_tmp.html')
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1350})
        for no, (cls, tag, cards) in POSTS.items():
            out = os.path.join(root, str(no)); os.makedirs(out, exist_ok=True)
            for i, (body, foot) in enumerate(cards, 1):
                open(tmp, 'w', encoding='utf-8').write(page(cls, tag, body, i, len(cards), foot or 'smartmyjob.com'))
                pg.goto('file://' + os.path.abspath(tmp)); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(250)
                over = pg.evaluate("(()=>{const m=document.querySelector('.mid');return m.scrollHeight-m.clientHeight})()")
                if over > 2: print('OVERFLOW', no, i, over)
                pg.screenshot(path=os.path.join(out, '%02d.jpg' % i), type='jpeg', quality=90)
        b.close()
    os.remove(tmp)

if __name__ == '__main__':
    render(sys.argv[1])
