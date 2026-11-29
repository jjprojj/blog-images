"""carsize.co.kr 측면 실루엣에서 딴 윤곽(좌표만)을 outlines.json 에 병합한다.
outline_src/carsize_enc.txt: 'img_name=yb|wf|wr|ar|x,y x,y ...' (천분율 정수, 앞=왼쪽, 위=1000)
이미 outlines.json 에 있는 차는 덮어쓰지 않는다(--force 로 덮어쓰기)."""
import json,sys
MAP={
'kia_2023_mohave':['kia-mohave'],'kia_2023_carnival':['kia-carnival'],'kia_2023_morning':['kia-morning'],
'kia_2023_ev6':['kia-ev6'],'kia_2023_k3':['kia-k3'],'kia_2023_sportage':['kia-sportage'],
'kia_2023_sorento':['kia-sorento'],'kia_2023_ev9':['kia-ev9'],'kia_2023_k8':['kia-k8'],'kia_2023_k9':['kia-k9'],
'kia_2023_ray':['kia-ray'],'kia_2023_seltos':['kia-seltos'],'kia_2023_niro':['kia-niro'],'kia_2023_k5':['kia-k5'],
'hyundai_2023_avante':['hyundai-avante'],'hyundai_2023_sonata':['hyundai-sonata','hyundai-sonata-dn8'],
'hyundai_2023_tucson':['hyundai-tucson'],'hyundai_2023_gn7':['hyundai-grandeur'],'hyundai_2023_venue':['hyundai-venue'],
'hyundai_2023_kona':['hyundai-kona'],'hyundai_2023_santafe':['hyundai-santafe'],'hyundai_2023_ioniq5':['hyundai-ioniq5'],
'hyundai_2023_palisade':['hyundai-palisade-lx2'],'hyundai_2026_palisade':['hyundai-palisade'],
'hyundai_2026_ioniq6':['hyundai-ioniq6'],'hyundai_2023_ioniq6':[],'hyundai_2023_staria':['hyundai-staria'],
'hyundai_2023_casper':['hyundai-casper'],'hyundai_2024_casperev':['hyundai-casper-electric'],
'genesis_2024_gv60':['genesis-gv60'],'KGM_2025_torres':['kgm-torres'],'KGM_2027_actyon':['kgm-actyon'],
'kia_2026_ev5':['kia-ev5'],'kia_2026_ev3':['kia-ev3'],'renault_2026_grandkoleos':['renault-grand-koleos'],
'tesla_2026_modely':['tesla-model-y'],'tesla_2026_modelyl':['tesla-model-y-l'],
'chevrolet_2026_trax':['chevrolet-trax'],'chevrolet_2026_trailblazer':['chevrolet-trailblazer'],
'volvo_2026_v90cc':['volvo-v90-cross-country'],'mini_2026_aceman':['mini-aceman'],'toyota_2026_sienna':['toyota-sienna'],
}
force='--force' in sys.argv
o=json.load(open('outlines.json'))
n=0
for line in open('outline_src/carsize_enc.txt'):
    line=line.strip()
    if not line: continue
    k,v=line.split('=',1)
    yb,wf,wr,ar,pts=v.split('|',4)
    P=' '.join('%s,%s'%tuple(('%g'%(int(a)/1000)) for a in q.split(',')) for q in pts.split())
    for sid in MAP.get(k,[]):
        if sid in o and not force: continue
        o[sid]={'yb':int(yb)/1000,'p':P,'wf':int(wf)/1000,'wr':int(wr)/1000,'src':'carsize:'+k,'ar':int(ar)/100}
        n+=1
json.dump(o,open('outlines.json','w'),ensure_ascii=False,separators=(',',':'))
print('added',n,'total',len(o))
# (후처리) 병합 뒤 yb 아래로 내려간 점은 yb 로 눌러 바닥 그림자/휠 돌출을 없앤다 -- 아래 스니펫은 최초 병합 때 한 번 적용했다.
