import sys,json,os
sys.path.insert(0,os.path.dirname(__file__))
from art import *
import cards as C, cards2 as V
OUT=sys.argv[1]
cars={c['id']:c for c in json.load(open('/tmp/claude-0/-home-claude/3652d4d0-4560-5f07-94a5-712e177f3ee5/scratchpad/shape/cars_min.json'))}
def D(i):
    c=dict(cars[i]);c['L']=c['length'];c['H']=c['height'];c['wb']=c['wheelbase'];return c
P='../photos/'
c3=V.cover_vs(D('hyundai-avante'),D('kia-seltos'),'아반떼','셀토스','아반떼가<br>셀토스보다 <em>길다고?</em>','겹쳐 보면 달라요. 어디가 얼마나?',[('길이','?','q'),('높이','?','q'),('연료비','?','q')])
c6=V.cover_vs(D('hyundai-casper'),D('kia-ray'),'캐스퍼','레이','길이가<br><em>완전 똑같다고?</em>','그런데 겹쳐 보면 다른 게 보여요',[('높이','?','q'),('바퀴 간격','?','q'),('연료비','?','q')])
c4=V.cover_rank(D('kia-seltos') if False else D('hyundai-avante'),'TOP 5','','연비 1위는<br><em>프리우스가 아니다?</em>','하이브리드 공인 연비 순위, 1위는 누굴까?',[('1위','?','q'),('2위','?','q'),('3위','?','q')])
c2=C.photo_cover(P+'070.jpg','카쌉 · 차 실용 정보','겨울 아침 앞유리','뜨거운 물<br>붓지 마세요','<em class="no">유리가 갈라질 수</em> 있어요. 이렇게 하세요','넘겨서 확인')
c5=C.photo_cover(P+'020.jpg','카쌉 · 차 실용 정보','사고 직후','제일 먼저<br>할 일 <em>3가지</em>','당황하기 전에 저장해 두세요','넘겨서 확인')
C.render([c3,c6,c4,c2,c5],OUT)
