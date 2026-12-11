import sys,json,os,re
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from art import *
import cards as C, cards2 as V
H=os.path.dirname(os.path.abspath(__file__))
OUT=sys.argv[1]
cars={c['id']:c for c in json.load(open(os.path.join(H,'cars_min.json')))}
V._O=json.load(open(os.path.join(H,'outlines.json')))
def D(i):
    c=dict(cars[i]);c['L']=c['length'];c['H']=c['height'];c['wb']=c['wheelbase'];return c
A_=C.art_box; I=V.inner
def opts(rows):
    o=''.join(f'<div style="border:2px solid rgba(255,255,255,.28);border-radius:3cqw;padding:3cqw 4cqw;margin-top:2.6cqw;font-size:5.6cqw;font-weight:700;background:rgba(255,255,255,.06)"><span style="color:#ffd84d;font-weight:900;margin-right:2.4cqw">{i+1}</span>{r}</div>' for i,r in enumerate(rows))
    return o
def q(pg,kick,sentence,rows,note):
    return I(pg,f'<div style="display:inline-block;background:#ffd84d;color:#0b1226;font-weight:900;font-size:4.6cqw;padding:.8cqw 3.2cqw;border-radius:6cqw;margin-top:2cqw;align-self:flex-start">{kick}</div>'
       f'<div class="mid" style="margin-top:3cqw">{sentence}</div>'+opts(rows)+f'<div class="sm" style="margin-top:3cqw">{note}</div>')
def closer(qq,art,big,sub):
    return C.slide('v2','<div class="top"><b>CARSSAP</b><span class="pg">7/7</span></div>'
      f'<div class="mid" style="margin-top:3cqw">{qq}</div>'+A_(art)
      +f'<div class="mid" style="margin-top:1cqw;font-size:10cqw;color:#ffd84d;text-align:center">{big}</div><div class="sm" style="text-align:center">{sub}</div>'
      +'<div class="cta" style="margin-top:3cqw">프로필 링크에서 카쌉 열기 →</div>')
def trio(ids,names):
    cs=[D(i) for i in ids]; s=800/sum(c['L'] for c in cs)
    s=min(s,0.24); x=40; g=int(max(c['H'] for c in cs)*s)+30
    o='';cols=['#2f7be0','#ff7a3d','#ffd84d'];strk=[V.BL,V.OR,'#ffe98a']
    for c,col,sk,nm in zip(cs,cols,strk,names):
        o+=V.car(x,g,c['L'],c['H'],c['wb'],c,col,s,.4,fill=col,stroke=sk,sw=5,wincol='#0b1226',winop=.3)+t(x+c['L']*s/2,g+70,44,nm,sk,'middle')
        x+=c['L']*s+50
    o+=V._g(g)
    return svg(g+100,o)
def overlay(ids,names):
    cs=[D(i) for i in ids]; s=860/max(c['L'] for c in cs); g=int(max(c['H'] for c in cs)*s)+30
    cols=['#2f7be0','#ff7a3d','#ffd84d'];strk=[V.BL,V.OR,'#ffe98a'];o=''
    for c,col,sk in zip(cs,cols,strk):
        o+=V.car(60,g,c['L'],c['H'],c['wb'],c,col,s,.3,fill=col,stroke=sk,sw=6,wincol='#0b1226',winop=.2)
    o+=V._g(g)
    for k,(nm,sk) in enumerate(zip(names,strk)):
        x=60+k*300; o+=f'<circle cx="{x+14}" cy="{g+52}" r="14" fill="{sk}"/>'+t(x+40,g+66,44,nm,sk)
    return svg(g+90,o)
cov=V.cover_rank(D('hyundai-avante'),'7','칸','빈칸 7개만<br><em>채워 보세요</em>','내 차 후보 3대가 나와요',[]).replace('숫자로 보는 자동차','내 차 찾기 퀴즈')
c2=q(2,'빈칸 1 · 평일 아침','평일 아침,<br>내 차는 ____',['매일 출퇴근하며 달려요','아이 등하원에 써요','평일엔 거의 주차장에 있어요'],'이런 식으로 7칸을 채워요')
c3=q(3,'빈칸 2 · 주차','내 주차칸은 ____',['아슬아슬 좁아요','보통이에요','넉넉해요'],'주차칸 크기가 후보를 줄여 줘요')
c4=q(4,'빈칸 3 · 디자인','주차장에서<br>내 차는 ____',['둥글고 귀여워서 멀리서도 찾아요','듬직하고 단단해 보여요','낮고 날렵해서 한 번 더 돌아봐요'],'디자인도 큰 기준이에요')
A,B=D('hyundai-avante'),D('kia-seltos')
c5=V.tip_card(0,'같은 급이어도<br>길이는 <span class="y">달라요</span>',V.stack_d(A,B,'아반떼','셀토스'),['아반떼가 셀토스보다 길이가 33.5cm 더 길어요','숫자로 보기 전에 겹쳐 보면 감이 와요'])
c6=I(6,'<div class="mid" style="margin-top:3cqw">결과는 3대를<br><span class="y">한 번에 겹쳐</span> 보여줘요</div>'+A_(overlay(['hyundai-casper','kia-ray','kia-morning'],['캐스퍼','레이','모닝']))
   +'<div class="sm">후보 3대를 같은 바닥선 위에 겹친 실루엣이에요</div><div class="sm" style="margin-top:2cqw">예시 화면이에요. 내 답에 따라 달라져요</div>')
c7=closer('내 답으로 나온<br>후보 3대는 <span class="y">어떤 차?</span>',trio(['hyundai-avante','kia-seltos','hyundai-palisade'],['?','?','?']),'빈칸 7개','1분이면 끝나요')
cards=[c2,c3,c4,c5,c6,c7]
cards=[re.sub(r'>(\d)/[567]<',lambda m,i=i:f'>{i+2}/7<',c) for i,c in enumerate(cards)]
C.render([cov]+cards,OUT)
print('ok')
