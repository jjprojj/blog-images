import io, base64, sys, json
import cv2, numpy as np
from PIL import Image
sys.path.insert(0,'/home/claude/bi/carssap/_src')
import cards as C
from playwright.sync_api import sync_playwright
d=cv2.imread('d.png'); m=np.zeros(d.shape[:2],np.uint8); cv2.ellipse(m,(188,684),(20,11),0,0,360,255,-1); cv2.imwrite('d2.png',cv2.inpaint(d,m,6,cv2.INPAINT_TELEA))
BOX={'c':[(36,36,492,492),(531,36,987,492),(36,531,492,987)],'d2':[(36,36,492,492),(531,36,987,492),(36,531,492,987)],'w':[(23,23,479,479),(528,23,984,479),(23,528,479,984)]}
def uri(k,i):
    b=io.BytesIO(); Image.open(k+'.png').convert('RGB').crop(BOX[k][i]).resize((492,492),Image.LANCZOS).save(b,'JPEG',quality=95); return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
def cell(k,i,n,head,sub,ac,fg,over=''):
    return (f'<div style="background:#fff;border-radius:34px;overflow:hidden;box-shadow:0 14px 34px rgba(0,0,0,.14);position:relative">'
      f'<div style="position:relative;width:492px;height:492px"><img src="{uri(k,i)}" style="width:492px;height:492px;display:block">{over}'
      f'<div style="position:absolute;left:18px;top:18px;width:84px;height:84px;border-radius:50%;background:{ac};color:#fff;font-size:52px;font-weight:900;display:grid;place-items:center;border:5px solid #fff">{n}</div></div>'
      f'<div style="height:146px;display:flex;flex-direction:column;align-items:center;justify-content:center;color:#17140f;text-align:center"><div style="font-size:47px;font-weight:900;letter-spacing:-2px;line-height:1.1">{head}</div><div style="font-size:30px;font-weight:700;color:{ac};margin-top:8px">{sub}</div></div></div>')
def title(bg,fg,ac,pill,head,foot):
    return (f'<div style="height:638px;box-sizing:border-box;display:flex;flex-direction:column;padding:18px 8px 6px 14px">'
      f'<div style="font-weight:900;font-size:28px;letter-spacing:7px">CARSSAP</div>'
      f'<div style="align-self:flex-start;margin-top:54px;background:{ac};color:#fff;border-radius:99px;padding:13px 30px;font-size:36px;font-weight:900">{pill}</div>'
      f'<div style="font-size:82px;font-weight:900;line-height:1.18;letter-spacing:-4px;margin-top:34px">{head}</div>'
      f'<div style="margin-top:auto;font-size:25px;font-weight:700;opacity:.7;line-height:1.5">{foot}</div></div>')
def page(bg,fg,cells):
    return f'<meta charset="utf-8"><body style="margin:0"><div style="width:1080px;height:1350px;box-sizing:border-box;padding:28px 36px;background:{bg};color:{fg};font-family:\'Noto Sans CJK KR\',sans-serif;word-break:keep-all;display:grid;grid-template-columns:492px 492px;grid-template-rows:638px 638px;gap:18px 24px">{"".join(cells)}</div>'
def span(c,t): return f'<span style="color:{c}">{t}</span>'
# coolant: 최대·최소선 표시
lines=('<svg width="492" height="492" style="position:absolute;left:0;top:0"><g stroke="#ffd84d" stroke-width="8" stroke-dasharray="20 12"><path d="M40,178 H440"/><path d="M40,300 H440"/></g>'
 '<g font-family="Noto Sans CJK KR" font-weight="900" font-size="36" fill="#17140f"><rect x="366" y="132" width="108" height="46" rx="10" fill="#ffd84d"/><text x="420" y="167" text-anchor="middle">MAX</text><rect x="366" y="300" width="108" height="46" rx="10" fill="#ffd84d"/><text x="420" y="335" text-anchor="middle">MIN</text></g></svg>')
badge=lambda t,ac: f'<div style="position:absolute;right:20px;bottom:20px;background:{ac};color:#fff;border-radius:20px;padding:6px 26px;font-size:64px;font-weight:900;border:5px solid #fff">{t}</div>'
O='#c2410c'; N='#b83a0a'; B='#1d4ed8'
cards={
 22:page('#f3ead9','#17140f',[title('','',O,'저장해 두세요',f'냉각수<br>{span(O,"딱 3가지")}','현대·기아 오너스 매뉴얼 안내<br>차종마다 달라요'),
   cell('c',0,1,'두 선 사이면 OK','엔진이 식었을 때 확인',O,'',lines),cell('c',1,2,'뜨거우면 열지 않기','다 식은 뒤 천천히',O,''),cell('c',2,3,'수돗물·증류수','부동액과 섞을 때',O,'')]),
 25:page('#ffd9bf','#231208',[title('','',N,'꼭 보내 주세요',f'어제<br>{span(N,"한잔한")}<br>그분께','도로교통법 기준<br>2026년 12월 확인'),
   cell('d2',0,1,'자고 나도 남아요','수치가 남으면 음주운전',N,''),cell('d2',1,2,'0.03%부터','음주운전이에요',N,'',badge('0.03%',N)),cell('d2',2,3,'택시·대중교통','차 키는 두고 가기',N,'')]),
 26:page('#f3ead9','#17140f',[title('','',B,'저장해 두세요',f'겨울<br>워셔액<br>{span(B,"딱 3가지")}','현대·기아 오너스 매뉴얼 안내<br>차종마다 달라요'),
   cell('w',0,1,'겨울용 넣기','라벨의 어는 온도 확인',B,''),cell('w',1,2,'유리부터 데우기','아주 추운 날엔',B,''),cell('w',2,3,'부동액은 금지','냉각수도 안 돼요',B,'')])}
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1350})
    for n,h in cards.items():
        pg.set_content(h); pg.wait_for_timeout(500)
        Image.open(io.BytesIO(pg.screenshot())).convert('RGB').save(f'/home/claude/bi/carssap/{n}/07.jpg',quality=90)
    b.close()
sh=Image.new('RGB',(1970,810),'#777')
for i,n in enumerate(cards): sh.paste(Image.open(f'/home/claude/bi/carssap/{n}/07.jpg').resize((648,810)),(i*661,0))
sh.save('out.jpg',quality=90)
