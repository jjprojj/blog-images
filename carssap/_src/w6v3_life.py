from w6v3_base import *
from PIL import ImageEnhance
import cv2, numpy as np
G='/home/claude/gen/'; P='/home/claude/bi/carssap/photos/'
Q={'TL':(36,36,492,492),'TR':(531,36,987,492),'BL':(36,531,492,987)}
W={'TL':(23,23,479,479),'TR':(528,23,984,479),'BL':(23,528,479,984)}
# 송풍구의 주황 줄기가 불꽃처럼 보여 색을 뺀다
im=cv2.imread(G+'w.png'); roi=im[23+200:479,528:984]; hsv=cv2.cvtColor(roi,cv2.COLOR_BGR2HSV).astype(np.int16)
m=((hsv[...,0]<32)&(hsv[...,1]>60)&(hsv[...,2]>90)).astype(np.float32); m=cv2.GaussianBlur(m,(0,0),3)
hsv[...,1]=(hsv[...,1]*(1-.88*m)).astype(np.int16)
im[23+200:479,528:984]=cv2.cvtColor(hsv.clip(0,255).astype(np.uint8),cv2.COLOR_HSV2BGR); cv2.imwrite(G+'w2.png',im)
def up(src,key,table):
    a=Image.open(G+src).convert('RGB').crop(table[key]).resize((936,936),Image.LANCZOS)
    from PIL import ImageFilter
    a=a.filter(ImageFilter.UnsharpMask(radius=2,percent=70,threshold=2))
    p=f'/home/claude/v3/_{src[:-4]}{key}.jpg'; a.save(p,quality=95); return p
def pill(txt,col,pos='right:28px;bottom:28px',sz=56): return f'<div style="position:absolute;{pos};background:{col};color:#fff;border:6px solid #fff;border-radius:26px;padding:6px 30px;font-size:{sz}px;font-weight:900">{txt}</div>'
OK,NO='#15803d','#c2410c'
def lst(n,items):
    bg,fg,ac,pn,mu=TH[n]
    return '<div style="display:flex;flex-direction:column;gap:27px">'+''.join(
      f'<div style="height:212px;box-sizing:border-box;border-radius:36px;background:{pn};box-shadow:0 12px 30px rgba(0,0,0,.10);display:flex;align-items:center;gap:36px;padding:0 40px"><div style="width:100px;height:100px;flex:none;border-radius:50%;background:{ac};color:#fff;display:grid;place-items:center;font-size:56px;font-weight:900">{k+1}</div><div style="font-size:54px;font-weight:900;line-height:1.32;color:#17140f">{s}</div></div>' for k,s in enumerate(items))+'</div>'
J={}
MARK='<svg width="936" height="690" style="position:absolute;left:0;top:0"><g stroke="#ffd84d" stroke-width="12" stroke-dasharray="30 18"><path d="M70,{a} H830"/><path d="M70,{b} H830"/></g><g font-family="Noto Sans CJK KR" font-weight="900" font-size="56" fill="#17140f"><rect x="720" y="{a1}" width="180" height="76" rx="16" fill="#ffd84d"/><text x="810" y="{a2}" text-anchor="middle">MAX</text><rect x="720" y="{b1}" width="180" height="76" rx="16" fill="#ffd84d"/><text x="810" y="{b2}" text-anchor="middle">MIN</text></g></svg>'
def mark(a,b): return MARK.format(a=a,b=b,a1=a-84,a2=a-28,b1=b+10,b2=b+66)
# ===== 22 냉각수
n=22
J[n,1]=card(n,'냉각수(부동액)',f'냉각수,<br>{em(n,"언제 어떻게")} 확인할까?',photo(up('c.png','TL',Q)),'보닛을 열면 보이는 그 통이에요','옆으로 넘겨 보세요 →',76)
# 456px 그림에서 액면은 위에서 58% 지점: 936x690 창(가운데 자르기)에서 약 420px
J[n,2]=card(n,'1단계 · 눈금',f'선 두 개<br>{em(n,"사이")}면 돼요',photo(up('c.png','TL',Q),extra=mark(330,560)),'엔진이 차가울 때 확인해요','차에 따라 F와 L로 적혀 있어요 · 현대·기아 오너스 매뉴얼 안내')
J[n,3]=card(n,'2단계 · 조심',f'뜨거울 때는<br>{em(n,"뚜껑 열지 않기")}',photo(up('c.png','TR',Q),extra=pill('✕ 열면 위험',NO)),'다 식은 뒤 두꺼운 헝겊으로 감싸 천천히','현대·기아 오너스 매뉴얼 안내')
J[n,4]=card(n,'3단계 · 부족하면',f'섞는 {em(n,"물")}도<br>가려야 해요',photo(up('c.png','BL',Q),extra=pill('✓ 수돗물·증류수',OK,'left:28px;top:28px',48)+pill('✕ 지하수·짠물',NO,'right:28px;bottom:28px',48)),'비율은 내 차 매뉴얼에 맞춰요','현대·기아 오너스 매뉴얼 안내 · 차종마다 달라요')
J[n,5]=card(n,'꼭 알아 두세요',f'냉각수가 없으면<br>{em(n,"달리지 마세요")}',photo(P+'046.jpg'),'워터펌프 고장이나 엔진 손상의 원인이 될 수 있어요','기아 오너스 매뉴얼 안내 · 2026년 12월 확인')
J[n,6]=card(n,'TIP · 정비소에서',f'이렇게<br>{em(n,"물어보세요")}',lst(n,['"지금 어는점이<br>몇 도예요?"','"보충이면 돼요,<br>교체해야 해요?"','"제 차 교체 주기는<br>언제예요?"']),'차종마다 달라요. 사용설명서 확인')
# ===== 25 숙취운전
n=25
J[n,1]=card(n,'숙취운전',f'어제 마셨는데<br>{em(n,"아침 운전")} 괜찮을까?',photo(up('d2.png','TL',Q),'center'),'연말 다음 날, 꼭 알아 두세요','옆으로 넘겨 보세요 →',76)
scale=('<svg viewBox="0 0 936 690" width="936" height="690" font-family="Noto Sans CJK KR" font-weight="900" text-anchor="middle">'
 '<text x="468" y="100" font-size="44" fill="#75543f">혈중알코올농도</text>'
 '<rect x="40" y="260" width="270" height="180" rx="20" fill="#e5e7eb"/><rect x="320" y="260" width="286" height="180" rx="20" fill="#f59e0b"/><rect x="616" y="260" width="280" height="180" rx="20" fill="#c2410c"/>'
 '<text x="175" y="368" font-size="52" fill="#374151">0.03 미만</text><text x="463" y="372" font-size="60" fill="#231208">면허 정지</text><text x="756" y="372" font-size="60" fill="#fff">면허 취소</text>'
 '<text x="315" y="215" font-size="72" fill="#b83a0a">0.03%</text><text x="611" y="215" font-size="72" fill="#b83a0a">0.08%</text><path d="M315,235 V465 M611,235 V465" stroke="#231208" stroke-width="8"/>'
 '<text x="463" y="540" font-size="46" fill="#231208">벌점 100점</text><text x="468" y="640" font-size="28" font-weight="700" fill="#75543f">칸 너비는 실제 비율이 아니에요</text></svg>')
J[n,2]=card(n,'1단계 · 기준',f'{em(n,"0.03%")}부터<br>음주운전이에요',panel(n,scale),'전날 마신 술이 남아 있어도 같아요','도로교통법 기준 · 2026년 12월 확인')
def trow(a,b,c,col): return f'<div style="display:flex;flex-direction:column;justify-content:center;height:196px;border-radius:28px;border:5px solid {col};margin:0 36px;padding:0 32px;box-sizing:border-box"><div style="font-size:42px;font-weight:900;color:{col}">{a}</div><div style="display:flex;justify-content:space-between;align-items:baseline;color:#231208;font-weight:900"><span style="font-size:62px">징역 {b}</span><span style="font-size:36px">벌금 {c}</span></div></div>'
J[n,3]=card(n,'2단계 · 처벌',f'수치에 따라<br>{em(n,"벌칙")}이 달라요',panel(n,'<div style="display:flex;flex-direction:column;gap:22px">'+trow('0.03~0.08% 미만','1년 이하','500만 원 이하','#b45309')+trow('0.08~0.2% 미만','1~2년','500만~1천만','#c2410c')+trow('0.2% 이상','2~5년','1천만~2천만','#991b1b')+'</div>'),'수치가 높을수록 무거워져요','도로교통법 제148조의2 · 2026년 12월 확인')
J[n,4]=card(n,'3단계 · 측정',f'측정을 {em(n,"거부해도")}<br>처벌돼요',photo(up('d2.png','TR',Q),extra=pill('거부 = 1~5년 징역',NO,'left:28px;bottom:28px',52)),'또는 500만~2천만 원 벌금','도로교통법 제148조의2 · 2026년 12월 확인')
J[n,5]=card(n,'가장 좋은 방법',f'조금이라도 남았으면<br>{em(n,"운전하지 마세요")}',photo(P+'121.jpg'),'잠을 잤어도 수치가 남아 있으면 음주운전이에요','대중교통이나 택시를 타고, 차 키는 맡겨요',76)
J[n,6]=card(n,'TIP · 마시기 전에',f'미리<br>{em(n,"정해")} 두세요',lst(n,['다음 날 아침 일정을<br>먼저 확인해요','차 없이 갈 길을<br>미리 찾아요','애매하면 운전대를<br>잡지 않아요']),'','2026년 12월 확인')
# ===== 26 워셔액
n=26
J[n,1]=card(n,'겨울 워셔액',f'겨울 워셔액,<br>{em(n,"아무거나")} 넣어도 될까?',photo(P+'114.jpg','center bottom'),'추운 날 앞유리가 뿌옇게 얼 수 있어요','옆으로 넘겨 보세요 →',72)
J[n,2]=card(n,'1단계 · 고르기',f'겨울엔<br>{em(n,"겨울용")}을 넣어요',photo(up('w2.png','TL',W),extra=pill('✓ 겨울용',OK,'left:28px;bottom:28px')),'라벨에서 어는 온도도 확인해요','기아 오너스 매뉴얼 안내 · 2026년 12월 확인')
J[n,3]=card(n,'2단계 · 뿌리기 전',f'아주 추우면<br>{em(n,"유리부터")} 데워요',photo(up('w2.png','TR',W),extra=pill('① 데우고  ② 뿌리기','#1d4ed8','left:28px;top:28px',48)),'주행 중에 얼면 앞이 안 보여 위험해요','현대 오너스 매뉴얼 안내 · 차종마다 달라요')
J[n,4]=card(n,'3단계 · 하지 말 것',f'이건<br>{em(n,"안 돼요")}',photo(up('w2.png','BL',W)),'워셔액 통에 냉각수·부동액 넣지 않기','통이 비었을 때 작동 금지(펌프가 상해요) · 현대 오너스 매뉴얼 안내')
J[n,5]=card(n,'자주 확인해요',f'양이 줄면<br>{em(n,"미리 채우세요")}',photo(P+'031.jpg'),'통 위치와 뚜껑은 사용설명서에서 확인해요','현대 오너스 매뉴얼 안내 · 차종마다 달라요')
J[n,6]=card(n,'TIP · 채우기 전에',f'이 순서로<br>{em(n,"확인")}해요',lst(n,['워셔액 통 위치를<br>설명서에서 찾아요','제품의 겨울용<br>표시를 봐요','채운 뒤 뚜껑을<br>잘 닫아요']),'차종마다 달라요. 사용설명서 확인')
render(J)
# 마지막 장: 같은 테마 바탕으로 다시 그림
s=open('/home/claude/gen/card.py').read()
s=s.replace("{36:1}","").replace("BOX={","BOX={'w2':[(23,23,479,479),(528,23,984,479),(23,528,479,984)],").replace("cell('w',","cell('w2',")
s=s.replace("'<path d=\"M40,178 H440\"/><path d=\"M40,300 H440\"/>","'<path d=\"M40,200 H440\"/><path d=\"M40,335 H440\"/>").replace('<path d="M40,178 H440"/><path d="M40,300 H440"/>','<path d="M40,205 H440"/><path d="M40,335 H440"/>')
s=s.replace('y="132" width="108"','y="159" width="108"').replace('y="167" text-anchor','y="194" text-anchor').replace('y="300" width="108"','y="335" width="108"').replace('y="335" text-anchor','y="370" text-anchor')
s=s.replace("26:page('#f3ead9','#17140f'","26:page('#e4eefb','#0f1d36'").replace("25:page('#ffd9bf'","25:page('#ffdfca'")
open('closer.py','w').write(s)
import subprocess; os.chdir(G); subprocess.run([sys.executable,'/home/claude/v3/closer.py'],check=True)
sheet([22,25,26],'/home/claude/v3/l.jpg')
