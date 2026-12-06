"""RUÉE 캐러셀 10장 만들기 v2 (컨셉별 테마).
사용: python3 ruee_compose2.py spec.json OUT_DIR
spec = {"series":"S027","concept":"daily|street|heritage|active","tag":"표지 위 작은 태그","title":["1줄","2줄"],
  "images":[7장: 1 착용표지, 2~6 플랫레이, 7 디테일],
  "notes":[5개: 2~6장 메모], "labels":[5개: 한눈에 보기 짧은 이름],
  "colors":[["이름","#hex"],... 4~5개 팔레트], "tips":["3줄"],
  "accent":"#hex(active 선택)", "sports":[5개 종목 라벨(active 선택)]}
결과: OUT_DIR/S027/01.jpg ~ 10.jpg (1080x1350)
"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops, ImageStat
spec = json.load(open(sys.argv[1])); out = os.path.join(sys.argv[2], spec['series']); os.makedirs(out, exist_ok=True)
FD = os.environ.get('RUEE_FONTS') or os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts'); NO = '/usr/share/fonts/opentype/noto/'
W, H = 1080, 1350; C = spec['concept']
def cjk(name, s, serif=False): return ImageFont.truetype(NO + ('NotoSerifCJK-' if serif else 'NotoSansCJK-') + name + '.ttc', s, index=1)
def ttf(name, s): return ImageFont.truetype(os.path.join(FD, name), s)
hexrgb = lambda h: tuple(int(h.lstrip('#')[i:i + 2], 16) for i in (0, 2, 4))
THEMES = {
 'daily': dict(name='DAILY', bg='#F7F1E8', ink='#1B1B1F', sub='#7C7168', acc='#D63A2C', line='#DDD2C3', title=lambda s: ttf('GowunBatang-Bold.ttf', s), body=lambda s: cjk('Bold', s)),
 'street': dict(name='STREET', bg='#1B2FC9', ink='#FFFFFF', sub='#C3CBFF', acc='#C6F432', line='#4A5BE0', title=lambda s: ttf('BlackHanSans-Regular.ttf', s), body=lambda s: cjk('Bold', s)),
 'heritage': dict(name='HERITAGE', bg='#1E3354', ink='#F6F1E4', sub='#B7C3D8', acc='#E8C55A', line='#3B5379', title=lambda s: ttf('GowunBatang-Bold.ttf', s), body=lambda s: cjk('Bold', s)),
 'active': dict(name='ACTIVE', bg='#F4F4EF', ink='#101114', sub='#6B6E75', acc=spec.get('accent', '#1F4FFF'), line='#D0D2D6', title=lambda s: cjk('Black', s), body=lambda s: cjk('Bold', s)),
}
T = THEMES[C]; BG, INK, SUB, ACC, LINE = [hexrgb(T[k]) for k in ('bg', 'ink', 'sub', 'acc', 'line')]
on_acc = (14, 14, 14) if C == 'street' else ((30, 51, 84) if C == 'heritage' else (255, 255, 255))
fit = lambda p: Image.open(p).convert('RGB').resize((W, H), Image.LANCZOS)
imgs = [fit(p) for p in spec['images']]
_c = Image.open(spec['images'][0]).convert('RGB'); _w, _h = _c.size
imgs[0] = _c.crop((int(_w * 0.025), int(_h * 0.05), int(_w * 0.975), _h)).resize((W, H), Image.LANCZOS)  # 착용 표지: 턱·입이 보이지 않게 위쪽 5% 잘라냄
TOTAL = 10

def wrap(d, text, font, maxw):
    lines, cur = [], ''
    for ch in text:
        if d.textlength(cur + ch, font=font) > maxw and cur:
            cut = cur.rfind(' ')
            if cut > 0: lines.append(cur[:cut]); cur = cur[cut + 1:] + ch
            else: lines.append(cur); cur = ch
        else: cur += ch
    if cur: lines.append(cur)
    return lines

def shear_text(txt, font, fill, k=0.2):
    d0 = ImageDraw.Draw(Image.new('RGBA', (1, 1))); w = int(d0.textlength(txt, font=font)) + 60; h = int(font.size * 1.5)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); ImageDraw.Draw(im).text((20, 4), txt, font=font, fill=fill)
    return im.transform((w, h), Image.AFFINE, (1, k, -k * h * 0.5, 0, 1, 0), Image.BICUBIC)

def title_draw(im, lines, x, y, size, fill, step=1.2, skew=False):
    d = ImageDraw.Draw(im)
    for ln in lines:
        if skew and C == 'active':
            t = shear_text(ln, T['title'](size), fill + (255,)) if len(fill) == 3 else shear_text(ln, T['title'](size), fill)
            im.paste(t, (x - 20, y), t)
        else: d.text((x, y), ln, font=T['title'](size), fill=fill)
        y += int(size * step)
    return y

CLEAN = os.environ.get('RUEE_CLEAN') == '1'
def _ink(im, box):
    x0, y0, x1, y1 = [int(v) for v in box]; lum = ImageStat.Stat(im.crop((x0, y0, x1, y1)).convert('L')).mean[0]
    return ((255, 255, 255), (0, 0, 0)) if lum < 140 else ((20, 20, 22), (255, 255, 255))
def _soft_text(im, xy, text, font, fill, halo, spacing=10, anchor='la'):
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).text(xy, text, font=font, fill=halo + (150,), anchor=anchor, spacing=spacing)
    lay = lay.filter(ImageFilter.GaussianBlur(7)); im.paste(lay, (0, 0), lay)
    ImageDraw.Draw(im).text(xy, text, font=font, fill=fill, anchor=anchor, spacing=spacing)
def clean_pill(im, n):
    t = f"{n:02d} / {TOTAL}"; f = cjk('Medium', 24); fill, halo = _ink(im, (W - 200, 30, W - 30, 80)); _soft_text(im, (W - 44, 44), t, f, fill, halo, anchor='ra')
def clean_memo(im, text, idx, sport=None):
    f = T['body'](38); lines = text.split(chr(10))[:3]; lab = (sport or f'{idx:02d}') if C == 'active' else f'{idx:02d}'
    bw = int(max(ImageDraw.Draw(im).textlength(l, font=f) for l in lines)) + 20; bh = 40 + 52 * len(lines)
    fill, halo = _ink(im, (44, 44, 44 + bw, 44 + bh)); d = ImageDraw.Draw(im)
    _soft_text(im, (48, 48), lab, cjk('Black', 24), ACC if fill[0] < 100 else fill, halo)
    _soft_text(im, (48, 90), '\n'.join(lines), f, fill, halo, spacing=12); return im
def pill(im, n):  # 하단 중앙: 컨셉 이름 + 장 번호
    if CLEAN: return clean_pill(im, n)
    d = ImageDraw.Draw(im); t = f"{T['name']}  {n:02d}/{TOTAL}"; f = cjk('Bold', 22); w = d.textlength(t, font=f)
    x = (W - w) / 2 - 22; y = H - 62
    if C == 'active':
        d.rectangle([x, y, x + w + 44, y + 40], fill=(16, 17, 20)); d.rectangle([x, y, x + 8, y + 40], fill=ACC); d.text((x + 26, y + 6), t, font=f, fill=(255, 255, 255)); return
    d.rounded_rectangle([x, y, x + w + 44, y + 40], radius=20, fill=ACC if C in ('street', 'active', 'heritage', 'daily') else BG)
    d.text((x + 22, y + 6), t, font=f, fill=on_acc if C in ('street', 'active', 'heritage', 'daily') else ACC)

def busy(im, box):
    sm = im.resize((W // 8, H // 8)).filter(ImageFilter.GaussianBlur(1))
    diff = ImageChops.difference(sm, sm.filter(ImageFilter.MedianFilter(31))).convert('L').point(lambda v: 255 if v > 28 else 0)
    x0, y0, x1, y1 = [v // 8 for v in box]; return ImageStat.Stat(diff.crop((x0, y0, x1, y1))).mean[0] / 255

def memo(im, text, idx, sport=None, force=None):
    d = ImageDraw.Draw(im); f = T['body'](32); maxw = spec.get('note_w', 330); maxw = maxw[idx-1] if isinstance(maxw, list) else maxw; lines = text.split('\n')[:3] if '\n' in text else wrap(d, text, f, maxw)[:3]
    tw = max(d.textlength(l, font=f) for l in lines); bw = int(max(tw, 200) + 60); bh = 70 + 46 * len(lines) + 20; M = 40
    corners = {'tl': (M, M), 'tr': (W - M - bw, M), 'bl': (M, H - M - bh - 40), 'br': (W - M - bw, H - M - bh - 40)}
    x, y = corners[force] if force in corners else min(corners.values(), key=lambda c: busy(im, (c[0], c[1], c[0] + bw, c[1] + bh)))
    card = Image.new('RGBA', (bw + 40, bh + 40), (0, 0, 0, 0)); cd = ImageDraw.Draw(card)
    sh = Image.new('L', card.size, 0); ImageDraw.Draw(sh).rectangle([26, 28, bw + 26, bh + 28], fill=80); card.paste((0, 0, 0, 255), (0, 0), sh.filter(ImageFilter.GaussianBlur(9)))
    if C == 'daily':
        cd.rectangle([20, 20, bw + 20, bh + 20], fill=(252, 250, 245)); cd.rectangle([20, 20, bw + 20, 30], fill=ACC); tc, nc = INK, ACC
    elif C == 'street':
        cd.rectangle([20, 20, bw + 20, bh + 20], fill=(12, 12, 12)); cd.rectangle([20, 20, bw + 20, 30], fill=ACC); tc, nc = ACC, (245, 245, 240)
    elif C == 'heritage':
        cd.rectangle([20, 20, bw + 20, bh + 20], fill=(250, 248, 240)); cd.rectangle([20, 20, bw + 20, 30], fill=ACC); tc, nc = (30, 51, 84), (150, 120, 40)
    else:
        cd.rectangle([20, 20, bw + 20, bh + 20], fill=(250, 250, 246)); cd.rectangle([20, 20, bw + 20, 30], fill=ACC); tc, nc = (16, 17, 20), ACC
    label = (sport or f'{idx:02d}') if C == 'active' else f'{idx:02d}'
    cd.text((50, 40), label, font=cjk('Black', 22), fill=nc)
    yy = 80
    for l in lines: cd.text((50, yy), l, font=f, fill=tc); yy += 46
    rot = {'street': 2.2, 'daily': -1.6, 'heritage': -1.6, 'active': 0}[C]
    if rot: card = card.rotate(rot, resample=Image.BICUBIC, expand=True)
    im.paste(card, (x - 20, y - 20), card); return im

def grad_bottom(base, start=0.52, strength=215, col=(14, 14, 14)):
    g = Image.new('L', (1, H))
    for y in range(H): g.putpixel((0, y), int(strength * max(0, (y - H * start) / (H * (1 - start))) ** 1.15))
    return Image.composite(Image.new('RGB', (W, H), col), base, g.resize((W, H)))

def cover():
    base = imgs[0].copy(); tag = spec['tag']; lines = spec['title'][:2]
    if C == 'daily':
        im = grad_bottom(base, 0.5, 215, (20, 20, 24)); d = ImageDraw.Draw(im)
        st = Image.new('RGBA', (400, 70), (0, 0, 0, 0)); sd = ImageDraw.Draw(st); sd.rectangle([0, 0, 399, 69], fill=ACC); sd.text((22, 10), 'Everyday Edit', font=ttf('PlayfairBI.ttf', 40), fill=(255, 255, 255))
        st = st.rotate(-3, expand=True, resample=Image.BICUBIC); im.paste(st, (52, 56), st); d = ImageDraw.Draw(im)
        y = H - 430
        for ln in lines: d.text((64, y), ln, font=T['title'](84), fill=(255, 255, 255)); y += 108
        d.rectangle([64, y + 18, 64 + 90, y + 24], fill=ACC)
        d.text((64, y + 44), 'DAILY  ·  MON  ·  COUPLE LOOK', font=ttf('PlayfairB.ttf', 26), fill=(255, 226, 150))
    elif C == 'street':
        im = grad_bottom(base, 0.5, 190); d = ImageDraw.Draw(im)
        y = H - 520
        for ln in lines:
            w = d.textlength(ln, font=T['title'](104)); d.rectangle([60, y, 60 + w + 40, y + 128], fill=ACC); d.text((80, y + 2), ln, font=T['title'](104), fill=(14, 14, 14)); y += 142
        # 2026-11-29: 하단 요일 글자(수 스트릿)는 상단 STREET 스티커와 겹쳐 뺌
        st = Image.new('RGBA', (300, 90), (0, 0, 0, 0)); sd = ImageDraw.Draw(st); sd.rounded_rectangle([0, 0, 299, 89], radius=10, fill=ACC); sd.text((24, 14), 'STREET', font=T['title'](56), fill=(14, 14, 14))
        st = st.rotate(8, expand=True, resample=Image.BICUBIC); im.paste(st, (W - 340, 50), st)
        d.text((64, H - 70), '옆으로 넘겨보세요  →', font=cjk('Medium', 28), fill=(220, 220, 214))
    elif C == 'heritage':
        im = grad_bottom(base, 0.46, 235, (22, 38, 66)); d = ImageDraw.Draw(im)
        st = Image.new('RGBA', (460, 70), (0, 0, 0, 0)); sd = ImageDraw.Draw(st); sd.rectangle([0, 0, 459, 69], fill=(250, 248, 240)); sd.text((22, 10), 'The Old Money Edit', font=ttf('PlayfairBI.ttf', 40), fill=(30, 51, 84))
        st = st.rotate(-3, expand=True, resample=Image.BICUBIC); im.paste(st, (52, 56), st); d = ImageDraw.Draw(im)
        y = H - 430
        for ln in lines:
            d.text((64, y), ln, font=T['title'](84), fill=INK); y += 108
        d.rectangle([64, y + 18, 64 + 90, y + 24], fill=ACC)
        d.text((64, y + 44), 'HERITAGE  ·  RALPH · BARBOUR · BROOKS', font=ttf('PlayfairB.ttf', 26), fill=ACC)
    else:
        im = grad_bottom(base, 0.6, 250, (8, 10, 16)); d = ImageDraw.Draw(im)
        top = Image.new('RGBA', (W, 260), (0, 0, 0, 0)); td = ImageDraw.Draw(top)
        for yy in range(260): td.line([0, yy, W, yy], fill=(10, 12, 18, int(120 * (1 - yy / 260))))
        im.paste(top, (0, 0), top); d = ImageDraw.Draw(im)
        mf = cjk('Black', 74, True); t = 'R U É E'
        d.text(((W - d.textlength(t, font=mf)) / 2, 56), t, font=mf, fill=(255, 255, 255))
        sub = 'ACTIVE ISSUE  ·  ' + tag; sf = cjk('Bold', 24)
        d.text(((W - d.textlength(sub, font=sf)) / 2, 150), sub, font=sf, fill=(235, 235, 230))
        d.line([W / 2 - 40, 196, W / 2 + 40, 196], fill=ACC, width=4)
        y = H - 470
        d.rectangle([64, y + 6, 74, y + 6 + 2 * 124 - 12], fill=ACC)
        fs = 92
        while fs > 56 and max(d.textlength(l, font=T['title'](fs)) for l in lines) > W - 160: fs -= 2
        for ln in lines:
            d.text((100, y), ln, font=T['title'](fs), fill=(255, 255, 255)); y += 124
        sp = spec.get('sports') or []
        if sp:
            chip = '  ·  '.join(sp[:5]); cf = cjk('Bold', 30)
            d.text((100, y + 14), chip, font=cf, fill=(235, 235, 228))
        d.text((100, H - 78), '옆으로 넘겨보세요  →', font=cjk('Medium', 28), fill=(225, 225, 220))
    mf = cjk('Bold', 30, True) if C == 'heritage' else cjk('Black', 30)
    d = ImageDraw.Draw(im); t = 'R U É E'; d.text((W - 70 - d.textlength(t, font=mf), 62), t, font=mf, fill=(250, 247, 240)) if C not in ('street', 'heritage', 'active') else None
    return im

def page():
    im = Image.new('RGB', (W, H), BG); return im, ImageDraw.Draw(im)

def summary():  # 08 한눈에 보기
    im, d = page(); M = 60
    d.text((M, 60), 'R U É E', font=cjk('Bold', 26), fill=ACC); d.text((W - M - d.textlength('ALL LOOKS', font=cjk('Bold', 26)), 60), 'ALL LOOKS', font=cjk('Bold', 26), fill=SUB)
    d.line([M, 112, W - M, 112], fill=LINE, width=2)
    title_draw(im, ['한눈에 보기'], M, 132, 78, INK)
    tw, th = 300, 375; gx = 30; top = 270; labs = spec.get('labels', [''] * 5)
    for i in range(6):
        c, r = i % 3, i // 3; x = M + c * (tw + gx); y = top + r * (th + 96)
        if i < 5:
            th_im = imgs[i + 1].resize((tw, th), Image.LANCZOS); im.paste(th_im, (x, y)); d.rectangle([x, y, x + tw, y + th], outline=LINE, width=2)
            d.rectangle([x, y, x + 52, y + 40], fill=ACC); d.text((x + 10, y + 5), f'{i + 1:02d}', font=cjk('Black', 22), fill=on_acc)
            for k, ln in enumerate(wrap(d, labs[i], T['body'](24), tw)[:2]): d.text((x, y + th + 10 + k * 32), ln, font=T['body'](24), fill=INK)
        else:
            d.rectangle([x, y, x + tw, y + th], outline=LINE, width=2); d.text((x + 20, y + 18), 'COLOR', font=cjk('Black', 22), fill=ACC)
            cols = spec.get('colors', [])[:5]; ch_ = (th - 70) // max(len(cols), 1)
            for k, (nm, hx) in enumerate(cols):
                yy = y + 56 + k * ch_; d.rectangle([x + 20, yy, x + 80, yy + ch_ - 12], fill=hexrgb(hx), outline=LINE); d.text((x + 96, yy + (ch_ - 12) // 2 - 14), nm, font=cjk('Medium', 24), fill=INK)
    pill(im, 8); return im

def tips():  # 09 스타일링 3줄
    im, d = page(); M = 80
    d.text((M, 80), 'R U É E', font=cjk('Bold', 26), fill=ACC)
    d.line([M, 132, W - M, 132], fill=LINE, width=2)
    y = title_draw(im, ['이번 주', '스타일링 3줄'], M, 190, 92, INK, 1.2)
    y += 50
    for k, tp in enumerate(spec['tips'][:3]):
        if C == 'active': d.rectangle([M, y - 6, M + 84, y + 56], fill=ACC); d.text((M + 14, y), f'{k + 1:02d}', font=cjk('Black', 40), fill=(255, 255, 255))
        else: d.text((M, y), f'{k + 1:02d}', font=cjk('Bold', 40), fill=ACC)
        ls = wrap(d, tp, T['body'](38), W - M * 2 - 110)
        for j, ln in enumerate(ls[:3]): d.text((M + 110, y + j * 56), ln, font=T['body'](38), fill=INK)
        y += max(len(ls), 1) * 56 + 56; d.line([M + 110, y - 30, W - M, y - 30], fill=LINE, width=1)
    d.text((M, H - 170), '저장해두고 옷 고를 때 꺼내보세요', font=cjk('Bold', 30), fill=SUB)
    pill(im, 9); return im

def closing_active():
    base = imgs[0].copy(); im = grad_bottom(base, 0.18, 245, (8, 10, 16)); d = ImageDraw.Draw(im)
    mf = cjk('Black', 64, True); t = 'R U É E'; d.text(((W - d.textlength(t, font=mf)) / 2, 70), t, font=mf, fill=(255, 255, 255))
    d.line([W / 2 - 40, 160, W / 2 + 40, 160], fill=ACC, width=4)
    lines = spec.get('closing', ['내일 뭐 입지 싶을 때', '다시 보러 오세요']); y = 760
    d.rectangle([80, y + 6, 90, y + 6 + 2 * 112 - 14], fill=ACC)
    for ln in lines: d.text((116, y), ln, font=T['title'](72), fill=(255, 255, 255)); y += 112
    d.text((116, y + 10), '이번 주도 네 가지 컨셉으로 올라와요', font=cjk('Medium', 30), fill=(215, 215, 210))
    chips = [('MON', 'DAILY', 'daily'), ('WED', 'STREET', 'street'), ('FRI', 'HERITAGE', 'heritage'), ('SAT', 'ACTIVE', 'active')]; x = 116; y0 = y + 90
    for day, nm, key in chips:
        on = key == C; f = cjk('Black', 26); w = int(d.textlength(f'{day} {nm}', font=f)) + 40
        if x + w > W - 60: x = 116; y0 += 70
        d.rectangle([x, y0, x + w, y0 + 52], fill=ACC if on else None, outline=(255, 255, 255) if not on else ACC, width=2); d.text((x + 20, y0 + 9), f'{day} {nm}', font=f, fill=(255, 255, 255)); x += w + 14
    d.text((116, H - 190), '@ruee_look', font=cjk('Bold', 34), fill=(255, 255, 255))
    pill(im, 10); return im

def closing():  # 10 마무리
    if C == 'active': return closing_active()
    im = imgs[0].filter(ImageFilter.GaussianBlur(6)); im = Image.blend(im, Image.new('RGB', (W, H), BG), 0.82); d = ImageDraw.Draw(im)
    lines = spec.get('closing', ['내일 뭐 입지 싶을 때', '다시 보러 오세요'])
    y = title_draw(im, lines, 80, 330, 76, INK, 1.3); d = ImageDraw.Draw(im)
    d.text((80, y + 30), '이번 주도 네 가지 컨셉으로 올라와요', font=cjk('Medium', 32), fill=SUB)
    chips = [('MON', 'DAILY', 'daily'), ('WED', 'STREET', 'street'), ('FRI', 'HERITAGE', 'heritage'), ('SAT', 'ACTIVE', 'active')]
    y0 = y + 120; x = 80
    for day, nm, key in chips:
        on = key == C; f = cjk('Black', 28); w = int(d.textlength(f'{day} {nm}', font=f)) + 44
        if x + w > W - 60: x = 80; y0 += 80
        d.rounded_rectangle([x, y0, x + w, y0 + 56], radius=28, fill=ACC if on else None, outline=ACC if not on else None, width=2)
        d.text((x + 22, y0 + 9), f'{day} {nm}', font=f, fill=(on_acc if on else SUB)); x += w + 16
    t = 'R U É E'; mf = cjk('Bold', 34, True); d.text((80, H - 190), t, font=mf, fill=ACC); d.text((80, H - 130), '@ruee_look', font=cjk('Medium', 30), fill=SUB)
    pill(im, 10); return im

cov = cover(); cov.save(f'{out}/01.jpg', quality=88)
notes = spec.get('notes', []); sports = spec.get('sports', [None] * 5); npos = spec.get('note_pos', [None] * 5)
for i in range(5):
    im = imgs[i + 1].copy()
    if CLEAN and i < len(notes) and notes[i].strip(): im = clean_memo(im, notes[i].strip(), i + 1, sports[i] if i < len(sports) else None)
    elif i < len(notes) and notes[i].strip(): im = memo(im, notes[i].strip(), i + 1, sports[i] if i < len(sports) else None, npos[i] if i < len(npos) else None)
    pill(im, i + 2); im.save(f'{out}/{i + 2:02d}.jpg', quality=88)
im = imgs[6].copy(); d = ImageDraw.Draw(im); f = cjk('Black', 26)
if CLEAN:
    _fl, _ha = _ink(im, (40, 40, 260, 100)); _soft_text(im, (48, 48), 'DETAIL', cjk('Black', 28), _fl, _ha)
else:
    d.rectangle([40, 40, 40 + d.textlength('DETAIL', font=f) + 40, 90], fill=(250, 250, 246) if C == 'active' else ACC); d.rectangle([40, 40, 40 + d.textlength('DETAIL', font=f) + 40, 48], fill=ACC) if C == 'active' else None; d.text((60, 52), 'DETAIL', font=f, fill=(16, 17, 20) if C == 'active' else on_acc)
pill(im, 7); im.save(f'{out}/07.jpg', quality=88)
summary().save(f'{out}/08.jpg', quality=88); tips().save(f'{out}/09.jpg', quality=88); closing().save(f'{out}/10.jpg', quality=88)
print('ok', out)
import subprocess, sys, os
subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ruee_aimeta.py'), out], stdout=subprocess.DEVNULL)
