#!/usr/bin/env python3
"""파크고고·안심토이 카카오 채널 소식 카드(3장, 1200x900) + 확인 화면 + 완성 문구.
사용: python3 kakao/kakao_cards.py <spec.json> kakao/out
spec 예: kakao/spec_example_parkgogo.json (site: parkgogo | ansimtoy)
출력: <prefix>-1.jpg ~ -3.jpg, <prefix>.html(저장·복사 버튼), <prefix>-body.txt
"""
import json, os, sys, html
from PIL import Image, ImageDraw, ImageFont
W, H, PAD = 1200, 900, 80          # 좌우 여백 80 고정
HERE = os.path.dirname(os.path.abspath(__file__))
FONT = "/usr/share/fonts/opentype/noto/NotoSansCJK-{}.ttc"
def f(s, w="Regular"): return ImageFont.truetype(FONT.format(w), s, index=1)

def wrap(d, t, font, mw):
    out = []
    for para in t.split("\n"):
        cur = ""
        for w in para.split(" "):
            cand = (cur + " " + w).strip()
            if d.textlength(cand, font=font) <= mw or not cur: cur = cand
            else: out.append(cur); cur = w
        out.append(cur)
    return out
def fit(d, t, size, w, maxw, minsize=26):
    while size > minsize and d.textlength(t, font=f(size, w)) > maxw: size -= 2
    return f(size, w)
def warn(msg): print("[경고]", msg)

# ---------------- 파크고고 : 크림 종이 + 초록 띠 + 노란 깃발 ----------------
G, G2, Y, PAPER, INK, MUT, LINE = "#17592f", "#2f8f52", "#f2b632", "#f4f1e8", "#1d2a1f", "#5d6a5c", "#d9d2bf"
def pglogo(im, x, y, sz):
    lg = Image.new("RGBA", (512, 512), (0, 0, 0, 0)); g = ImageDraw.Draw(lg)
    g.rounded_rectangle([0, 0, 512, 512], radius=112, fill="#ffffff")
    g.polygon([(0,372),(140,330),(300,330),(512,360),(512,400),(400,512),(112,512),(0,400)], fill="#3a8a55")
    g.rounded_rectangle([300,70,334,370], radius=17, fill="#17592f"); g.polygon([(330,78),(470,150),(330,222)], fill="#f2b632")
    g.ellipse([68,208,252,392], fill="#ffffff", outline="#17592f", width=22)
    lg = lg.resize((sz, sz), Image.LANCZOS); im.paste(lg, (x, y), lg)
def pg_frame(page, name):
    im = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 120], fill=G); pglogo(im, PAD, 24, 72)
    d.text((PAD + 92, 60), name, font=f(40, "Black"), fill="#fff", anchor="lm")
    d.text((W - PAD, 60), f"{page} / 3", font=f(30, "Bold"), fill="#cfe6d6", anchor="rm")
    d.rectangle([0, H - 16, W, H], fill=Y); return im, d
def pg1(s):
    im, d = pg_frame(1, s["name"]); c = s["cover"]
    d.ellipse([650, 560, 1120, 790], fill=G2); d.ellipse([770, 640, 900, 700], fill="#0e3d1f")
    d.rounded_rectangle([836, 300, 852, 670], radius=8, fill="#555"); d.polygon([(852, 306), (1010, 384), (852, 462)], fill=Y)
    d.ellipse([980, 690, 1020, 730], fill="#fff", outline="#aaa", width=3)
    kw = d.textlength(c["kicker"], font=f(38, "Black")) + 60
    d.rounded_rectangle([PAD, 190, PAD + kw, 260], radius=35, fill=Y); d.text((PAD + kw / 2, 225), c["kicker"], font=f(38, "Black"), fill=G, anchor="mm")
    y = 300
    for ln in c["title"].split("\n"):
        d.text((PAD, y), ln, font=fit(d, ln, 100, "Black", 700), fill=INK); y += 128
    y += 14
    for ln in wrap(d, c["sub"], f(40), 520): d.text((PAD, y), ln, font=f(40), fill=MUT); y += 58
    return im
def pg2(s):
    im, d = pg_frame(2, s["name"]); p = s["points"]
    d.text((PAD, 190), p["head"], font=f(66, "Black"), fill=G); y = 290
    for i, (a, b) in enumerate(p["items"][:3]):
        d.rectangle([PAD, y, PAD + 14, y + 150], fill=Y); d.text((PAD + 54, y + 78), str(i + 1), font=f(110, "Black"), fill=G, anchor="lm")
        mw = W - PAD - (PAD + 150)
        d.text((PAD + 150, y + 45), a, font=fit(d, a, 48, "Black", mw), fill=INK, anchor="lm")
        d.text((PAD + 150, y + 108), b, font=fit(d, b, 36, "Regular", mw), fill=MUT, anchor="lm"); y += 190
        if i < 2: d.line([PAD, y - 20, W - PAD, y - 20], fill=LINE, width=3)
    return im
def pg3(s):
    im, d = pg_frame(3, s["name"]); mw = W - 2 * PAD
    d.text((PAD, 190), "더 자세히 보시려면", font=f(66, "Black"), fill=G); d.text((PAD, 290), "주소창에 아래 주소를 입력하세요", font=f(38), fill=MUT)
    d.rounded_rectangle([PAD, 370, W - PAD, 600], radius=36, fill=Y)
    d.text((W / 2, 485), s["url"], font=fit(d, s["url"], 110, "Black", mw - 80), fill=G, anchor="mm")
    d.rounded_rectangle([PAD, 650, W - PAD, 780], radius=36, fill=G); d.text((W / 2, 715), "가족방에도 공유해 주세요", font=f(54, "Black"), fill="#fff", anchor="mm")
    return im

# ---------------- 안심토이 : 흰 바탕 + 파란 말풍선 + 곰 + 신호 칩 ----------------
B, INK2, SOFT, MU2 = "#2f6fdf", "#1f2a37", "#f6f8fa", "#5b6675"
def bear(im, x, y, sz):
    b = Image.open(os.path.join(HERE, "assets", "ant_bear.png")).convert("RGBA").resize((sz, sz), Image.LANCZOS); im.paste(b, (x, y), b)
def ty1(s):
    im = Image.new("RGB", (W, H), "#fff"); d = ImageDraw.Draw(im); c = s["cover"]
    d.ellipse([-260, -300, 760, 520], fill="#e7f0fc"); d.ellipse([800, 450, 1400, 1050], fill="#eef4fe")
    bear(im, PAD, 56, 110); d.text((PAD + 130, 112), s["name"], font=f(42, "Black"), fill=B, anchor="lm")
    L, R, T, Bt = PAD, W - PAD, 230, 610; d.rounded_rectangle([L, T, R, Bt], radius=60, fill=B)
    d.polygon([(L + 90, Bt - 2), (L + 170, Bt - 2), (L + 70, Bt + 78)], fill=B)
    ix, mw = L + 64, (R - L) - 128
    d.text((ix, T + 56), c["kicker"], font=f(38, "Bold"), fill="#cfe0fb"); y = T + 120
    for ln in c["title"].split("\n"):
        d.text((ix, y), ln, font=fit(d, ln, 92, "Black", mw), fill="#fff"); y += 118
    bear(im, R - 250, 600, 250)
    for i, ln in enumerate(wrap(d, c["sub"], f(36), 640)): d.text((PAD, 700 + i * 52), ln, font=f(36), fill=MU2)
    return im
def ty2(s):
    im = Image.new("RGB", (W, H), SOFT); d = ImageDraw.Draw(im); p = s["points"]
    bear(im, PAD, 50, 84); d.text((PAD + 104, 92), p["head"], font=f(58, "Black"), fill=INK2, anchor="lm")
    chips = [("확인", "#1d7a4a", "#edf8f2"), ("중단", "#c2372f", "#fdf0ef"), ("보관", "#a15c00", "#fff5e6")]; y = 210
    labs = p.get("labels")
    for i, ((a, b), (lab, c, bg)) in enumerate(zip(p["items"][:3], chips)):
        if labs: lab = labs[i]
        d.rounded_rectangle([PAD, y, W - PAD, y + 190], radius=40, fill="#fff", outline="#e3e7ec", width=3)
        d.rounded_rectangle([PAD + 30, y + 30, PAD + 200, y + 160], radius=30, fill=bg); d.text((PAD + 115, y + 95), lab, font=f(50, "Black"), fill=c, anchor="mm")
        mw = W - PAD - 30 - (PAD + 240)
        d.text((PAD + 240, y + 66), a, font=fit(d, a, 44, "Black", mw), fill=INK2, anchor="lm")
        d.text((PAD + 240, y + 128), b, font=fit(d, b, 34, "Regular", mw), fill=MU2, anchor="lm"); y += 215
    return im
def ty3(s):
    im = Image.new("RGB", (W, H), B); d = ImageDraw.Draw(im); d.ellipse([700, -200, 1400, 500], fill="#4b86ec")
    bear(im, W - PAD - 300, 470, 300)
    d.text((PAD, 150), "더 알고 싶다면", font=f(80, "Black"), fill="#fff"); d.text((PAD, 275), "링크는 이 글 아래에 있어요", font=f(38), fill="#d9e5fa")
    bw = 640; d.rounded_rectangle([PAD, 380, PAD + bw, 530], radius=75, fill="#fff")
    d.text((PAD + bw / 2, 455), s["url"], font=fit(d, s["url"], 62, "Black", bw - 80), fill=B, anchor="mm")
    d.rounded_rectangle([PAD, 590, PAD + bw, 720], radius=65, fill="#1f55b8"); d.text((PAD + bw / 2, 655), "가족방에도 공유해 주세요", font=f(42, "Bold"), fill="#fff", anchor="mm")
    return im

SITES = {"parkgogo": (pg1, pg2, pg3, "파크고고"), "ansimtoy": (ty1, ty2, ty3, "안심토이")}

def body_text(s):
    b = s["post"]
    lines = [b["title"], "", b["body"].strip(), "", f"🔍 자세히 보기 · {s['name']}", b["link"], "",
             "▪ 가족방에도 공유해 주세요. 카카오 소식 화면 오른쪽 위 공유 버튼을 누르면 돼요."]
    return "\n".join(lines)

def kit_html(s, prefix, body):
    imgs = "".join(f'<p><img src="{prefix}-{i}.jpg" style="width:100%;max-width:600px"><br><a href="{prefix}-{i}.jpg" download>카드 {i} 저장</a></p>' for i in (1, 2, 3))
    return f"""<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1">
<title>{html.escape(s['name'])} 카카오 소식 키트</title><body style="font-family:sans-serif;max-width:640px;margin:0 auto;padding:16px">
<h2>{html.escape(s['name'])} 카카오 채널 소식 올리기</h2><p>카드 3장 저장 → 카카오톡 채널 관리자 앱 → 소식 → 사진 넣고 제목·문구 붙여 넣기 → 게시. (카드는 1200×900 가로 4:3)</p>
{imgs}<h3>문구</h3><textarea id=t style="width:100%;height:280px">{html.escape(body)}</textarea><p><button onclick="navigator.clipboard.writeText(document.getElementById('t').value);this.textContent='복사됨'">문구 복사</button></p></body>"""

def main():
    spec = json.load(open(sys.argv[1], encoding="utf-8")); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
    fns = SITES[spec["site"]]; spec["name"] = fns[3]; prefix = spec["prefix"]
    for i in range(3):
        im = fns[i](spec); im.save(os.path.join(out, f"{prefix}-{i+1}.jpg"), quality=92); assert im.size == (W, H)
    body = body_text(spec); open(os.path.join(out, f"{prefix}-body.txt"), "w", encoding="utf-8").write(body)
    open(os.path.join(out, f"{prefix}.html"), "w", encoding="utf-8").write(kit_html(spec, prefix, body))
    print("확인 화면 주소: https://jjprojj.github.io/blog-images/kakao/out/%s.html" % prefix)
if __name__ == "__main__": main()
