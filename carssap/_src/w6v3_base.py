import sys, json, io, base64, os
SRC='/home/claude/bi/carssap/_src'; sys.path.insert(0,SRC)
from art import car, svg, t
import cards as C
from PIL import Image
from playwright.sync_api import sync_playwright
CARS={c['id']:c for c in json.load(open(SRC+'/cars_snapshot.json'))['cars']}
# 글마다 테마 하나를 7장에 끝까지: bg, fg, 강조, 패널, 흐린 글자
TH={22:('#f3ead9','#17140f','#b83a0a','#ffffff','#6d6455'),
    23:('#101b36','#ffffff','#ffd84d','#1b2a4e','#aab6d3'),
    24:('#f2f5fb','#111827','#1d4ed8','#ffffff','#5b6478'),
    25:('#ffdfca','#231208','#b83a0a','#ffffff','#75543f'),
    26:('#e4eefb','#0f1d36','#1d4ed8','#ffffff','#54627d')}
CAT={22:'차 실용 정보',23:'크기 겹쳐 보기',24:'숫자로 보는 자동차',25:'교통규칙',26:'차 실용 정보'}
def card(n,kick,title,body,note='',src='',size=80):
    bg,fg,ac,pn,mu=TH[n]
    k=f'<div style="display:inline-block;background:{ac};color:{bg};border-radius:99px;padding:8px 28px;font-size:32px;font-weight:900">{kick}</div>' if kick else ''
    foot=(f'<div style="font-size:40px;font-weight:700;line-height:1.4">{note}</div>' if note else '')+(f'<div style="font-size:26px;font-weight:500;color:{mu};margin-top:10px">{src}</div>' if src else '')
    return (f'<meta charset="utf-8"><body style="margin:0"><div id="c" style="width:1080px;height:1350px;position:relative;overflow:hidden;background:{bg};color:{fg};font-family:\'Noto Sans CJK KR\',sans-serif;word-break:keep-all">'
      f'<div style="position:absolute;left:72px;right:72px;top:56px;display:flex;justify-content:space-between;font-size:30px;font-weight:900;letter-spacing:5px;border-bottom:4px solid {fg};padding-bottom:18px"><span>CARSSAP</span><span style="letter-spacing:2px">{CAT[n]}</span></div>'
      f'<div style="position:absolute;left:72px;right:72px;top:142px">{k}<div style="font-size:{size}px;font-weight:900;line-height:1.2;letter-spacing:-3px;margin-top:14px">{title}</div></div>'
      f'<div style="position:absolute;left:72px;top:452px;width:936px;height:690px">{body}</div>'
      f'<div style="position:absolute;left:72px;right:72px;bottom:44px">{foot}</div></div>')
def em(n,s): return f'<span style="color:{TH[n][2]}">{s}</span>'
def panel(n,inner,pad=0,h=690):
    return f'<div style="width:936px;height:{h}px;box-sizing:border-box;padding:{pad}px;border-radius:36px;overflow:hidden;background:{TH[n][3]};box-shadow:0 12px 34px rgba(0,0,0,.10);display:flex;flex-direction:column;justify-content:center">{inner}</div>'
def photo(path,pos='center',box=None,extra='',h=690):
    im=Image.open(path).convert('RGB')
    if box: im=im.crop(box)
    b=io.BytesIO(); im.save(b,'JPEG',quality=93)
    return f'<div style="position:relative;width:936px;height:{h}px;border-radius:36px;overflow:hidden"><img src="data:image/jpeg;base64,{base64.b64encode(b.getvalue()).decode()}" style="width:100%;height:100%;object-fit:cover;object-position:{pos}">{extra}</div>'
def side(i,x,g,s,col,stroke,fo=.45):
    c=CARS[i]; return car(x,g,c['length'],c['height'],c['wheelbase'],c,col,s,fo,fill=col,stroke=stroke,sw=7,wincol='#fff',winop=.45)
def render(jobs):
    with sync_playwright() as p:
        b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1350})
        for (n,i),h in jobs.items():
            pg.set_content(h); pg.wait_for_timeout(350)
            Image.open(io.BytesIO(pg.screenshot())).convert('RGB').save(f'/home/claude/bi/carssap/{n}/{i:02d}.jpg',quality=90)
        b.close()
def sheet(ns,out):
    sh=Image.new('RGB',(272*7,340*len(ns)),'#d33')
    for r,n in enumerate(ns):
        for i in range(7): sh.paste(Image.open(f'/home/claude/bi/carssap/{n}/{i+1:02d}.jpg').resize((270,338)),(i*272,r*340))
    sh.save(out,quality=90)
