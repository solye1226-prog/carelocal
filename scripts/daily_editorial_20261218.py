"""December 18 publication: verified surgery actions and document comparisons."""
from pathlib import Path
from bs4 import BeautifulSoup
import json,re,shutil
import daily_editorial_20261217 as d
ROOT=d.ROOT;OUT=ROOT/'docs/daily-editorial-2026-12-18';DATE='2026-12-18'
d.e.OUT=OUT;d.e.DATE=DATE
S=d.S;T=d.T;L=d.L
POSTS=[
dict(key='pancreas',slug='pancreatectomy-whipple-distal-claim-documents',title='췌장절제술 수술비, 휘플·미부절제와 청구서류 비교',source=366,
lead='췌장절제술 수술비는 췌장의 어느 부분을 어떤 목적으로 절제했는지 확인합니다. 이 글의 약관 예시는 개복을 동반하는 췌장 관혈수술을 4종으로 두며, 악성종양 근치수술은 별도 암 수술표와 정의를 대조합니다.',
intro='서울아산병원은 췌장 두부·미부·전절제를 구분해 설명합니다. 휘플 수술로 불리는 췌십이지장절제는 췌장 머리 부위와 인접 장기의 절제를 포함할 수 있습니다. 같은 췌장 수술이어도 병리 진단과 실제 범위를 수술확인서·기록으로 확인해야 합니다.',
rows=[('췌십이지장절제·휘플','두부와 동반 절제·문합의 실제 범위','장기 수가 아니라 하나의 수술 기록부터 확인'),('췌장미부절제','몸통·꼬리 부분과 비장 동반 여부','비장 절제 동반 시 동시수술 조항도 확인'),('췌장 전절제','실제로 전체를 제거했는지','단순히 비용이 높다고 전절제로 적지 않음')],
focus='양성 종양·췌장염과 암 수술의 표를 나눠 보세요',
detail='예시 약관의 일반 수술표 35항은 개복 조건이 있는 간·췌장 관혈수술 4종입니다. 복강경 수술은 해당 부위의 항목을 적용한다는 주석이 있습니다. 별도의 암 수술표는 관혈적 악성종양 근치수술을 5종으로 두므로, 병리 결과·수술 목적과 해당 정의를 함께 봅니다. 암 진단명만으로 모든 처치를 5종이라고 하거나 여러 장기를 절제했다는 이유로 지급액을 모두 더하지 않습니다.',
example='췌장미부절제와 비장 절제가 같은 수술 기록에 함께 적혀 있다고 가정하겠습니다. 시행 사실을 각각 확인하되 해당 특약의 동일일·동시수술 규정을 읽기 전에 두 건 지급으로 계산하지 않습니다. 최종 병리가 양성이라면 양성 수술의 분류를, 악성이라면 암 수술 정의에 맞는지 별도로 문의합니다.',
related=[('fourth-tier-surgery-classification','4종 장기 관혈수술 예시'),('splenectomy-injury-disease-documents','비장 절제의 원인·청구서류')]),
dict(key='carotid',slug='carotid-endarterectomy-stent-surgery-benefit',title='경동맥내막절제술 수술비 몇 종? 스텐트와 기록 비교',source=358,
lead='경동맥내막절제술은 목의 경동맥을 열어 안쪽 병변을 제거하는 수술로, 혈관 안에 스텐트를 넣는 시술과 구분합니다. 약관 예시의 혈관 관혈수술 3종을 검토할 수 있지만 뇌로 가는 혈관이라는 이유만으로 두개내 수술 5종을 적용하지 않습니다.',
intro='서울아산병원의 경동맥내막절제술 안내는 목 부위를 절개해 경동맥 내막을 제거하고 봉합하는 과정을 설명합니다. 관상동맥 스텐트, 뇌동맥류 코일색전술과 수술 부위·행위가 다릅니다. 혈관 이름과 치료 방식을 서류대로 구분하세요.',
rows=[('경동맥내막절제술 CEA','좌우 경동맥·내막 절제·시행일','예시 22항 혈관 관혈수술 3종 조건'),('경동맥 스텐트 CAS','시술 부위·혈관 내 접근·기기 삽입','CEA 항목을 그대로 쓰지 말고 별도 항목 문의'),('경동맥 검사만 시행','초음파·혈관조영 등 실제 검사명','협착을 확인한 검사와 치료 수술을 구분')],
focus='경동맥 협착과 뇌경색 진단비는 같은 사실이 아닙니다',
detail='수술비는 실제 절제·시술 사실을, 별도 뇌혈관질환 진단 담보는 그 약관의 대상 질병과 확정진단 요건을 봅니다. 뇌졸중 예방 목적으로 경동맥 치료를 받았다고 해서 이미 뇌경색이 발생했다고 적으면 안 됩니다. 이 글의 3종은 일반 혈관 관혈수술 예시이며, 경동맥 스텐트의 종수를 일괄 확정하는 값이 아닙니다. 내 계약이 혈관의 부위를 어떻게 구분하는지와 실제 시술기록을 대조하세요.',
example='경동맥 협착으로 내막절제술을 받았지만 뇌경색 진단은 없다고 가정하겠습니다. 수술확인서로 수술비 담보를 검토하고, 뇌경색 진단비는 별도 진단 자료와 가입 담보를 확인합니다. 경동맥이라는 단어를 두개내 수술이나 관상동맥 수술로 바꿔 해석하지 않습니다.',
related=[('brain-aneurysm-clipping-coiling-insurance','뇌동맥류 치료와 청구 자료'),('coronary-bypass-cabg-stent-surgery-benefit','관상동맥 우회·스텐트와 차이')]),
dict(key='testis',slug='orchiectomy-surgery-benefit-pathology-documents',title='고환절제술 수술비 몇 종? 고환암·외상과 청구서류',source=436,
lead='고환절제술은 고환을 제거한 실제 수술명과 원인을 확인해 청구합니다. 이 글의 일반 수술표 예시는 고환 관혈수술 2종이며, 악성종양 근치수술 해당 여부와 상해 원인·선천성 질환 관련 조건은 가입 담보에서 각각 확인합니다.',
intro='서울아산병원은 고환절제술과 고환을 제자리에 고정하는 수술을 구분합니다. 음낭 피부의 처치와 고환 자체를 절제한 행위도 같지 않습니다. 서류에 적힌 정확한 행위와 좌우 부위, 최종 진단이 출발점입니다.',
rows=[('고환절제','한쪽·양쪽, 실제 절제 부위·행위','예시 50항 고환 관혈수술 2종'),('고환고정','제거 없이 고정한 실제 행위','절제와 같은 수술로 표기하지 않음'),('악성종양 근치 절제','최종 병리·원발 병소 절제 범위','별도의 암 수술표·근치 정의 대조'),('외상 뒤 수술','사고 경위·진단·수술의 관계','상해 담보의 요건과 필요한 사고 자료')],
focus='고환암이라는 진단과 절제 방식은 각각 기록합니다',
detail='양성·악성 병리 결과는 진단 성격의 자료이고 수술확인서·기록은 시행 행위의 자료입니다. 예시 암 수술표의 관혈적 악성종양 근치수술 5종을 검토하려면 악성이라는 결과뿐 아니라 해당 약관의 근치수술 정의와 실제 절제 내용을 대조해야 합니다. 잠복고환 등 선천성 관련 원인이라면 보장·제외 조건을 별도로 확인합니다. 개인의 나이나 진단명만으로 모두 지급 또는 제외라고 판단하지 않습니다.',
example='왼쪽 고환을 절제한 수술확인서와 최종 병리 결과가 있다고 가정하겠습니다. 서류에서 좌우 부위·절제 행위·최종 진단을 확인하고 질병수술비와 암 수술비를 담보별로 문의합니다. 반대쪽 고환을 고정한 기록이 함께 있다면 두 번째 절제술로 입력하지 않습니다.',
related=[('second-tier-surgery-benefit','2종 관혈수술 예시'),('fifth-tier-surgery-classification','5종 암 수술 조건과 예외')]),
dict(key='parotid',slug='parotid-tumor-parotidectomy-claim-documents',title='이하선종양 수술비 몇 종? 귀밑샘 절제·조직검사 서류',source=0,
lead='이하선종양으로 귀밑샘을 절제했다면 어느 침샘을 얼마나 제거했는지와 최종 병리 결과를 확인합니다. 예시 약관은 이하선 절제 3종과 악하선·설하선 절제 2종을 구분하므로 모두 같은 침샘 수술로 묶으면 안 됩니다.',
intro='이하선은 귀밑샘이고 악하선은 턱밑샘입니다. 서울대학교병원은 침샘종양의 위치·조직학적 진단에 따라 절제 범위가 달라질 수 있다고 설명합니다. 종양을 진단하기 위한 바늘 검사와 실제 샘 또는 종양을 절제한 수술을 구분하세요.',
rows=[('이하선·귀밑샘 절제','천엽·전절제 등 기록된 실제 범위','예시 30항 이하선 절제 3종'),('악하선·설하선 절제','절제한 샘의 정확한 이름','예시 31-1항 2종과 구분'),('세침검사·생검','조직·세포 확인만 한 검사인지','검사 목적 제외와 치료 수술 정의'),('타석 제거','결석 제거와 샘 절제 동반 여부','결석 제거를 샘 절제로 바꿔 기재하지 않음')],
focus='최종 양성 결과라고 수술 사실이 사라지는 것은 아닙니다',
detail='수술 전 추정 진단과 수술 후 최종 병리를 나눠 보관합니다. 양성종양을 치료 목적으로 절제한 경우 일반 수술 담보를 검토하고, 악성으로 확인되면 암 관련 담보와 근치수술 정의를 별도로 대조합니다. 병리 결과 한 장만으로 실제 절제 범위를 알 수 없을 수 있으므로 부족한 사실이 무엇인지 보험사에 먼저 묻습니다. 얼굴신경 보존 등 수술 기록의 표현을 임의의 새 수술 횟수로 계산하지 않습니다.',
example='확인서에는 귀밑샘 종양 절제라고 되어 있고 최종 병리는 양성이라고 가정하겠습니다. 실제 이하선 절제인지 종양만 제거한 것인지 기록에서 확인한 뒤 일반 수술표의 항목을 문의합니다. 이름이 비슷한 타석 제거 글이나 암 수술 사례를 그대로 대입하지 않습니다.',
related=[('third-tier-surgery-classification','3종 이하선 절제 예시'),('surgery-classification','1~5종 분류표와 보험별 차이')]),
dict(key='bladder',slug='tur-bt-bladder-tumor-resection-claim-documents',title='방광종양 절제술 TURBT 수술비, 내시경·병리결과 청구서류',source=447,
lead='경요도 방광종양 절제술(TURBT)은 요도를 통해 방광 종양을 절제하는 행위로 방광 전절제와 다릅니다. 암·제자리암·양성 여부에 따라 대조할 수술표가 달라지므로 최종 병리 결과와 실제 절제 기록을 함께 확인해야 합니다.',
intro='서울아산병원은 요도경유절제술이 방광 종양의 절제 또는 조직 확인에 쓰일 수 있다고 설명합니다. 방광경으로 관찰만 한 검사와 치료 목적의 종양 절제는 구분합니다. TURBT라는 약어가 있더라도 실제 진단과 행위를 확인하세요.',
rows=[('TURBT','요도를 통한 실제 종양 절제·시행일','악성종양 내시경 수술표 또는 일반표'),('방광경·생검','관찰·조직 채취와 치료 목적 구분','검사 목적 제외와 수술 정의'),('방광 전절제','방광 제거·요로 재건 등 실제 범위','경요도 절제와 같은 수술명으로 보지 않음'),('방광 내 약물 주입','약제·주입일·별도 절제 여부','주입을 새로운 절제술로 세지 않음')],
focus='1종·3종 예시는 병리와 수술 목적의 조건을 포함합니다',
detail='이 글의 예시 약관은 악성신생물 내시경 수술을 3종으로 두며, 제자리암·경계성종양 수술은 일반 질병·재해 수술표를 적용하도록 안내합니다. 일반표의 비뇨기 내시경 수술은 88-3항 1종입니다. 따라서 방광종양이라는 말만으로 모두 3종 또는 1종이라고 할 수 없습니다. 해당 약관의 암 분류·수술 정의·반복수술 조건을 병리·수술 기록에 대조하세요. 건강보험 급여 여부는 이 종수와 별개의 정보입니다.',
example='첫 절제 후 추가 절제를 다른 날 받았다고 가정하겠습니다. 두 날짜의 실제 시행 행위와 최종 진단을 기록하고 반복수술 단위를 확인합니다. 추적 방광경이나 BCG 주입일을 또 한 번의 TURBT로 입력하지 않으며, 서로 다른 날이라는 이유만으로 두 건 지급을 계산하지 않습니다.',
related=[('urethral-stricture-urethrotomy-claim-documents','요도협착 절개술과 구분'),('third-tier-surgery-classification','3종 수술 예시와 조건')])]

UPDATES={
'ercp':('ERCP 수술비 몇 종? 담관결석 제거·검사와 청구서류','치료 목적의 ERCP는 담관결석 제거 등 실제 행위를 확인한 뒤 내시경 수술 항목에 대조합니다. 이 글의 일반 수술표 예시는 복부장기 내시경 2종이지만, 조영 검사나 약물 주입만 시행한 경우를 자동 포함하지 않습니다.','ERCP 2종 예시는 치료 행위를 먼저 확인합니다',[('조영 검사만 시행','관찰·조영과 진단','치료 수술 정의와 구분'),('내시경으로 결석 제거','절개·제거 등 실제 시행 기록','88-2항 2종 예시와 사용 지침'),('스텐트·배액관 관련 행위','삽입·교환·제거의 정확한 기록','검사·처치인지 치료 수술인지 별도 대조')], 'ERCP 후 며칠 뒤 담낭절제를 받았다면 두 날짜의 행위와 접근 방식을 각각 기록합니다. 두 행위가 있다는 사실과 두 번 지급된다는 결론은 다르므로 동시·반복수술 조항을 확인하세요.'),
'retinal-detachment-surgery-benefit':('망막박리 수술비 몇 종? 유리체절제·재수술 청구서류','망막박리 수술은 이 글의 약관 예시에서 2종이며 수술 개시일부터 60일 내 반복수술을 한 번으로 보는 조건이 있습니다. 실제 시행한 수술과 좌우 눈·날짜를 기록하고 내 계약의 반복·동시수술 조항을 함께 확인합니다.','망막박리 2종과 반복 규정의 적용 범위',[('망막박리 치료 수술','공막돌륭·유리체절제 등 실제 행위','72항 2종과 해당 수술 정의'),('같은 치료의 재수술','첫 수술일·이후 수술일·좌우 눈','60일 규정과 다른 지급 제한 함께 확인'),('가스·실리콘 관련 후속 행위','주입·제거와 실제 추가 수술 기록','모두 새 망막박리 수술이라고 계산하지 않음')], '첫 수술 뒤 외래에서 관찰만 받은 날과 재수술을 받은 날을 나눠 기록합니다. 같은 병원에 방문했다는 사실만으로 수술 횟수를 늘리지 않습니다. 60일은 모든 보험의 공통 재청구 간격이 아닙니다.'),
'thyroid-surgery-benefit':('갑상선 수술비 몇 종? 절제술·고주파와 암 수술표 비교','갑상선 관혈수술은 이 글의 일반 수술표 예시에서 3종입니다. 고주파 치료·검사와는 행위가 다르며, 갑상선암 수술은 해당 약관의 암 분류와 악성종양 수술 정의를 별도로 확인해야 합니다.','갑상선 3종 예시와 암 진단비를 구분하세요',[('관혈적 갑상선 절제','부분·전절제와 실제 접근','57항 3종·수술 정의'),('고주파 치료','시술 행위와 전극·비용 자료','관혈 절제 항목을 그대로 적용하지 않음'),('악성으로 확인된 절제','최종 병리·수술 목적','해당 계약의 암 분류와 근치수술 정의')], '양성 결절로 안내받고 절제한 뒤 최종 병리가 달라졌다면 실제 진단서와 병리 결과를 기준으로 질문합니다. 갑상선암 진단비가 유사암으로 안내됐다는 사실만으로 종수술비의 종수까지 같은 방식으로 결정하지 않습니다.'),
'cataract-surgery-benefit':('백내장 수술비 몇 종? 1종 예시·양안 수술과 청구서류','백내장·수정체 관혈수술은 이 글의 1~5종 약관 예시에서 1종입니다. 인공수정체 종류나 병원비가 높다고 종수가 올라가지는 않으며 양쪽 눈의 지급 횟수는 별도 약관 조건을 확인합니다.','백내장 1종과 실손 비용 심사는 다른 항목입니다',[('백내장 제거·인공수정체 삽입','수술명·좌우 눈·실제 날짜','71항 1종 예시와 수술 정의'),('다초점·단초점 렌즈','렌즈 종류·비용의 항목 구분','렌즈 가격을 종수로 바꾸지 않음'),('양안 또는 날짜가 다른 수술','각 눈의 시행 기록','같은 날·서로 다른 날 지급 단위 대조')], '한쪽 눈 수술비를 받은 뒤 반대 눈 수술을 했다면 좌우와 날짜를 확인하고 해당 특약의 지급 단위를 묻습니다. 실손에서 특정 비용이 제외됐다고 정액 수술비도 모두 제외됐다고 판단하지 않습니다.'),
'carpal-tunnel-surgery-benefit':('손목터널증후군 수술비, 감압술·주사와 청구서류 구분','손목터널증후군 수술비는 신경 압박을 풀기 위해 실제로 감압·유리 수술을 했는지 확인합니다. 신경차단 주사는 수술과 같은 행위가 아니며 내시경·절개 방식과 해당 약관의 수술 정의를 함께 대조해야 합니다.','감압술과 신경차단술 기록을 나누세요',[('수근관 감압·유리술','실제 절개·해리 행위와 방법','정확한 항목과 수술 정의 문의'),('신경차단·주사','약물 주입·신경 차단 시행','예시 약관의 신경 BLOCK 제외'),('검사·보조기 치료','근전도 등 검사와 보존 치료','검사를 수술로 입력하지 않음')], '수술 전 신경차단 주사를 받았고 이후 감압술을 했다면 두 치료의 날짜·행위명을 나눕니다. 손목이라는 부위만으로 신경 관혈수술 2종을 확정하지 않고 실제 수술 방법과 적용 항목을 보험사에 확인합니다.')}

def backup(path):
 p=OUT/'before'/path;p.parent.mkdir(parents=True,exist_ok=True)
 if not p.exists():shutil.copy2(ROOT/path,p)

def run():
 assert not any((ROOT/f'surgery-benefit/{p["slug"]}.html').exists() for p in POSTS),'Batch started: do not replay.'
 for slug,(title,lead,heading,rows,note) in UPDATES.items():
  path=f'surgery-benefit/{slug}.html';backup(path);s=BeautifulSoup((ROOT/path).read_text('utf8'),'html.parser');d.prev.metadata(s,title,title+'의 예시 약관·기록 비교와 청구 전 준비를 안내합니다.')
  for t in s.select('script[type="application/ld+json"]'):
   t.string=re.sub(r'"dateModified"\s*:\s*"[^"]+"','"dateModified":"'+DATE+'"',t.string or t.get_text())
  q=s.main.select_one('.lead')
  if not q:q=s.new_tag('p',attrs={'class':'lead'});s.h1.insert_after(q)
  q.clear();q.append(BeautifulSoup(lead,'html.parser'))
  extra='<p>'+d.e.SCOPE+'</p>'+T(['실제 기록','확인할 사실','보험 기준'],rows)+'<p><strong>기록 정리 예시:</strong> '+note+'</p><p>위 상황은 실제 지급 사례가 아닌 설명용 가정입니다.</p>'+d.button(d.e.PDF,'ABL생명 2023년 11월판 예시 약관')+d.button(d.prev.CLAIMS,'보험사 공식 청구서류 안내')
  q.insert_after(BeautifulSoup(S('direct-answer-20261218',heading,extra),'html.parser'))
  for details in s.main.select('details'):
   summ=details.find('summary')
   if summ and ('몇 종' in summ.get_text() or '몇종' in summ.get_text()):
    for x in list(details.contents):
     if x!=summ:x.extract()
    details.append(BeautifulSoup('<p>'+lead+'</p>','html.parser'))
  (ROOT/path).write_text(str(s),encoding='utf8')
 for p in POSTS:
  content=d.body(p)
  if p['key']=='parotid':content=content.replace(d.SOURCE+'0','https://child.snuh.org/health/nMedInfo/nView.do?medid=AA000778').replace('서울아산병원 수술 안내','서울대학교병원 침샘종양 안내')
  d.e.write_page('surgery-benefit/'+p['slug']+'.html',p['title'],p['title']+'의 실제 방법·약관 예시·청구 자료를 비교합니다.',p['lead'],content,new=True,thumb='/assets/images/'+p['slug']+'-thumb-20261218.webp',bodyimgs=['/assets/images/third-tier-surgery-classification-policy.webp','/assets/images/second-tier-surgery-benefit-records.webp'])
 parents={'surgery-benefit/fourth-tier-surgery-classification.html':[POSTS[0]],'surgery-benefit/third-tier-surgery-classification.html':[POSTS[1],POSTS[3]],'surgery-benefit/second-tier-surgery-benefit.html':[POSTS[2]],'cancers/bladder-cancer.html':[POSTS[4]],'cancers/pancreatic-cancer.html':[POSTS[0]],'claims/salivary-stone-surgery-claim-documents.html':[POSTS[3]]}
 for path,posts in parents.items():
  backup(path);s=BeautifulSoup((ROOT/path).read_text('utf8'),'html.parser');b=BeautifulSoup(S('related-procedures-20261218','実際の手術名から確認する資料'.replace('実際の手術名から確認する資料','수술명별 청구 자료 확인'),L([('/surgery-benefit/'+p['slug'],p['title']) for p in posts])),'html.parser');cta=s.main.select_one('.kakao-inquiry-cta');cta.insert_before(b) if cta else s.main.append(b);(ROOT/path).write_text(str(s),encoding='utf8')
 path='surgery-benefit/index.html';backup(path);s=BeautifulSoup((ROOT/path).read_text('utf8'),'html.parser');s.main.append(BeautifulSoup(S('published-20261218','장기·혈관 수술의 기록과 보험 서류',L([('/surgery-benefit/'+p['slug'],p['title']) for p in POSTS])),'html.parser'));(ROOT/path).write_text(str(s),encoding='utf8')
 change={'new':['surgery-benefit/'+p['slug']+'.html' for p in POSTS],'improved':['surgery-benefit/'+x+'.html' for x in UPDATES],'internal_link_updates':list(parents),'listing':path}
 xml=(ROOT/'sitemap.xml').read_text('utf8')
 for path in change['new']+change['improved']+list(parents):
  u=d.e.BASE+'/'+path[:-5];pat=r'<url>\s*<loc>'+re.escape(u)+r'</loc>.*?</url>';m=re.search(pat,xml,re.S);entry=f'<url><loc>{u}</loc><lastmod>{DATE}</lastmod></url>';xml=xml[:m.start()]+entry+xml[m.end():] if m else xml.replace('</urlset>',entry+'\n</urlset>')
 (ROOT/'sitemap.xml').write_text(xml,encoding='utf8');(OUT/'changed.json').write_text(json.dumps(change,ensure_ascii=False,indent=2),encoding='utf8')

if __name__=='__main__':run()
