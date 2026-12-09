"""N잡계산소 인스타 카드 생성기 (1080x1350 JPEG).
사용: python3 njob_cards.py specs.json 출력폴더루트
specs.json: [{"id": 1, "cards": [{"t": "cover|num|rows|steps|vs|cta", ...}]}]
폰트: 환경변수 NJOB_FONT (Pretendard 가변 ttf 경로). 저장소에는 폰트를 넣지 않는다.
팔레트: 크림 #FBF9F4 / 잉크 #191A1C / 앰버 #F5B301 (사이트와 동일)
"""
import sys, os, json, html
from playwright.sync_api import sync_playwright

FONT = os.environ.get('NJOB_FONT', '')
THEMES = {
 'base':   dict(dbg='#191A1C', lbg='#FBF9F4', ac='#F5B301', ac2='#F5B301', hl='rgba(245,179,1,.55)', wbg='rgba(245,179,1,.14)', cover='base'),
 'tax':    dict(dbg='#191A1C', lbg='#FBF9F4', ac='#F5B301', ac2='#F5B301', hl='rgba(245,179,1,.55)', wbg='rgba(245,179,1,.14)', cover='amber'),
 'refund': dict(dbg='#1B1512', lbg='#FFF6F0', ac='#E4472B', ac2='#E4472B', hl='rgba(228,71,43,.30)', wbg='rgba(228,71,43,.10)', cover='giant'),
 'rule':   dict(dbg='#191A1C', lbg='#FBF9F4', ac='#FF4B3A', ac2='#FF4B3A', hl='rgba(255,75,58,.28)', wbg='rgba(255,75,58,.10)', cover='alert'),
}
CSS = """
@font-face{font-family:'PretendardV';src:url('file://@@FONT@@');font-weight:100 900}
:root{--cream:#FBF9F4;--ink:#191A1C;--amber:#F5B301;--line:#E4DFD3;--mute:#6D6A62}
*{box-sizing:border-box;margin:0;padding:0}
body{width:1080px;height:1350px;font-family:'PretendardV','Pretendard',sans-serif;word-break:keep-all;letter-spacing:-.02em}
.c{width:1080px;height:1350px;position:relative;overflow:hidden;padding:84px 84px 72px;display:flex;flex-direction:column}
.light{background:var(--lbg);color:var(--ink)}
.dark{background:var(--dbg);color:var(--cream)}
.top{display:flex;justify-content:space-between;align-items:center;font-size:34px;font-weight:700;letter-spacing:.02em}
.logo{display:flex;align-items:center;gap:14px;font-weight:900;font-size:38px}
.logo i{font-style:normal;display:inline-block;width:54px;height:54px;border-radius:14px;background:var(--ink);color:var(--cream);text-align:center;line-height:52px;font-size:25px;font-weight:900;position:relative}
.dark .logo i{background:var(--cream);color:var(--ink)}
.logo i:after{content:"";position:absolute;left:12px;right:12px;bottom:8px;height:5px;border-radius:3px;background:#F5B301}
.tag{font-size:30px;font-weight:700;color:var(--mute)}
.dark .tag{color:#B8B3A6}
em{font-style:normal;color:var(--ac)}
.light em{background:linear-gradient(transparent 62%,var(--hl) 62%);color:var(--ink)}
.hk{font-size:156px;line-height:1.14;font-weight:900;letter-spacing:-.045em;margin-top:auto}
.sub{font-size:56px;font-weight:500;margin-top:34px;color:#CFC9BA;line-height:1.4}
.swipe{margin-top:auto;padding-top:60px;font-size:42px;font-weight:800;color:var(--ac);display:flex;justify-content:space-between}
.cv-stat .stat{white-space:nowrap;font-size:292px;line-height:.95;font-weight:900;letter-spacing:-.07em;color:var(--ac);margin-top:auto}
.cv-stat .stat small{font-size:112px;letter-spacing:-.04em;margin-left:6px}
.cv-stat .hk{font-size:104px;margin-top:30px}
.cv-amber{background:var(--cvbg,#F5B301)!important;color:var(--cvfg,#191A1C)}
.cv-amber .hk{font-size:184px;line-height:1.1;letter-spacing:-.055em}
.cv-amber em{color:var(--cvem,#fff);background:var(--cvfg,#191A1C);padding:0 22px;border-radius:18px;display:inline-block;line-height:1.15;margin-top:10px}
.cv-amber .sub{color:var(--cvfg,#191A1C);font-weight:800}.cv-amber .swipe{color:var(--cvfg,#191A1C)}.cv-amber .tag{color:var(--cvfg,#191A1C)}
.cv-amber .logo i{background:var(--cvfg,#191A1C);color:var(--cvbg,#FBF9F4)}
.cv-giant{background:var(--cream)!important;color:#191A1C}
.cv-giant .gi{white-space:nowrap;font-size:470px;line-height:.9;font-weight:900;letter-spacing:-.09em;color:var(--ac);margin-top:auto;margin-left:-14px}
.cv-giant .gi small{font-size:230px;letter-spacing:-.04em}
.cv-giant .hk{font-size:132px;margin-top:20px}
.cv-giant .sub{color:var(--mute)}.cv-giant .tag{color:var(--mute)}.cv-giant em{color:var(--ac)}
.cv-giant .logo i{background:#191A1C;color:#FBF9F4}
.cv-alert .hz{position:absolute;left:0;right:0;height:46px;background:repeating-linear-gradient(135deg,var(--ac) 0 34px,#191A1C 34px 68px)}
.cv-alert .hz.t{top:0}.cv-alert .hz.b{bottom:0}
.cv-alert .top{margin-top:30px}
.cv-alert .hk{font-size:150px}
.pg{font-size:28px;font-weight:700;color:var(--mute);letter-spacing:.04em}
.ft{margin-top:auto;display:flex;justify-content:space-between;align-items:flex-end;font-size:30px;font-weight:600;color:var(--mute);padding-top:30px}
.note{font-size:36px;color:var(--mute);font-weight:500;line-height:1.45;margin-top:22px}
.mid{flex:1;display:flex;flex-direction:column;justify-content:center;padding-bottom:10px}
.ttl{font-size:100px;line-height:1.22;font-weight:900;letter-spacing:-.04em}
.lab{font-size:54px;font-weight:700;color:var(--mute)}
.big{font-size:300px;line-height:1;font-weight:900;letter-spacing:-.07em;margin-top:26px}
.big small{font-size:116px;letter-spacing:-.03em;margin-left:8px}
.cap{font-size:60px;line-height:1.5;font-weight:600;margin-top:36px}
.rows{margin-top:44px;display:flex;flex-direction:column;gap:20px}
.row{display:grid;grid-template-columns:1fr auto;gap:24px;align-items:center;background:#fff;border:2px solid var(--line);border-radius:26px;padding:38px 44px;font-size:52px;font-weight:700;line-height:1.35}
.row b{font-size:64px;font-weight:900;color:var(--ink);letter-spacing:-.04em;text-align:right;white-space:nowrap}
.row.hl{background:var(--dbg);color:var(--cream);border-color:var(--dbg)}.row.hl b{color:var(--ac2)}
.row span small{display:block;font-size:34px;font-weight:500;color:var(--mute);margin-top:4px}
.row.hl span small{color:#B8B3A6}
.st{display:grid;grid-template-columns:104px 1fr;gap:34px;align-items:center;margin-top:54px;font-size:66px;font-weight:700;line-height:1.38}
.st i{font-style:normal;width:104px;height:104px;border-radius:50%;background:var(--dbg);color:var(--ac2);display:grid;place-items:center;font-size:52px;font-weight:900}
.two{display:grid;grid-template-columns:1fr 1fr;gap:24px;margin-top:52px}
.col{border-radius:28px;padding:46px 34px;font-size:52px;font-weight:700;line-height:1.4}
.col h4{font-size:58px;font-weight:900;margin-bottom:22px;letter-spacing:-.03em}
.col.a{background:var(--dbg);color:var(--cream)}.col.a h4{color:var(--ac2)}
.col.b{background:#fff;border:2px solid var(--line)}
.col p{margin-top:16px;padding-left:34px;position:relative}
.col p:before{content:"•";position:absolute;left:6px;color:var(--ac2);font-weight:900}
.col.b p:before{color:var(--mute)}
.warn{margin-top:52px;border:3px solid var(--ac2);border-radius:28px;padding:50px 46px;font-size:60px;font-weight:700;line-height:1.5;background:var(--wbg)}
.cta{font-size:132px;line-height:1.22;font-weight:900;letter-spacing:-.045em;margin-top:auto}
.btn{margin-top:54px;background:var(--ac);color:var(--ink);border-radius:30px;padding:46px 48px;font-size:60px;font-weight:900;line-height:1.35;display:flex;align-items:center;gap:20px}
.btn small{display:block;font-size:40px;font-weight:600;margin-top:6px}
.hint{margin:40px auto 0;border:3px solid var(--ac);border-radius:28px;padding:34px 44px;text-align:center;background:var(--wbg)}.hint b{display:block;font-size:48px;font-weight:900;color:var(--cream);letter-spacing:-.03em}
.url{margin-top:34px;font-size:44px;font-weight:800;color:var(--cream);text-align:center;letter-spacing:.01em}
"""

def e(s):
    return html.escape(str(s), quote=False).replace('&lt;br&gt;', '<br>').replace('&lt;em&gt;', '<em>').replace('&lt;/em&gt;', '</em>').replace('&lt;small&gt;', '<small>').replace('&lt;/small&gt;', '</small>')

def head(tag, dark):
    return '<div class="top"><div class="logo"><i>N잡</i><span>N잡계산소</span></div><div class="tag">%s</div></div>' % e(tag)

def foot(n, total, note=''):
    return '<div class="ft"><span>%s</span><span class="pg">%d / %d</span></div>' % (e(note) if note else 'smartmyjob.com', n, total)

def vars_(th):
    v = '--dbg:%s;--lbg:%s;--ac:%s;--ac2:%s;--hl:%s;--wbg:%s' % (th['dbg'], th['lbg'], th['ac'], th['ac2'], th['hl'], th['wbg'])
    for k in ('cvbg', 'cvfg', 'cvem'):
        if th.get(k): v += ';--%s:%s' % (k, th[k])
    return v

def card(c, n, total, tag, th):
    t = c['t']
    V = vars_(th)
    if t == 'cover':
        kind = th['cover']
        sw = '<div class="swipe"><span>옆으로 넘겨보세요</span><span>→</span></div>'
        sub = '<div class="sub">%s</div>' % e(c.get('sub', ''))
        if kind == 'stat':
            mid = '<div class="stat">%s</div><div class="hk">%s</div>%s' % (e(c['stat']), e(c['hk']), sub)
        elif kind == 'giant':
            mid = '<div class="gi" style="%s">%s</div><div class="hk">%s</div>%s' % (('font-size:%spx' % c['gs']) if c.get('gs') else '', e(c['stat']), e(c['hk']), sub)
        elif kind == 'alert':
            mid = '<div class="hk" style="margin-top:auto">%s</div>%s' % (e(c['hk']), sub)
        else:
            mid = '<div class="hk" style="margin-top:auto">%s</div>%s' % (e(c['hk']), sub)
        hz = '<div class="hz t"></div><div class="hz b"></div>' if kind == 'alert' else ''
        return '<div class="c dark cv-%s" style="%s">%s%s%s%s</div>' % (kind, V, hz, head(tag, True), mid, sw)
    if t == 'cta':
        return '<div class="c dark" style="' + V + '">%s<div class="cta">%s</div><div class="btn"><div>%s<small>%s</small></div><span style="margin-left:auto">→</span></div><div class="url">smartmyjob.com</div><div class="hint"><b>%s</b></div><div class="ft" style="color:#B8B3A6"><span></span><span class="pg" style="color:#B8B3A6">%d / %d</span></div></div>' % (head(tag, True), e(c['hd']), e(c['btn']), e(c.get('btn2', '')), e(c.get('hint', '바로가기 링크는 프로필에 있어요')), n, total)
    body = ''
    if t == 'num':
        body = '<div class="lab">%s</div><div class="big">%s</div><div class="cap">%s</div>' % (e(c['lab']), e(c['big']), e(c['cap']))
    elif t == 'rows':
        rs = ''.join('<div class="row%s"><span>%s%s</span><b>%s</b></div>' % (' hl' if r.get('hl') else '', e(r['l']), ('<small>%s</small>' % e(r['s'])) if r.get('s') else '', e(r['r'])) for r in c['rows'])
        body = '<div class="ttl">%s</div><div class="rows">%s</div>' % (e(c['ttl']), rs)
    elif t == 'steps':
        ss = ''.join('<div class="st"><i>%d</i><div>%s</div></div>' % (i + 1, e(s)) for i, s in enumerate(c['steps']))
        body = '<div class="ttl">%s</div>%s' % (e(c['ttl']), ss)
    elif t == 'vs':
        def col(k, cls):
            d = c[k]
            return '<div class="col %s"><h4>%s</h4>%s</div>' % (cls, e(d['h']), ''.join('<p>%s</p>' % e(x) for x in d['p']))
        body = '<div class="ttl">%s</div><div class="two">%s%s</div>' % (e(c['ttl']), col('a', 'a'), col('b', 'b'))
    elif t == 'warn':
        body = '<div class="ttl">%s</div><div class="warn">%s</div>' % (e(c['ttl']), e(c['txt']))
    note = ('<div class="note">%s</div>' % e(c['note'])) if c.get('note') else ''
    return '<div class="c light" style="' + V + '">%s<div class="mid">%s%s</div>%s</div>' % (head(tag, False), body, note, foot(n, total, c.get('foot', '')))

def render(specs, root, tag_default='N잡 · 직장인 부업'):
    css = CSS.replace('@@FONT@@', FONT)
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={'width': 1080, 'height': 1350}, device_scale_factor=1)
        for post in specs:
            out = os.path.join(root, str(post['id']))
            os.makedirs(out, exist_ok=True)
            cards = post['cards']
            for i, c in enumerate(cards, 1):
                h = '<!doctype html><meta charset=utf-8><style>%s</style>%s' % (css, card(c, i, len(cards), post.get('tag', tag_default), THEMES[post.get('theme', 'tax')]))
                pg.set_content(h)
                pg.wait_for_timeout(250)
                pg.evaluate('document.fonts.ready')
                pg.screenshot(path=os.path.join(out, '%02d.jpg' % i), type='jpeg', quality=90)
            print('post', post['id'], len(cards), 'cards')
        b.close()

if __name__ == '__main__':
    render(json.load(open(sys.argv[1], encoding='utf-8')), sys.argv[2])
