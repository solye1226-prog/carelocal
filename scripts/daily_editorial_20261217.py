"""Carelocal December 17; resume only from report, never replay completed publication."""
from pathlib import Path
from bs4 import BeautifulSoup
import json,re,shutil
import editorial_resume_20261214 as e
import daily_editorial_20261216 as prev
ROOT=e.ROOT; OUT=ROOT/'docs/daily-editorial-2026-12-17'; DATE='2026-12-17'
e.OUT=OUT;e.DATE=DATE
T=e.table;S=e.section;L=e.links
SOURCE='https://www.amc.seoul.kr/asan/healthinfo/management/managementDetail.do?managementId='
POSTS=[
dict(key='adrenal',slug='adrenalectomy-surgery-benefit-documents',title='부신절제술 수술비 몇 종? 복강경·개복과 병리결과 확인',source=442,
lead='부신절제술은 확인한 1~5종 약관 예시에서 4종 항목입니다. 다만 악성종양 근치수술은 별도 수술표를 확인하며, 로봇·후복막이라는 말만으로 적용 종수를 확정하지 않습니다.',
intro='부신을 제거하는 수술은 신장절제술과 다른 수술입니다. 서울아산병원은 부신절제의 개복·복강경 방법을 안내합니다. 진단서에 부신 종양이 적혀 있어도 그 자체로 신장암 수술을 받았다는 의미는 아닙니다.',
rows=[('부신절제','좌우 부위·절제 행위·접근 방법','예시 58항 4종과 수술 정의'),('복강경·로봇','사용 장비와 실제 접근을 따로 기록','복강경 주석과 실제 수술 방법'),('최종 악성 병리','병리 진단과 근치 목적의 수술인지','악성종양 수술표·사용 지침')],
focus='후복막·로봇 수술은 부위와 방법을 나눠 읽습니다',
detail='배 앞쪽 접근인지 등쪽 후복막 접근인지, 복강경이나 로봇을 사용했는지 수술기록에서 확인합니다. 이 글의 약관은 부신절제 58항과 복강경·흉강경 주석을 두지만 모든 후복막 로봇 수술을 어떤 항목에 넣을지 이 표현 하나로 결론내릴 수는 없습니다. 보험사에 실제 접근 기록을 제시하고 적용한 조항을 요청하세요. 병리 결과는 종양 성격의 근거이고 접근 방식의 근거를 대신하지 않습니다.',
example='수술확인서에는 오른쪽 부신절제, 비용 자료에는 로봇 장비가 적혀 있다고 가정하겠습니다. 로봇 비용을 보험 종수로 바꾸어 읽는 대신 수술기록의 접근 방법과 최종 병리 결과를 나눠 확인합니다. 악성으로 확인됐다면 해당 암 수술 담보의 정의와 근치수술 조건을 별도로 질문합니다.',
related=[('fourth-tier-surgery-classification','4종 장기 수술 예시'),('fifth-tier-surgery-classification','5종 암 수술 예외')]),
dict(key='thymus',slug='thymectomy-surgery-benefit-documents',title='흉선절제술 수술비 몇 종? 중증근무력증·흉선종 청구서류',source=479,
lead='흉선절제술은 중증근무력증 치료 목적과 흉선 종양 제거 목적을 구분해 청구 자료를 준비합니다. 확인한 약관 예시는 개흉을 동반한 흉선 절제를 4종으로 두며, 흉강경 주석과 악성종양 수술표도 함께 대조해야 합니다.',
intro='흉선은 가슴샘이라고도 부릅니다. 서울아산병원의 가슴샘절제술 안내는 중증근무력증과 흉선 종양을 수술의 관련 질환으로 설명합니다. 가슴 수술이라는 이유로 심장 내부 수술과 같은 항목에 넣지 않습니다.',
rows=[('중증근무력증 치료','흉선 절제 사실과 수술 목적','종양이 없다고 수술 사실을 제외하지 않음'),('흉선종·흉선암','최종 진단·절제 범위·병리','이름에 종양이 있다고 모두 암으로 단정하지 않음'),('개흉·흉강경','실제 접근과 절제 부위','예시 21항 4종·흉강경 주석 확인')],
focus='중증근무력증 진단비와 수술비는 서류가 다를 수 있습니다',
detail='수술비에서는 무엇을 언제 어떻게 절제했는지가 중심입니다. 별도 진단비 담보가 있다면 그 담보의 확정진단 요건과 보장 질병을 따로 확인합니다. 흉선종이라는 문구만으로 악성종양 근치수술이라고 쓰거나 중증근무력증 진단을 임의로 추가해서는 안 됩니다. 수술 목적은 진료 기록으로, 종양의 성격은 최종 병리·진단 자료로 나누어 보세요.',
example='중증근무력증 치료를 위해 흉선을 절제했고 별도의 종양 진단은 없다고 가정하겠습니다. 종양 병리서가 없다는 이유로 보험 청구를 포기하기 전에 수술확인 자료와 해당 특약의 지급 요건부터 확인합니다. 반대로 흉선종을 제거했다면 실제 병리 결과를 확인한 후 암 관련 담보를 검토합니다.',
related=[('fourth-tier-surgery-classification','4종 흉부 수술 예시'),('fifth-tier-surgery-classification','악성종양 수술 분류')]),
dict(key='prostate',slug='radical-prostatectomy-cancer-claim-documents',title='전립선암 수술비 청구서류, 근치적 전립선절제술·로봇 수술',source=450,
lead='전립선암 근치적 절제 후에는 정확한 수술명·접근 방식과 최종 병리 결과를 함께 확인합니다. 전립선비대증에 시행한 경요도 절제와는 치료 목적·절제 범위가 달라 같은 보험 분류를 그대로 가져오면 안 됩니다.',
intro='서울아산병원의 전립선절제술 안내는 경요도 절제와 근치적 절제를 구분합니다. 근치적 전립선절제는 전립선과 주변 조직을 제거하고 연결 부위를 재건하는 수술로 설명됩니다. 구체적 범위는 개인의 수술기록을 우선합니다.',
rows=[('근치적 전립선절제','전립선·주변 조직의 실제 절제 범위','악성종양 근치수술 정의와 분류'),('전립선비대증 경요도 절제','요도를 통한 절제 행위·진단','전립선암 근치적 절제와 다른 행위'),('로봇 수술','장비명·접근·실제 절제 행위','장비 사용료와 정액 수술비를 분리')],
focus='로봇 비용 청구와 암 수술비는 계산 출발점이 다릅니다',
detail='실손의료비를 청구하면 실제 부담한 비용과 급여·비급여 항목, 가입한 실손 약관의 보상 범위를 봅니다. 정액 암 수술비나 종수술비는 해당 특약의 수술 정의·분류·지급 횟수를 확인합니다. 이 글의 예시 약관은 관혈적 악성종양 근치수술을 5종으로 두지만 모든 로봇 전립선절제에 자동 적용하는 표가 아닙니다. 실제 수술 목적·방식과 내 계약의 암 분류 및 제외 규정을 확인하세요.',
example='퇴원 때 수술확인서를 받았지만 병리 결과지는 아직 발급받지 않았다고 가정하겠습니다. 먼저 수술 담보와 암 진단 담보 각각에 필요한 자료를 보험사에 물은 뒤 부족한 병리·진단 자료를 추가합니다. 비용 영수증에 로봇이라는 항목이 있다는 이유로 암 진단이나 종수를 확정하지 않습니다.',
related=[('bph-surgery-benefit','전립선비대증 수술비와 구분'),('fifth-tier-surgery-classification','5종 암 수술 예시')]),
dict(key='urethra',slug='urethral-stricture-urethrotomy-claim-documents',title='요도협착 수술비 청구서류, 내요도절개술·요도성형술 차이',source=449,
lead='요도협착 수술비는 내시경으로 좁아진 곳을 절개했는지, 요도성형술을 했는지부터 구분합니다. 예시 약관의 요도 관혈수술 2종에는 경요도 조작 제외 조건이 있어, 내시경 절개에 2종을 그대로 붙이면 안 됩니다.',
intro='요도는 방광에서 몸 밖으로 소변이 나오는 통로로 신장과 방광을 잇는 요관과 다릅니다. 서울아산병원은 내시경 칼을 이용한 요도절개와 협착이 심하거나 재발했을 때 고려하는 요도성형을 구분해 설명합니다.',
rows=[('내요도절개술','내시경으로 협착 부분을 절개','비뇨기 내시경 수술 항목·정의 대조'),('요도성형술','재건 부위·절제·문합 또는 이식 등 실제 방법','관혈 항목·제외 조건과 기록 대조'),('도뇨관 삽입·제거','카테터 처치인지 협착 교정 수술인지','처치를 본 수술과 자동으로 동일시하지 않음')],
focus='2종 관혈수술과 1종 내시경 예시가 갈리는 지점',
detail='이 예시 약관의 46항은 요도 관혈수술 2종이며 경요도 조작을 제외합니다. 88-3항은 비뇨·생식기의 내시경·경피적 수술 1종과 반복수술 규정을 둡니다. 따라서 요도협착이라는 진단명이 같아도 실제 행위를 어느 항목에 대조할지 달라질 수 있습니다. 요도확장이나 카테터 처치까지 모두 이 두 수술 중 하나로 바꾸어 부르지 말고 실제 기록과 수술 정의를 확인하세요.',
example='첫날 내요도절개를 받고 이후 도뇨관을 제거했다고 가정하겠습니다. 두 날짜를 각각 기록하되 도뇨관 제거를 새로운 절개술로 적지 않습니다. 다시 협착 교정 수술을 했다면 처음 치료일·재수술일과 해당 특약의 반복 지급 단위를 따로 확인합니다.',
related=[('ureteroscopy','요로결석 요관경 수술과 구분'),('second-tier-surgery-benefit','2종 관혈수술 조건')]),
dict(key='fistula',slug='dialysis-av-fistula-surgery-claim-documents',title='동정맥루 수술비 청구서류, 투석혈관 조성술·재수술 구분',source=393,
lead='동정맥루 조성술은 혈액투석에 사용할 혈관 통로를 만드는 수술입니다. 실제 투석을 받은 기록과 수술 기록을 따로 준비하고, 처음 조성한 수술·나중의 혈관 교정·투석 카테터 처치를 구분해야 합니다.',
intro='서울아산병원은 동맥과 정맥을 연결하거나 인조혈관을 이용해 투석 통로를 만드는 방법을 안내합니다. 조성술을 받았다는 사실만으로 실제 첫 투석일이 같다고 볼 수는 없습니다.',
rows=[('자가혈관 동정맥루 조성','연결한 부위·방법·수술일','수술 담보의 정의와 혈관 수술 항목'),('인조혈관 이용 조성','사용한 혈관과 실제 조성 행위','재료 사용료와 수술비 지급 기준 분리'),('후속 혈관 교정·카테터','정확한 행위와 시행일','최초 조성술·투석 시행 횟수와 구분')],
focus='만성신부전 진단 담보와 투석혈관 수술비를 나눠 문의하세요',
detail='만성신부전 관련 담보는 가입 여부와 약관에서 정한 진단·치료 조건을 먼저 확인합니다. 동정맥루 조성일만으로 투석 개시일이나 별도 진단 담보의 조건이 충족됐다고 쓰지 않습니다. 반대로 투석을 여러 번 받았다는 이유로 조성술 수술비도 매번 청구하는 것은 아닙니다. 이 글에서는 개별 계약과 일치하는 혈관 수술 종수를 확인하지 않았으므로 공통 종수를 제시하지 않습니다. 적용 항목을 문의할 때는 실제 조성술명·부위·방식이 필요합니다.',
example='팔에 동정맥루를 만든 날짜와 실제 투석을 시작한 날짜가 다르다고 가정하겠습니다. 수술비 문의에는 조성술 자료를, 투석을 요건으로 하는 담보 문의에는 최초 투석일과 해당 치료 자료를 각각 확인합니다. 이후 혈관 교정이 생기면 처음 수술의 단순 후속 방문인지 별도 행위인지 기록으로 구분합니다.',
related=[('surgery-code-insurance-guide','진단코드·행위코드·종수의 차이'),('disease-vs-type-surgery-benefit','질병수술비와 종수술비 차이')])]

def button(url,text):return f'<p><a class="button" href="{url}" target="_blank" rel="noopener">{text}</a></p>'
def backup(path):
 p=OUT/'before'/path;p.parent.mkdir(parents=True,exist_ok=True)
 if not p.exists():shutil.copy2(ROOT/path,p)

def body(p):
 h=S('procedure','수술확인서에서 먼저 구분할 내용','<p>'+p['intro']+'</p>'+button(SOURCE+str(p['source']),'서울아산병원 수술 안내'))
 h+=S('comparison','수술·처치를 나누는 기록 비교표',T(['행위','확인할 기록','보험에서 볼 내용'],p['rows']))+'{{IMAGE1}}'
 h+=S('policy',p['focus'],'<p>'+p['detail']+'</p><p>'+e.SCOPE+'</p>'+button(e.PDF,'분류 예시의 공식 약관 원문'))
 h+=S('documents','청구서류: 기본 확인과 추가 요청을 구분하세요','<p>정액 수술비 청구에는 진단명·정확한 수술명·수술일을 확인할 자료가 중심입니다. 라이나손해보험 공식 안내는 이러한 내용을 포함한 진단서 또는 수술확인서를 선택 자료로 안내합니다. 모든 회사에 같은 서류를 모두 내야 한다는 뜻은 아닙니다.</p>'+T(['준비 단계','자료','확인할 사항'],[('계약 조회','증권·가입 당시 적용 약관','담보명·가입금액·수술 정의·지급 단위'),('수술 사실 확인','보험사가 인정하는 수술확인서 또는 진단서','확정 진단·수술명·수술일'),('추가 확인 요청 후','필요한 수술기록·시술기록·병리 결과','부족한 방법·범위·진단을 확인할 부분만'),('실손도 청구할 때','진료비 영수증·세부내역서','실제 부담 비용·급여·비급여 구분')])+button(prev.CLAIMS,'보험사 공식 구비서류 안내')+'<p>진단서와 수술확인서를 무조건 동시에 발급받기 전에 기존 자료로 접수 가능한지 묻습니다. 추가 서류는 대상 날짜·필요한 범위·원본 여부를 확인한 뒤 준비하세요.</p>')
 h+=S('example','서류를 나누어 보는 가상 예시','<p>'+p['example']+'</p><p>실제 환자나 보험금 지급 사례가 아닌 이해를 위한 가정입니다.</p>')+'{{IMAGE2}}'
 h+=S('action','접수 전에 할 일','<ol><li>가입 보험사와 정확한 수술·진단 담보명을 확인합니다.</li><li>실제 진단명·수술명·방법·날짜를 서류대로 기록합니다.</li><li>해당 약관의 일반 수술표·암 수술표·제외 및 반복수술 규정을 대조합니다.</li><li>추가 자료가 필요하면 보험사가 어떤 사실을 확인하려는지 먼저 묻습니다.</li><li>공식 앱·홈페이지로 제출하고 접수번호와 보완 요청을 보관합니다.</li></ol><blockquote>제 수술명은 __, 방법은 __, 날짜는 __입니다. 제 계약에서 적용할 항목과 주석, 필요한 추가 서류 및 지급 횟수 기준을 알려주세요.</blockquote>')
 h+=S('related','함께 확인할 수술·서류 안내',L([('/surgery-benefit/'+a,b) for a,b in p['related']]+[('/claims/surgery-claim-documents','수술확인서·수술기록지 준비')]))
 return h

IMPROVE={
'mammotome-surgery-benefit':('맘모톰 수술비 몇 종? 치료 목적·조직검사와 청구서류','치료 목적의 맘모톰은 이 글의 1~5종 약관 예시에서 기타 유방수술 1종 항목에 포함됩니다. 모든 조직검사에 적용되는 결론은 아니며 실제 절제 행위·목적과 본인 계약의 수술 정의를 확인해야 합니다.', '맘모톰 1종 예시와 60일 조건', '<p>'+e.SCOPE+'</p>'+T(['기록','이 예시에서 확인','오해하기 쉬운 부분'],[('치료 목적 맘모톰','4항 기타 유방수술 1종','검사 목적의 모든 바늘 생검과 같지 않음'),('같은 치료의 반복','수술 개시일부터 60일 내 2회 이상을 1회로 보는 조건','모든 보험의 공통 재청구 기간이 아님'),('병리 결과','최종 진단과 절제 목적을 따로 확인','양성 결과라는 이유만으로 시행 행위를 지우지 않음')])+'<p><strong>가상 예시:</strong> 확인서에는 진공보조 유방 병변 절제, 결과지에는 양성이라고 적혀 있다고 가정하겠습니다. 양성이라는 말만으로 수술비가 제외되거나 암 수술로 인정되는 것은 아닙니다. 실제 치료 목적·절제 행위와 약관의 4항 및 반복 조건을 대조합니다.</p>'),
'fracture-hardware-removal-benefit':('골절 핀·금속판 제거 수술비, 내고정물 제거 제외 조항 확인','핀·금속판 제거는 첫 골절 고정과 별도 행위이지만, 이 글의 약관 예시는 근골 수술표에서 내고정물 제거를 제외합니다. 다른 상해수술비까지 모두 제외된다는 뜻은 아니므로 담보별 조항을 따로 확인해야 합니다.','핀 제거에서 먼저 찾을 명시적 제외 문구','<p>'+e.SCOPE+'</p><p>이 예시의 근골 수술 구분에는 발정술 등 내고정물 제거술 제외가 명시되어 있습니다. 첫 골절 고정 때 적용한 뼈·관절 수술 항목을 제거 수술에 그대로 쓰지 않습니다. 해당 종수술비의 제외와 다른 정액 상해수술비의 정의는 각각 대조해야 합니다.</p>'+T(['행위','날짜별 기록','확인할 계약'],[('골절 정복·고정','처음 수술명·부위·날짜','골절·상해·종수술비 각각의 요건'),('내고정물 제거','실제 제거물·제거 행위·날짜','제거 제외 문구·동일 사고 제한'),('동시에 시행한 다른 치료','절제·이식 등 실제 추가 행위','단순 제거와 구분되는지, 동시수술 조항')])+'<p><strong>가상 예시:</strong> 최초 금속판 고정은 지급됐지만 나중의 제거는 종수술비에서 제외 안내를 받았다고 가정하겠습니다. 제거 제외 조항의 근거를 확인하고, 별도로 가입한 상해수술비도 검토했는지 묻습니다. 첫 지급 이력만으로 두 번째 지급을 확정하지 않습니다.</p>'),
'vocal-polyp-surgery-benefit':('성대폴립 수술비 몇 종? 후두미세수술·내시경과 청구서류','성대폴립 제거는 후두 관혈 절제와 내시경 수술을 구분해야 합니다. 확인한 약관 예시에는 후두 관혈적 절제 3종과 후두 내시경·경피적 수술 2종이 따로 있어, 후두미세수술이라는 이름만으로 3종을 정하지 않습니다.','후두 관혈 3종과 내시경 2종 예시의 차이','<p>'+e.SCOPE+'</p>'+T(['실제 기록','이 예시의 대조 항목','추가 확인'],[('후두 관혈적 절제','16항 3종','접근과 절제 행위가 조건에 맞는지'),('후두 내시경 치료 수술','88-2항 2종','수술 정의·반복 조건 충족 여부'),('검사만 시행','치료 수술과 구분','관찰·생검·절제가 실제로 무엇인지')])+'<p><strong>가상 예시:</strong> 서류에는 후두미세수술만 있고 접근 방식이 빠져 있다고 가정하겠습니다. 인터넷의 2종 또는 3종 사례를 골라 붙이는 대신 실제로 병변을 제거한 방법을 확인해 해당 항목과 대조합니다. 레이저는 장비 정보이며 접근 방식과 같은 뜻이 아닙니다.</p>'),
'injury-surgery-classification':('상해 수술분류표 1~5종, 골절·인대 수술과 핀 제거 차이','상해수술비와 상해 종수술비는 가입한 담보명부터 구분합니다. 골절 고정·인대 봉합·핀 제거는 같은 사고에서 시행돼도 실제 행위와 분류표의 제외 규정이 달라 같은 종수를 적용할 수 없습니다.','골절·인대·핀 제거를 같은 행으로 묶지 마세요',T(['상황','확인할 실제 행위','분류표를 찾는 순서'],[('골절 고정','정복·고정, 뼈와 관절 부위','해당 부위 수술 항목·제외'),('인대 파열','봉합·재건 및 이식 행위','인대·힘줄 항목과 추가 행위'),('핀·금속판 제거','내고정물 제거만 했는지','명시적 제외와 다른 담보 정의')])+'<p>일반 질병·재해 표의 예시 숫자를 별도의 상해 1~5종 특약에 자동 이식하지 않습니다. 본인 계약의 별표와 보장 대상을 먼저 확인하세요.</p><p><strong>가상 예시:</strong> 골절 고정 뒤 인대 재건과 나중의 핀 제거가 있었다면 세 행위의 날짜·부위·기록을 분리합니다. 사고가 하나라는 사실과 세 번 지급된다는 결론은 다릅니다. 각 담보의 동시수술·동일 사고·제거 제외 문구를 질문하세요.</p>'),
'surgery-code-insurance-guide':('수술코드 조회 방법, 질병코드·행위코드·보험 종수 차이','수술코드를 찾을 때는 진단서의 질병분류기호와 병원에서 시행한 의료행위의 코드를 구분해야 합니다. 보험의 1~5종은 계약의 분류표이므로 어느 코드 하나만으로 자동 변환되지 않습니다.','병원에서 어떤 코드인지 먼저 확인하세요',T(['자료','표시하는 내용','조회 뒤 할 일'],[('진단서의 질병분류기호','어떤 질환으로 진단됐는지','진단명·적용 분류를 확인'),('진료비 내역의 행위 항목','어떤 검사·치료가 청구됐는지','병원에 실제 행위명과 코드 체계를 문의'),('보험 수술분류표 항목','해당 계약이 정한 수술 분류','실제 행위·방법을 항목·주석에 대조')])+'<p><strong>가상 예시:</strong> 진단서에는 골절 코드가 있고 내역서에는 고정 관련 항목이 있다고 가정하겠습니다. 골절 진단명만으로 수술 방식이나 종수가 확정되지는 않습니다. 수술확인서의 실제 부위·행위·날짜와 보험사의 적용 항목을 연결해 확인합니다.</p><ol><li>궁금한 코드가 어느 문서에 있는지 확인합니다.</li><li>병원에 코드의 체계·정확한 행위명을 묻습니다.</li><li>보험사에 본인 약관의 적용 항목과 주석을 요청합니다.</li></ol>')}

def run():
 assert not any((ROOT/f'surgery-benefit/{p["slug"]}.html').exists() for p in POSTS),'Already started: resume without replay.'
 for slug,(title,lead,heading,extra) in IMPROVE.items():
  path=f'surgery-benefit/{slug}.html';backup(path);s=BeautifulSoup((ROOT/path).read_text('utf8'),'html.parser')
  prev.metadata(s,title,title+'의 기록 비교와 공식 근거, 청구 전 확인 순서를 정리합니다.')
  q=s.main.select_one('.lead')
  if not q:q=s.new_tag('p',attrs={'class':'lead'});s.h1.insert_after(q)
  q.clear();q.append(BeautifulSoup(lead,'html.parser'))
  q.insert_after(BeautifulSoup(S('practical-answer-20261217',heading,extra+button(e.PDF,'ABL생명 2023년 11월판 분류 예시')+button(prev.CLAIMS,'보험사 공식 청구서류')),'html.parser'))
  # Replace obsolete broad FAQ responses with the new concrete scope.
  for det in s.main.select('details'):
   summary=det.find('summary')
   if summary and ('몇 종' in summary.get_text() or '금속판 제거는' in summary.get_text()):
    for el in list(det.contents):
     if el!=summary:el.extract()
    det.append(BeautifulSoup('<p>'+lead+'</p>','html.parser'))
  (ROOT/path).write_text(str(s),encoding='utf8')
 for p in POSTS:
  e.write_page('surgery-benefit/'+p['slug']+'.html',p['title'],p['title']+'의 실제 행위 비교와 필요서류, 보험 분류 확인 순서를 안내합니다.',p['lead'],body(p),new=True,thumb='/assets/images/'+p['slug']+'-thumb-20261217.webp',bodyimgs=['/assets/images/third-tier-surgery-classification-policy.webp','/assets/images/second-tier-surgery-benefit-records.webp'])
 parents={'fourth-tier-surgery-classification':POSTS[:2],'fifth-tier-surgery-classification':[POSTS[2]],'bph-surgery-benefit':POSTS[2:4],'ureteroscopy':[POSTS[3]],'surgery-code-insurance-guide':[POSTS[4]]}
 for slug,posts in parents.items():
  path='surgery-benefit/'+slug+'.html';backup(path);s=BeautifulSoup((ROOT/path).read_text('utf8'),'html.parser')
  block=BeautifulSoup(S('linked-records-20261217','수술명별로 확인하는 청구 자료',L([('/surgery-benefit/'+p['slug'],p['title']) for p in posts])),'html.parser')
  cta=s.main.select_one('.kakao-inquiry-cta');cta.insert_before(block) if cta else s.main.append(block)
  (ROOT/path).write_text(str(s),encoding='utf8')
 path='surgery-benefit/index.html';backup(path);s=BeautifulSoup((ROOT/path).read_text('utf8'),'html.parser');s.main.append(BeautifulSoup(S('published-20261217','수술 목적·방법별 청구 안내',L([('/surgery-benefit/'+p['slug'],p['title']) for p in POSTS])),'html.parser'));(ROOT/path).write_text(str(s),encoding='utf8')
 changed={'new':['surgery-benefit/'+p['slug']+'.html' for p in POSTS],'improved':['surgery-benefit/'+x+'.html' for x in IMPROVE],'internal_link_updates':['surgery-benefit/'+x+'.html' for x in parents if x not in IMPROVE],'listing':path}
 xml=(ROOT/'sitemap.xml').read_text('utf8')
 for path in changed['new']+changed['improved']+changed['internal_link_updates']:
  u=e.BASE+'/'+path[:-5];pat=r'<url>\s*<loc>'+re.escape(u)+r'</loc>.*?</url>';match=re.search(pat,xml,re.S)
  entry=f'<url><loc>{u}</loc><lastmod>{DATE}</lastmod></url>'
  xml=xml[:match.start()]+entry+xml[match.end():] if match else xml.replace('</urlset>',entry+'\n</urlset>')
 (ROOT/'sitemap.xml').write_text(xml,encoding='utf8');(OUT/'changed.json').write_text(json.dumps(changed,ensure_ascii=False,indent=2),encoding='utf8')

if __name__=='__main__':run()
