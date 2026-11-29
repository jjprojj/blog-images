"""v2 표지: 어둡고 극적인 히어로 + 짧은 궁금증 제목 (모터위켄드·모터트렌드 스타일 참고)"""
import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from art import *
import cards as C
CSS2='''
.v2{background:radial-gradient(90% 55% at 70% 38%,#1d3a78 0%,#0b1226 58%,#05070d 100%);color:#fff}
.v2 .top{opacity:1;font-size:4.4cqw;letter-spacing:.2em;font-weight:700;border-bottom:1px solid rgba(255,255,255,.3);padding-bottom:2.6cqw}
.v2 .top b{letter-spacing:.3em;font-weight:900}
.v2 .hk{font-size:15.5cqw;line-height:1.08;font-weight:900;letter-spacing:-.05em;margin-top:6cqw;text-wrap:balance}
.v2 .hk em{font-style:normal;color:#ffd84d}
.v2 .sb{font-size:6.2cqw;font-weight:500;opacity:.88;margin-top:3cqw}
.v2 .art{flex:1;display:flex;align-items:center}
.v2 .chips{display:flex;gap:2.4cqw}
.v2 .chip{flex:1;border:1px solid rgba(255,255,255,.28);border-radius:2.6cqw;padding:2.8cqw 2cqw;text-align:center;background:rgba(255,255,255,.06)}
.v2 .chip small{display:block;font-size:3.9cqw;opacity:.75;font-weight:500}
.v2 .chip b{display:block;font-size:6.6cqw;font-weight:900;margin-top:.6cqw}
.v2 .chip b.a{color:#7db3ff}.v2 .chip b.o{color:#ffa77a}.v2 .chip b.y{color:#ffd84d}
.v2 .swipe{display:flex;justify-content:space-between;align-items:center;font-size:4.4cqw;font-weight:700;opacity:.9}
.v2 .swipe .go{display:flex;align-items:center;gap:2cqw;font-weight:900;border-bottom:2px solid #ffd84d;padding-bottom:1cqw;font-size:4.8cqw}
.v2 .swipe .go img{width:7cqw;height:7cqw;border-radius:1.8cqw}
.v2 .vs{position:absolute;right:7cqw;top:47%;width:15cqw;height:15cqw;border-radius:50%;background:#ffd84d;color:#0b1226;font-weight:900;font-size:6.6cqw;display:grid;place-items:center;box-shadow:0 0 0 1.4cqw rgba(255,216,77,.25)}
'''
def vs_art(A,B,na,nb,ka=None):
    s=900/max(A['L'],B['L']); hm=max(A['H'],B['H'])*s; g=int(hm)+40; H=g+90
    lo,hi=sorted([A['L'],B['L']]); x0=50
    o=''
    if hi>lo: o+=f'<rect x="{x0+lo*s:.1f}" y="{g-hm-10:.1f}" width="{(hi-lo)*s:.1f}" height="{hm+10:.1f}" fill="#ffd84d" fill-opacity=".85"/>'
    o+=car(x0,g,A['L'],A['H'],A['wb'],A,'#2f7be0',s,.4,fill='#2f7be0',stroke='#8ec0ff',sw=7,wincol='#0b1226',winop=.3)
    o+=car(x0,g,B['L'],B['H'],B['wb'],B,'#ff7a3d',s,.12,fill='#ff7a3d',stroke='#ffb48f',sw=7,wincol='#0b1226',winop=.3)
    o+=f'<line x1="20" x2="980" y1="{g}" y2="{g}" stroke="#6b7aa3" stroke-width="3"/>'
    o+=f'<circle cx="80" cy="{g+52}" r="14" fill="#8ec0ff"/>'+t(106,g+66,46,na,'#8ec0ff')
    o+=f'<circle cx="560" cy="{g+52}" r="14" fill="#ffb48f"/>'+t(586,g+66,46,nb,'#ffb48f')
    return svg(H,o)
def chip(lbl,val,cls): return f'<div class="chip"><small>{lbl}</small><b class="{cls}">{val}</b></div>'
def cover_vs(A,B,na,nb,hook,sub,chips):
    return C.slide('v2',f'<div class="top"><b>CARSSAP</b><span>크기 겹쳐 보기</span></div><div class="hk">{hook}</div><div class="sb">{sub}</div>'
        +C.art_box(vs_art(A,B,na,nb))+('<div class="chips">'+''.join(chip(*c) for c in chips)+'</div>' if chips else '')
        +f'<div class="swipe"><span>옆으로 넘겨 보세요 →</span><span class="go"><img src="{C.LOGO}" alt="">카쌉에서 확인</span></div>')
def cover_rank(A,big,unit,hook,sub,chips):
    s=800/A['L']; g=int(A['H']*s)+30
    o=car(100,g,A['L'],A['H'],A['wb'],A,'#1b2a52',s,.95,fill='#1b2a52',stroke='#ffd84d',sw=7,wincol='#0b1226',winop=.3)+t(520,g-A['H']*s*.28,230,'?','#ffd84d','middle',900)
    o+=f'<line x1="20" x2="980" y1="{g}" y2="{g}" stroke="#6b7aa3" stroke-width="3"/>'
    art=svg(g+10,o)
    bigh=f'<div style="font-size:20cqw;line-height:.95;font-weight:900;color:#ffd84d;letter-spacing:-.05em;margin-top:2cqw">{big}<small style="font-size:8cqw;color:#fff;letter-spacing:0;margin-left:2cqw">{unit}</small></div>'
    return C.slide('v2',f'<div class="top"><b>CARSSAP</b><span>숫자로 보는 자동차</span></div><div class="hk">{hook}</div><div class="sb">{sub}</div>'+bigh
        +C.art_box(art)
        +f'<div class="swipe"><span>옆으로 넘겨 보세요 →</span><span class="go"><img src="{C.LOGO}" alt="">카쌉에서 확인</span></div>')

def photo2(photo,label,kick,hd,sub,foot,cta=True):
    go=f'<span class="go"><img src="{C.LOGO}" alt="">카쌉에서 확인</span>' if cta else ''
    return (f'<div class="c2" style="background-image:url(\'{C.b64jpg(photo)}\')"><div class="sh"></div><div class="in">'
            f'<div class="mast"><b>CARSSAP</b><span>{label}</span></div><div class="kick">{kick}</div><div class="hd">{hd}</div>'
            f'<div class="sub">{sub}</div><div class="ft"><span>{foot}</span>{go}</div></div></div>')

# ---- 안쪽 카드용 어두운 그림 ----
BL,OR='#8ec0ff','#ffb48f'
def _g(g,w=1000): return f'<line x1="30" x2="{w-30}" y1="{g}" y2="{g}" stroke="#6b7aa3" stroke-width="3"/>'
def stack_d(A,B,na,nb,x0=60):
    s=700/max(A['L'],B['L']); h=max(A['H'],B['H'])*s; g1=int(h)+90; g2=g1+int(h)+110
    lo,hi=sorted([A['L'],B['L']])
    o=''
    if hi>lo: o+=f'<rect x="{x0+lo*s:.1f}" y="{g1-A["H"]*s-30:.1f}" width="{(hi-lo)*s:.1f}" height="{g2-g1+A["H"]*s+30:.1f}" fill="#ffd84d" fill-opacity=".9"/>'
    o+=car(x0,g1,A['L'],A['H'],A['wb'],A,'#2f7be0',s,.45,fill='#2f7be0',stroke=BL,sw=6,wincol='#0b1226',winop=.3)
    o+=car(x0,g2,B['L'],B['H'],B['wb'],B,'#ff7a3d',s,.45,fill='#ff7a3d',stroke=OR,sw=6,wincol='#0b1226',winop=.3)
    o+=_g(g1)+_g(g2)
    for L in (A['L'],B['L']): o+=f'<line x1="{x0+L*s:.1f}" x2="{x0+L*s:.1f}" y1="{g1-A["H"]*s-40:.1f}" y2="{g2+10}" stroke="#fff" stroke-width="3" stroke-dasharray="12 8"/>'
    o+=t(x0,g1-A['H']*s-48,60,na,BL)+t(x0,g2-B['H']*s-18,60,nb,OR)
    return svg(g2+30,o)
def roofs_d(A,B,na,nb):
    s=860/max(A['L'],B['L']); g=430
    o=car(70,g,A['L'],A['H'],A['wb'],A,'#2f7be0',s,.4,fill='#2f7be0',stroke=BL,sw=6,wincol='#0b1226',winop=.3)+car(70,g,B['L'],B['H'],B['wb'],B,'#ff7a3d',s,.25,fill='#ff7a3d',stroke=OR,sw=6,wincol='#0b1226',winop=.3)
    for c,H in ((BL,A['H']),(OR,B['H'])):
        y=g-H*s; o+=f'<line x1="40" x2="960" y1="{y:.1f}" y2="{y:.1f}" stroke="{c}" stroke-width="5" stroke-dasharray="16 10"/>'
    o+=_g(g)+f'<circle cx="80" cy="{g+70}" r="14" fill="{BL}"/>'+t(106,g+86,48,f'{na} {A["H"]:,}',BL)+f'<circle cx="540" cy="{g+70}" r="14" fill="{OR}"/>'+t(566,g+86,48,f'{nb} {B["H"]:,}',OR)
    return svg(540,o)
def bars_d(ha,hb,ta,tb,na,nb,ca=BL,cb=OR):
    base,top_=520,120; sc=(base-top_-110)/max(ha,hb)
    o=f'<line x1="60" x2="940" y1="{base}" y2="{base}" stroke="#6b7aa3" stroke-width="4"/>'
    for x,hv,c,tx,nm in ((160,ha,ca,ta,na),(560,hb,cb,tb,nb)):
        h=hv*sc; o+=f'<rect x="{x}" y="{base-h:.1f}" width="280" height="{h:.1f}" rx="16" fill="{c}"/>'+t(x+140,base-h-22,84,tx,c,'middle')+t(x+140,base+66,58,nm,'#e8eefc','middle')
    return svg(640,o)
def rows_d(rows,D):
    o=''
    for i,(rk,nm,v,cid) in enumerate(rows):
        c=D(cid); y=i*170+10
        o+=f'<circle cx="64" cy="{y+80}" r="36" fill="#ffd84d"/>'+t(64,y+96,42,rk,'#0b1226','middle')
        o+=car(105,y+135,c['L'],c['H'],c['wb'],c,'#2f7be0',.058,.5,fill='#2f7be0',stroke=BL,sw=3,wincol='#0b1226',winop=.3)
        o+=t(395,y+98,58,nm,'#fff')+t(975,y+102,84,v,'#ffd84d','end')
    return svg(len(rows)*170+10,o)
def inner(pg,body,cta=False):
    return C.slide('v2',f'<div class="top"><b>CARSSAP</b><span class="pg">{pg}/5</span></div>'+body+('<div class="cta">프로필 링크 · 카쌉에서 확인</div>' if cta else ''))
def steps2(photo,pg,kick,hd,steps,note='차종마다 달라요. 사용설명서 확인'):
    st=''.join(f'<div class="st"><i>{i+1}</i><span>{s}</span></div>' for i,s in enumerate(steps))
    return (f'<div class="c2" style="background-image:url(\'{C.b64jpg(photo)}\')"><div class="sh shd"></div><div class="in">'
            f'<div class="mast"><b>CARSSAP</b><span>{pg}/5</span></div><div class="kick">{kick}</div><div class="hd s">{hd}</div>'
            f'<div class="panel2">{st}</div><div class="ft" style="margin-top:auto"><span>{note}</span></div></div></div>')

# ---- TIP 카드 ----
def tip_card(pg,title,body_svg,lines,note=''):
    ls=''.join(f'<div class="sm" style="margin-top:2.2cqw">{x}</div>' for x in lines)
    return C.slide('v2',f'<div class="top"><b>CARSSAP</b><span class="pg">{pg}/6</span></div>'
      f'<div style="display:inline-block;background:#ffd84d;color:#0b1226;font-weight:900;font-size:5cqw;padding:.8cqw 3.2cqw;border-radius:6cqw;margin-top:2cqw;align-self:flex-start">TIP</div>'
      f'<div class="mid" style="margin-top:2.5cqw">{title}</div>'+(C.art_box(body_svg) if body_svg else '')+ls)
def wb_d(A,B,na,nb,x0=60):
    s=860/max(A['L'],B['L']); g=int(max(A['H'],B['H'])*s)+30
    o=car(x0,g,A['L'],A['H'],A['wb'],A,'#2f7be0',s,.4,fill='#2f7be0',stroke=BL,sw=6,wincol='#0b1226',winop=.3)+car(x0,g,B['L'],B['H'],B['wb'],B,'#ff7a3d',s,.3,fill='#ff7a3d',stroke=OR,sw=6,wincol='#0b1226',winop=.3)+_g(g)
    for c,col,dy in ((A,BL,48),(B,OR,92)):
        w=_O[c['id']]; xf=x0+c['L']*s*w['wf']; xr=x0+c['L']*s*w['wr']; y=g+dy
        o+=f'<line x1="{xf:.1f}" x2="{xr:.1f}" y1="{y}" y2="{y}" stroke="{col}" stroke-width="8"/>'
        for x in (xf,xr): o+=f'<line x1="{x:.1f}" x2="{x:.1f}" y1="{g+8}" y2="{y}" stroke="{col}" stroke-width="3" stroke-dasharray="6 6"/>'
    o+=t(60,g+170,54,f'{na} {A["wb"]:,}mm',BL)+t(940,g+170,54,f'{nb} {B["wb"]:,}mm',OR,'end')
    return svg(g+185,o)
def park_d(A,B,na,nb,limit=1550):
    s=820/max(A['L'],B['L'])/1.0; g=int(1700*s)+60
    o=car(60,g,A['L'],A['H'],A['wb'],A,'#2f7be0',s,.4,fill='#2f7be0',stroke=BL,sw=6,wincol='#0b1226',winop=.3)+car(60,g,B['L'],B['H'],B['wb'],B,'#ff7a3d',s,.2,fill='#ff7a3d',stroke=OR,sw=6,wincol='#0b1226',winop=.3)+_g(g)
    y=g-limit*s
    o+=f'<line x1="30" x2="970" y1="{y:.1f}" y2="{y:.1f}" stroke="#ff5a4d" stroke-width="7" stroke-dasharray="18 10"/>'+t(970,y-14,52,f'기계식 주차 높이 제한 예 {limit:,}mm','#ff8a7d','end')
    o+=t(60,g+75,54,f'{na} {A["H"]:,}',BL)+t(940,g+75,54,f'{nb} {B["H"]:,}',OR,'end')
    return svg(g+110,o)

def city_d():
    o='<rect x="40" y="30" width="430" height="420" rx="28" fill="#ffd84d"/><rect x="530" y="30" width="430" height="420" rx="28" fill="none" stroke="#6b7aa3" stroke-width="6"/>'
    o+=t(255,150,64,'시내·정체','#0b1226','middle')+t(255,260,84,'유리해요','#0b1226','middle')+t(255,380,120,'✓','#0b1226','middle')
    o+=t(745,150,64,'고속 장거리','#e8eefc','middle')+t(745,260,84,'차이 줄어요','#e8eefc','middle')
    return svg(480,o)

def wheels_d(A,B,na,nb,x0=60):
    s=860/max(A['L'],B['L']); g=int(max(A['H'],B['H'])*s)+30
    o=car(x0,g,A['L'],A['H'],A['wb'],A,'#2f7be0',s,.4,fill='#2f7be0',stroke=BL,sw=6,wincol='#0b1226',winop=.3)+car(x0,g,B['L'],B['H'],B['wb'],B,'#ff7a3d',s,.3,fill='#ff7a3d',stroke=OR,sw=6,wincol='#0b1226',winop=.3)+_g(g)
    for k in ('wf','wr'):
        xa=x0+A['L']*s*_O[A['id']][k]; xb=x0+B['L']*s*_O[B['id']][k]
        lo,hi=sorted([xa,xb]); o+=f'<rect x="{lo:.1f}" y="{g-A["H"]*s*.55:.1f}" width="{max(hi-lo,6):.1f}" height="{A["H"]*s*.55+60:.1f}" fill="#ffd84d" fill-opacity=".9"/>'
    o+=t(60,g+120,54,na,BL)+t(940,g+120,54,nb,OR,'end')
    return svg(g+150,o)
