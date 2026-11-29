"""카쌉 사이트와 같은 차별 윤곽 (compare.js 의 ARCH/shapeKey 파이썬 판)"""
import json, os, re
ARCH = json.load(open(os.path.join(os.path.dirname(__file__), 'arch.json')))
def shape_key(c):
    id_ = re.sub(r'^(hyundai|kia|genesis|benz|bmw|audi|tesla|volvo|toyota|honda|kgm|renault|chevrolet|lexus|polestar|byd|mini|porsche|vw|ford|jeep|lincoln|landrover|lotus|maserati|cadillac)-', '', c['id'])
    b, L, H = c['body'], c['length'], c['height']
    has = lambda r: re.search(r, id_) is not None
    if b == '화물트럭': return 'cabover'
    if b == '트럭': return 'wedge' if has(r'^cybertruck') else 'pickup'
    if has(r'^(casper|venue)'): return 'suv_up'
    if has(r'^ray'): return 'kei_box'
    if b == '왜건': return 'wagon'
    if b == '경차': return 'hatch' if has(r'^(morning|spark)') else 'kei'
    if b == '밴': return 'van'
    if b == 'MPV': return 'van' if has(r'starex|staria|^pv5|v-class') else 'mpv'
    if b == '해치백': return 'liftback' if has(r'^(prius|ioniq-ae)') else 'hatch'
    if b in ('쿠페', '컨버터블'): return 'fastback' if has(r'^(stinger|cla|i4)') else 'coupe'
    if b == '세단':
        if has(r'^(maybach-s-class|s-class|7-series|a8|g90|k9)'): return 'limo'
        if has(r'^(avante$|avante-cn7|sonata|k5$|k5-jf|k8|model-3|model-s|arteon|a5$|2-series-gran|ioniq6|ev4|panamera|taycan|seal$|eqe$|eqs$|g80$|g80-dh|cla)'): return 'fastback'
        if has(r'^(accent|jetta|a3|a3-8v)') or L < 4650: return 'sedan_s'
        return 'sedan'
    if has(r'^(g-class|defender|bronco|wrangler|rexton|torres|tivoli-x)'): return 'suv_box'
    if has(r'^(x4|x6|glc-coupe|gle-coupe|model-y|model-x|ev6|q8|arkana|filante|sealion7|peugeot-408|ioniq5|gv60|eqe-suv|eqs-suv|maybach-eqs-suv|cayenne|macan|lyriq|crown|peugeot-3008|scenic|range-rover-evoque|ix$|glc-electric|4$)'): return 'suv_c'
    if L < 4300 or has(r'^(casper-electric|venue|kona|stonic|soul|ux$|ex30|trax-u200)'): return 'suv_s'
    if has(r'^(palisade|gls|maybach-gls|amg-gls|x7|q7|tahoe|escalade|navigator|traverse|ioniq9|ev9|xc90|touareg|highlander|pilot|explorer|aviator|mohave|range-rover$|range-rover-l405|gv80|gle$|x5)') or (L >= 4900 and H >= 1700): return 'suv_l'
    if L < 4520: return 'suv_s'
    return 'suv'
def round_pts(pts, d=.2):
    out = []; n = len(pts)
    for i in range(n):
        A, V, B = pts[i-1], pts[i], pts[(i+1) % n]
        r = V[2] if V[2] is not None else d
        if r <= .02: out.append((V[0], V[1])); continue
        out += [(V[0]+(A[0]-V[0])*r, V[1]+(A[1]-V[1])*r), (V[0], V[1]), (V[0]+(B[0]-V[0])*r, V[1]+(B[1]-V[1])*r)]
    return out
def profile(c, key=None):
    key = key or shape_key(c); a = ARCH[key]; L, WB = c['length'], c['wheelbase']; oh = L - WB
    fo = oh*a['fs']; ro = oh - fo; pts = []
    for q in a['pts']:
        x = q[1]*fo if q[0] == 'n' else fo+q[1]*WB if q[0] == 'w' else L-q[1]*ro
        pts.append((max(0, min(L, x))/L, q[2], q[3] if len(q) > 3 else None))
    top = []; mx = 0
    for p in pts:
        top.append((max(p[0], mx), p[1], p[2])); mx = max(mx, top[-1][0])
    top.append(((L-ro*.08)/L, 0, 0)); top.append(((fo*.08)/L, 0, 0))
    return round_pts(top), a, fo
