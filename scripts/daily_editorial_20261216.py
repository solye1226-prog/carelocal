"""December 16: five distinct surgery guides, five substantive revisions."""
from pathlib import Path
from bs4 import BeautifulSoup
import json, re, shutil
import editorial_resume_20261214 as e

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'docs/daily-editorial-2026-12-16'
DATE='2026-12-16'
e.OUT=OUT;e.DATE=DATE
table=e.table;section=e.section;links=e.links
CLAIMS='https://www.chubb.com/kr-kr/claims-service/claims-documents-forms.html'
SOURCE_ROOT='https://www.amc.seoul.kr/asan/healthinfo/management/managementDetail.do?managementId='
SCOPE=e.SCOPE

POSTS=[
dict(key='aneurysm',slug='brain-aneurysm-clipping-coiling-insurance',
title='뇌동맥류 수술비 몇 종? 클립결찰술·코일색전술과 청구서류',
lead='<strong>뇌동맥류 수술비는 개두 후 클립결찰술인지, 혈관 안으로 접근하는 코일색전술인지 나눠 확인해야 합니다.</strong> 이 글에서 대조한 1~5종 약관 예시는 개두를 동반하는 두개내 관혈수술을 5종, 뇌 부위의 내시경·경피적 치료 수술을 3종으로 구분합니다. 실제 시행 방법과 적용 약관이 해당 조건에 맞는지 확인하는 것이 출발점입니다.',
source=SOURCE_ROOT+'248',source_name='서울아산병원 뇌동맥류 결찰술',
intro='클립결찰술은 개두 후 뇌동맥류의 목 부분을 집어 혈류를 차단하는 방법이고, 코일색전술은 혈관 안으로 접근하는 치료입니다. 서울아산병원 안내도 두 방식을 구분합니다. 이름에 수술·시술 중 어떤 단어가 붙었는지만으로 민간보험의 지급 여부를 나누지는 않습니다.',
rows=[('클립결찰술','개두 여부·결찰 부위·수술일','두개내 관혈수술 59항, 개두 조건: 5종 예시'),('코일색전술','혈관 내 접근·치료 목적·실제 행위','뇌의 내시경·경피적 수술 88-1항: 3종 검토 예시'),('뇌혈관조영 검사만 시행','검사인지 실제 치료까지 했는지','카테터를 썼다는 이유로 치료 수술 항목을 적용하지 않음')],
focus_title='파열·비파열과 뇌출혈 진단비는 별도입니다',
focus='<p>뇌동맥류를 치료했다는 사실이 곧 뇌출혈 진단을 뜻하지는 않습니다. 실제 진단과 영상·수술 기록을 확인하고, 뇌혈관질환 진단비·뇌출혈 진단비·수술비를 각각 가입 담보의 정의에 대조해야 합니다. 비파열 동맥류를 예방적으로 치료한 경우에도 수술비와 진단비의 심사 근거는 따로 정리합니다.</p><p>수술 뒤 추적 뇌혈관검사를 받았다고 해서 매번 새로운 색전술을 한 것으로 입력하지 마세요. 검사일·치료일을 구분하면 추가 청구나 반복수술 규정을 문의할 때 혼동을 줄일 수 있습니다.</p>',
example='<p><strong>가상 비교:</strong> A는 개두 후 클립결찰술을, B는 혈관 내 코일색전술을 받았다고 가정하겠습니다. 두 사람의 진단명에 뇌동맥류가 같게 적혀 있어도 수술 방법은 다릅니다. 위 예시 약관에서 두 행위를 같은 항목에 넣기 전에 A의 개두·관혈 기록과 B의 경피적 치료 기록을 따로 대조해야 합니다.</p><p>코일 삽입 후 검사만 받은 날을 또 한 번의 색전술로 세거나, 진단명만 보고 모두 5종이라고 판단하지 않는 것이 이 비교의 목적입니다. 실제 지급 결과를 보여주는 사례는 아닙니다.</p>',
special_docs=[('수술·시술 확인 자료','정확한 치료명, 시행일, 실제 접근 방식'),('진단 자료','파열 여부와 확정 진단명·질병분류기호'),('추가 요청을 받은 경우','수술기록·시술기록·영상 판독 결과 중 보험사가 필요한 범위')],
related=[('/surgery-benefit/fifth-tier-surgery-classification','5종 수술 예시와 제외 조건'),('/surgery-benefit/third-tier-surgery-classification','3종 경피적 수술 예시'),('/claims/surgery-claim-documents','수술확인서·수술기록지 차이')]),
dict(key='valve',slug='heart-valve-replacement-tavi-surgery-benefit',
title='심장판막 수술비 몇 종? 판막치환술·TAVI 청구서류 비교',
lead='<strong>심장판막 수술비는 가슴을 열어 시행한 판막 수술과 카테터로 시행한 TAVI를 구분해 확인합니다.</strong> 확인한 약관 예시에는 개흉을 동반하는 심장 내부 관혈수술 5종과 심장 부위의 내시경·경피적 수술 3종이 따로 있습니다. 판막을 치료했다는 사실만으로 두 방법을 같은 종수로 정하지 않습니다.',
source='https://heart.amc.seoul.kr/asan/depts/heart/K/content.do?menuId=5045',source_name='서울아산병원 경피적 대동맥판막 치환술',
intro='TAVI는 카테터로 대동맥판막 부위에 인공판막을 넣는 치료 방식입니다. 서울아산병원은 혈관을 통한 접근과 환자 조건에 따라 달라지는 접근 방법을 안내합니다. 따라서 서류에 TAVI라는 약어가 있다면 실제 접근 방식과 시행 내용을 함께 확인해야 합니다.',
rows=[('수술적 판막치환·성형','개흉 여부, 수술한 판막, 치환·성형 행위','심장 내부 관혈수술 26항의 개흉 조건: 5종 예시'),('TAVI·TAVR','판막 종류가 아니라 카테터 접근·삽입 행위','심장 부위의 내시경·경피적 수술 88-1항: 3종 검토 예시'),('수술 전 심장초음파·조영 검사','검사와 치료 시행일 구분','검사 비용을 판막 수술 1회로 계산하지 않음')],
focus_title='인공판막 종류와 보험 종수는 다른 정보입니다',
focus='<p>기계판막·조직판막 같은 기기 정보와 관혈·경피적 같은 접근 방식은 서로 다른 항목입니다. 제품 카드에 기계판막이라고 적혀 있다는 이유만으로 종수가 정해지는 것은 아닙니다. 반대로 조직판막이라고 해서 모두 TAVI로 보아서도 안 됩니다.</p><p>보험사에 확인할 때는 판막 이름, 치환인지 성형인지, 실제 접근 방식과 날짜를 함께 전달합니다. 판막 제품 정보는 향후 진료에도 쓰일 수 있으므로 수술 자료와 따로 보관하되 공개 채팅에 개인정보가 있는 원본을 올리지 마세요. 복용약·재검사 계획은 진료팀의 안내를 따릅니다.</p>',
example='<p><strong>가상 예시:</strong> 확인서에는 “대동맥판막 치환”이라고만 적혀 있고 퇴원 안내에는 TAVI라는 표현이 있다고 가정하겠습니다. 먼저 두 서류가 같은 날짜의 같은 치료를 가리키는지, 어떤 방식으로 판막을 넣었는지 확인합니다. 정보가 부족하다고 두 수술을 각각 한 것으로 청구하지 않습니다.</p><p>보험사가 개흉 여부를 더 확인해야 한다면 필요한 시술·수술기록의 범위를 안내받습니다. 판막치환이라는 이름 하나로 5종을 확정하는 대신, 그 분류의 조건을 보여주는 자료를 찾는 예시입니다.</p>',
special_docs=[('수술·시술 확인 자료','판막 부위, 치환·성형명, 시행일'),('접근 방식 자료','수술기록 또는 시술기록에서 개흉·카테터 등 실제 방법'),('기기 관련 자료','제품 정보는 별도 보관. 보험사가 요청한 항목만 제출')],
related=[('/surgery-benefit/fifth-tier-surgery-classification','심장 내부 수술의 5종 예시'),('/surgery-benefit/third-tier-surgery-classification','심장 경피적 수술의 3종 예시'),('/claims/surgery-claim-documents','기본 서류와 추가 기록 구분')]),
dict(key='cabg',slug='coronary-bypass-cabg-stent-surgery-benefit',
title='관상동맥우회술 수술비 몇 종? CABG·스텐트와 청구서류',
lead='<strong>관상동맥우회술(CABG)은 막힌 구간을 돌아가는 혈관 길을 만드는 수술이며, 혈관 안에서 시행하는 스텐트 시술과 다릅니다.</strong> 약관 예시에서는 개흉·개복을 동반하는 관상동맥 관혈수술을 5종으로 두고, 심장 부위의 경피적 수술은 별도로 분류합니다. 실제 수술 기록의 접근 방식과 시행 행위를 먼저 확인하세요.',
source='https://epilepsy.amc.seoul.kr/asan/depts/heart/K/bbsDetail.do?contentId=275972&menuId=4634',source_name='서울아산병원 심장병원: 관상동맥우회술 이해하기',
intro='서울아산병원 심장병원의 2026년 11월 안내는 우회술과 PCI, 두 방법을 조합하는 하이브리드 치료를 구분합니다. “심장혈관 수술”이라는 한 줄 설명만으로는 우회로를 만들었는지 스텐트를 넣었는지 알기 어렵습니다. 치료 이름과 날짜를 먼저 나누는 것이 청구 준비의 시작입니다.',
rows=[('관상동맥우회술 CABG','우회로 조성, 실제 접근·절개 방식','관상동맥 관혈수술 24항의 개흉·개복 조건: 5종 예시'),('관상동맥 스텐트·PCI','혈관 내 치료 행위·치료일','심장 부위 내시경·경피적 수술 88-1항 조건 별도 대조'),('진단 목적 관상동맥조영술','조영 검사만 했는지 치료를 추가했는지','검사라는 이유만으로, 또는 카테터 사용만으로 치료 수술비를 확정하지 않음')],
focus_title='무심폐기·최소절개·하이브리드라는 표현은 무엇을 확인할까요?',
focus='<p>인공심폐기 사용 여부와 수술 접근 방식은 같은 정보가 아닙니다. “무심폐기”라는 말만으로 개흉이 없었다고 판단하지 마세요. 최소절개라는 표현도 실제 행위가 우회로 조성인지, 카테터 치료인지와 분리해 읽습니다.</p><p>우회술과 PCI를 함께 받은 하이브리드 치료라면 각각의 실제 시행일·행위명을 확인합니다. 두 행위가 있다는 사실과 두 번 지급되는지는 다른 판단입니다. 동일일·동시수술, 같은 질환의 반복수술 조항과 담보별 지급 기준을 함께 확인하세요.</p>',
example='<p><strong>가상 예시:</strong> 한 입원 기간 중 우회술을 받은 날과 다른 혈관에 스텐트를 넣은 날이 따로 있다고 가정하겠습니다. 입원확인서 한 장에 전체 기간이 적혀 있어도 수술·시술일은 각각의 기록에서 확인해야 합니다. 보험사에는 두 치료명과 날짜를 적어 어떤 담보와 지급 단위를 적용하는지 묻습니다.</p><p>우회혈관을 몇 개 연결했는지와 보험금 지급 횟수도 자동으로 일치하지 않습니다. 이 예시는 특정 보험이 여러 번 지급된다는 뜻이 아닙니다.</p>',
special_docs=[('수술확인 자료','CABG 또는 정확한 우회술명, 시행일, 진단명'),('방법을 확인할 자료','절개·접근 방식과 시행 행위가 보이는 수술기록'),('다른 치료를 함께 받은 경우','PCI 시술기록과 날짜, 각 담보의 동시·반복 지급 조항')],
related=[('/surgery-benefit/fifth-tier-surgery-classification','5종 관상동맥 관혈수술 예시'),('/surgery-benefit/third-tier-surgery-classification','3종 경피적 수술 예시'),('/claims/silbi-fixed-surgery-same-claim','실비·수술비 함께 청구하기')]),
dict(key='partial-nephrectomy',slug='partial-nephrectomy-surgery-benefit-documents',
title='신장부분절제술 수술비, 신장암 전절제·병리결과와 청구서류',
lead='<strong>신장부분절제술은 신장의 일부를 제거하고 나머지를 보존하는 수술이며, 전절제와 절제 범위가 다릅니다.</strong> 수술비를 확인할 때는 절제 범위뿐 아니라 양성·악성 병리 결과와 수술 목적을 함께 봐야 합니다. “일부만 절제했으니 무조건 낮은 종수”라고 판단하지 마세요.',
source=SOURCE_ROOT+'445',source_name='서울아산병원 신장절제술',
intro='서울아산병원은 신장 일부를 제거하는 부분절제와 근치적 신장절제 등 절제 범위가 다른 수술을 설명합니다. 이 글은 신장암의 치료법 전체를 소개하는 안내와 달리, 부분절제 후 보험 청구에서 대조할 수술 범위·방법·병리 자료에 집중합니다.',
rows=[('부분 신절제술','종양과 신장 일부 제거, 남은 신장 보존 기록','절제량만으로 종수를 낮추지 않고 실제 행위·목적 확인'),('신장 전절제·근치적 절제','신장 또는 주위 조직까지의 실제 절제 범위','수술 명칭과 범위가 어떻게 기록됐는지 확인'),('양성·악성 병리 결과','최종 진단명과 조직검사 결과','일반 수술표 또는 악성종양 수술표 적용을 나눠 확인')],
focus_title='4종 일반 수술표와 5종 암 수술표를 나눠 읽으세요',
focus='<p>ABL생명 2023년 11월 예시에서 신장·신우·요관 등의 관혈수술은 개복 조건이 있는 4종 항목입니다. 별도로 관혈적 악성종양 근치수술은 5종 항목을 둡니다. 따라서 신장에 수술했다는 부위 정보만으로 4종, 암이라는 말만으로 5종을 확정하면 안 됩니다.</p><p>부분절제라 하더라도 악성종양 근치수술 항목을 검토할 수 있는지는 수술의 목적·행위와 병리 결과, 해당 약관의 정의에 따라 확인해야 합니다. 로봇·복강경이라는 접근 방식도 실제 절제 범위와 구분하며, 이 예시 약관의 복강경 주석까지 대조합니다.</p>',
example='<p><strong>가상 예시:</strong> 수술 전에는 신장 종양으로 안내받았고 부분절제 후 병리 결과가 나오는 상황을 가정하겠습니다. 수술확인서에는 시행 사실이, 병리 결과에는 종양의 성격을 판단할 자료가 담길 수 있습니다. 수술비 청구와 암 진단비 청구에 각각 어떤 자료가 필요한지 보험사에 확인합니다.</p><p>수술 전 추정 진단과 최종 병리 결과가 다르면 진단서의 최종 기재 내용을 확인하세요. 결과를 기다리는 동안 모든 담보를 임의로 확정하거나, 병리 결과 하나로 실제 수술 방식을 바꾸어 해석하지 않습니다.</p>',
special_docs=[('수술확인 자료','부분·전절제 등 정확한 수술명, 부위, 시행일'),('종양 성격을 확인할 자료','보험사가 안내한 진단서와 최종 병리 결과'),('범위·방식이 불분명한 경우','필요한 수술기록 범위와 복강경·로봇 등의 실제 접근 정보')],
related=[('/cancers/kidney-cancer','신장암 치료 정보'),('/surgery-benefit/fourth-tier-surgery-classification','4종 일반 장기 수술 예시'),('/surgery-benefit/fifth-tier-surgery-classification','5종 악성종양 근치수술과 예외')]),
dict(key='pyeloplasty',slug='pyeloplasty-upj-obstruction-surgery-insurance',
title='신우성형술 수술비, 신우요관이행부 협착·스텐트 청구서류',
lead='<strong>신우성형술은 신우·요관 연결부의 좁아진 부분 등을 교정해 소변이 내려가는 기능을 회복시키는 수술입니다.</strong> 결석을 제거하는 요관경 수술이나 스텐트를 넣고 빼는 행위와는 구분해야 합니다. 수술비는 정확한 수술명, 개복·복강경·내시경 방식과 적용 약관을 함께 확인합니다.',
source=SOURCE_ROOT+'443',source_name='서울아산병원 신우성형술',
intro='서울아산병원 안내는 신우요관 연결부 협착 등에 시행하는 신우성형술과 여러 접근 방법을 설명합니다. 재연결 과정에서 요관 부목을 넣을 수도 있어, 서류에 스텐트가 적혀 있다는 이유만으로 스텐트 삽입만 받은 것으로 이해하지 않는 것이 중요합니다.',
rows=[('신우성형술','교정·재연결 행위, 수술 부위와 방법','협착을 교정한 본 수술의 정확한 명칭 확인'),('요관 스텐트 삽입·제거','삽입 또는 제거만 한 날짜와 실제 행위','본 수술과 같은 날인지, 나중에 따로 시행했는지 구분'),('요관경 결석 제거','결석 제거·분쇄가 실제로 있었는지','협착 교정과 결석 치료를 같은 행위로 보지 않음')],
focus_title='신우성형술은 몇 종으로 확인하나요?',
focus='<p>이 글의 약관 예시는 신장·방광·신우·요관 관혈수술을 개복 조건이 있는 4종으로 두며, 경요도적 조작 등을 제외합니다. 복강경은 해당 부위 항목을 적용한다는 별도 주석이 있습니다. 한편 비뇨기 내시경·경피적 수술은 다른 항목이므로 “신우 수술”이라는 말만으로 종수를 정하지 않습니다.</p><p>신우성형술의 실제 방식이 어느 항목과 일치하는지 수술기록으로 대조하세요. 선천성 협착인지 후천성 원인인지도 진단 자료에서 확인하고, 어린이보험 등 계약의 선천성 질환 관련 보장·제외 기준은 해당 특약에서 따로 읽어야 합니다. 협착 원인을 임의로 추정해 청구서에 적지 마세요.</p>',
example='<p><strong>가상 예시:</strong> 복강경 신우성형술을 받은 뒤 몇 주 후 요관 스텐트를 제거했다고 가정하겠습니다. 첫날의 협착 교정 수술과 나중의 제거 행위는 명칭·날짜가 서로 다릅니다. 본 수술의 접수번호와 스텐트 제거 기록을 구분해 보관하고, 후속 행위의 수술비 해당 여부와 반복 규정을 보험사에 묻습니다.</p><p>스텐트를 뺐다는 사실만으로 수술비가 한 번 더 지급된다고 계산하지 않습니다. 반대로 모든 후속 처치를 본 수술과 동일한 날짜에 합쳐 입력하지도 않습니다.</p>',
special_docs=[('진단 자료','신우요관이행부 협착 등 확정 진단과 원인 기록'),('수술확인 자료','정확한 신우성형술명·실제 접근·시행일'),('후속 행위 자료','스텐트 삽입·제거 여부와 각각의 시행일')],
related=[('/surgery-benefit/ureteroscopy','요로결석 요관경·체외충격파 수술비'),('/surgery-benefit/fourth-tier-surgery-classification','4종 비뇨기 관혈수술 예시'),('/claims/urinary-stone-treatment-claim-documents','결석 치료와 청구서류 구분')])
]

def backup(path):
 dst=OUT/'before'/path;dst.parent.mkdir(parents=True,exist_ok=True)
 if not dst.exists():shutil.copy2(ROOT/path,dst)
 return dst

def source_button(url,label):return f'<p><a class="button" href="{url}" target="_blank" rel="noopener">{label} 공식 안내</a></p>'
def new_body(post):
 name=post['title'].split(',')[0]
 body='<nav class="article-actions"><a class="button" href="/insurance-companies/">보험사별 공식 홈페이지 확인하기</a></nav><p class="notice">'+SCOPE+'</p>'
 body+=section('procedure','실제 수술명과 접근 방법부터 확인합니다','<p>'+post['intro']+'</p>'+source_button(post['source'],post['source_name']))
 body+=section('comparison','기록에서 비교할 수술·시술',table(['실제 치료','기록에서 찾을 내용','보험 확인 기준'],post['rows'],'치료명은 실제 행위를 확인하기 위한 예시입니다. 아래 종수는 명시한 약관 조건이 일치하는 경우에 한합니다.'))+'{{IMAGE1}}'
 body+=section('policy-scope',post['focus_title'],post['focus'])
 if post['key'] in ['aneurysm','valve','cabg']:
  body+=section('policy-reading','5종·3종 예시를 내 계약에 대입하는 순서','<p>증권의 종수술비 특약이 1~5종인지부터 확인합니다. 이 예시의 5종·3종을 과거 1~3종 계약이나 다른 특약에 그대로 붙이지 마세요. 수술명·방법을 해당 행과 주석에 대조한 뒤 그 종수의 가입금액과 지급 단위를 읽습니다.</p><p>수술명이나 진료행위코드가 비슷해도 개인 계약의 분류표에 같은 항목이 있다는 보장은 없습니다. 의료기관의 치료 설명은 방법을 이해하는 근거이고, 보험 종수의 근거는 적용 약관입니다.</p>')
 body+=section('claim-documents','청구서류는 기본 자료와 추가 자료로 나누세요',table(['자료','확인할 내용'],post['special_docs'])+'<p>라이나손해보험의 공식 안내는 수술 관련 선택 자료로 진단명·수술명·수술일을 포함한 진단서 또는 수술확인서를 제시합니다. 이 조건은 해당 보험사의 예시이며, 내 보험사의 담보별 안내를 먼저 확인하세요. 실제 수술 방법이 부족할 때만 필요한 추가 기록의 범위를 문의합니다.</p>'+source_button(CLAIMS,'보험금 청구서류'))
 body+=section('worked-example','서류를 대조하는 가상 예시',post['example'])+'{{IMAGE2}}'
 body+=section('action','발급 전에 확인할 체크리스트','<ol><li>증권에서 보험사·상품·특약명·가입 시기와 종별 가입금액을 확인합니다.</li><li>수술확인 자료에서 진단명·정확한 행위명·시행일을 확인합니다.</li><li>방법·범위가 부족하면 기존 서류부터 살펴보고 보험사에 필요한 추가 항목을 묻습니다.</li><li>실비도 청구한다면 비용 영수증·세부내역서와 정액 수술비 자료를 구분합니다.</li><li>동일일·동시수술·반복수술 조항을 읽고 접수번호와 보완 요청을 기록합니다.</li></ol><p>비싼 서류를 한꺼번에 발급받기보다 기존 자료에서 부족한 사실을 확인하면 재발급을 줄이는 데 도움이 됩니다. 입원 기간이나 병원비 액수만으로 종수를 정하지 않습니다.</p>')
 body+=section('inquiry','분류가 다르게 안내되면 이렇게 물어보세요','<blockquote>제 수술명·방법·시행일은 __입니다. 제 계약의 어느 별표·항목과 주석을 적용했나요? 보완이 필요하다면 부족한 사실과 서류명·대상 날짜·원본 필요 여부를 안내해 주세요.</blockquote><p>주민등록번호·진단서 등 민감한 자료는 보험사의 보안 접수 경로로 제출하세요. 인터넷 표에 맞추려고 병원의 실제 수술명을 바꿔 기재하는 절차는 아닙니다.</p>')
 body+=section('official','보험 분류 예시의 공식 약관',source_button(e.PDF,'ABL생명 2023년 11월판 약관')+'<p>별표5의 일반 수술표·악성종양 수술표와 사용 지침을 함께 대조했습니다. 이 글은 해당 판본의 사례를 풀어 쓴 정보이며 현재 판매 상품의 보장 안내나 개인별 지급 확정이 아닙니다.</p>')
 body+=section('related','연결되는 수술비·서류 안내',links(post['related']))
 return body

def publish_new():
 for post in POSTS:
  path='surgery-benefit/'+post['slug']+'.html'
  assert not (ROOT/path).exists(),'A new URL already exists: '+path
  e.write_page(path,post['title'],post['title']+'의 실제 수술 방법과 약관 예시, 청구 전 확인할 서류·추가 자료를 정리합니다.',post['lead'],new_body(post),new=True,thumb='/assets/images/'+post['slug']+'-thumb-20261216.webp',bodyimgs=['/assets/images/third-tier-surgery-classification-policy.webp','/assets/images/second-tier-surgery-benefit-records.webp'])

def metadata(s,title,desc):
 old=s.title.get_text();s.title.string=title;s.h1.string=title
 for tag in s.select('meta[property="og:title"],meta[name="twitter:title"]'):tag['content']=title
 for tag in s.select('meta[name="description"],meta[property="og:description"]'):tag['content']=desc
 for tag in s.select('script[type="application/ld+json"]'):
  raw=(tag.string or tag.get_text()).replace(old,title)
  raw=re.sub(r'"dateModified"\s*:\s*"[^"]+"','"dateModified":"'+DATE+'"',raw)
  tag.string=raw
 for href in ['/assets/editorial-resume.css?v=20261214','/assets/recovery-comparison.css']:
  if not s.find('link',href=href):s.head.append(s.new_tag('link',rel='stylesheet',href=href))
 if 'editorial-resume' not in s.main.get('class',[]):s.main['class']=s.main.get('class',[])+['editorial-resume']

IMPROVEMENTS={
'surgery-benefit/gallbladder-surgery-benefit.html':dict(
 title='담낭제거수술 몇 종? 복강경 담낭절제술 수술비·청구서류',
 lead='<strong>복강경 담낭절제술은 이 글에서 확인한 약관 예시에서 담낭·담도 관혈수술 3종 항목과 복강경 주석을 대조하는 경우입니다.</strong> 담도 내시경으로 결석을 제거하는 ERCP와 같은 행위가 아닙니다. 보험별 분류가 다르므로 내 수술명·실제 방법과 적용 약관이 이 조건에 맞는지 확인하세요.',
 heading='담낭절제술 3종 예시와 ERCP를 나눠 확인하세요',
 body='<p>'+SCOPE+'</p>'+table(['기록의 행위','이 예시에서 대조할 항목','같이 확인할 조건'],[('담낭절제술','담낭·담도 관혈수술 36항: 3종','복강경은 해당 부위 항목을 적용한다는 주석'),('담도 내시경 치료 ERCP','88-2항의 복부장기 내시경 수술 조건','검사만 했는지 결석 제거 등 치료까지 했는지'),('담낭 수술 중 개복 전환','최종 시행된 실제 수술 기록','예정 수술명만이 아니라 최종 기록 확인')])+source_button(e.PDF,'예시 약관 원문')+'<p>서울대병원은 담낭을 제거하는 수술의 개복·복강경·로봇 방식을 설명합니다. 그 의료 설명이 민간보험의 지급 표는 아니므로, 본인의 계약은 별도로 대조합니다.</p>'+source_button('https://www.snuh.org/health/nMedInfo/nView.do?medid=BB000290','담낭절제술')+'<h3>서류 받기 전 확인</h3><ul><li>담낭 전체·일부 절제인지, 담도 시술도 함께 있었는지 확인합니다.</li><li>진단명·수술명·날짜가 있는 자료를 준비하고, 방법이 부족하면 보험사에 추가 기록의 범위를 묻습니다.</li><li>실비 비용 자료와 정액 수술비 자료를 구분합니다.</li></ul>'),
'surgery-benefit/lumbar-disc.html':dict(
 title='허리디스크 수술비 몇 종? 관혈·내시경 수술과 청구 기록',
 lead='<strong>허리디스크 수술비는 이 글의 약관 예시에서 척추·추간판 관혈수술 3종과 척추 내시경·경피적 수술 2종을 나눠 확인합니다.</strong> 디스크 진단명이나 “최소침습”이라는 표현만으로 종수가 정해지지는 않습니다. 실제 수술명·접근 방식과 본인 계약의 분류표를 대조하세요.',
 heading='여러 분절 수술과 주사 치료를 구분하는 기록 체크',
 body=table(['서류에 적힌 내용','확인할 사실','보험사에 묻는 항목'],[('관혈·내시경·경피적','실제 추간판 절제·감압 등 시행 행위와 접근','적용 분류표 항목과 주석'),('L4-5·L5-S1 등 여러 분절','한 번의 수술에 포함된 부위인지 별도 날짜인지','동일일·동시수술 및 지급 횟수'),('주사·신경차단 등','절제·감압 수술과 구분되는 실제 행위','수술 정의·흡인·천자·신경차단 제외 지침')])+'<p><strong>가상 예시:</strong> 같은 날 두 분절을 수술했고 다음 주에는 외래 주사만 받았다고 가정하겠습니다. 분절이 두 개라는 이유로 수술보험금도 두 배라고 계산하거나 주사일을 새 수술일로 추가하지 않습니다. 실제 수술일·부위와 후속 치료를 구분해 보험사에 지급 단위를 확인합니다.</p><p>위 판단의 출발점은 이 글에서 쓰는 예시 약관의 9항·88-2항과 사용 지침입니다. 최종 지급은 가입한 계약의 수술 정의·동시수술·반복수술 조항을 확인해야 합니다.</p>'+source_button(e.PDF,'관혈·내시경 분류 예시 약관')+'<h3>추가 서류 발급 전</h3><ul><li>확인서의 수술명·날짜·진단명을 먼저 대조합니다.</li><li>접근 방식이나 분절이 부족하면 필요한 수술기록 범위를 보험사에 묻습니다.</li><li>퇴원 후 재활·주사 치료는 날짜별 비용 자료로 따로 관리합니다.</li></ul>'),
'surgery-benefit/ureteroscopy.html':dict(
 title='요로결석 수술비 몇 종? 요관경·체외충격파와 반복 치료',
 lead='<strong>요로결석 수술비는 확인한 약관 예시에서 요관경 등 비뇨기 내시경·경피적 수술 1종과 ESWL 체외충격파쇄석술 2종을 구분합니다.</strong> 같은 결석 치료라도 실제 방법과 반복수술 조건이 다릅니다. 모든 보험의 공통 종수가 아니므로 본인 계약의 적용 항목을 함께 확인하세요.',
 heading='치료를 여러 번 받았다면 날짜표를 먼저 만드세요',
 body='<p>이 예시 약관의 ESWL 87항과 내시경·경피적 수술 88항에는 수술 시작일부터 60일 이내 여러 번 시행한 경우를 한 번으로 계산하는 조건이 있습니다. 실제 횟수는 해당 항목과 특약의 다른 지급 규정을 함께 읽어야 합니다.</p>'+table(['가상 치료 기록','구분해 적을 내용','자동으로 단정하지 않을 것'],[('첫날 ESWL','체외충격파 시행일·치료명','치료비가 적다고 수술비 대상이 아니라고 판단'),('이후 ESWL 반복','각 시행일과 최초 시행일','방문 횟수만큼 정액 수술비가 지급된다고 계산'),('별도 요관경 치료·스텐트 제거','결석 제거와 삽입·제거 행위, 각각 날짜','모두 ESWL 또는 같은 수술명으로 합쳐 입력')])+'<p>이 표는 실제 지급 사례가 아닌 기록 정리 예시입니다. <strong>60일은 모든 보험의 공통 재청구 기간이 아닙니다.</strong> 해당 계약의 계산 시작점·대상 수술·동일일 규정까지 확인해야 합니다.</p>'+source_button(e.PDF,'ESWL·내시경 반복 규정 예시')+'<ul><li>확인서에 결석 위치·실제 치료명·시행일이 있는지 확인합니다.</li><li>요관 스텐트만 남아 있는 상태와 결석을 제거한 행위를 구분합니다.</li><li>추가 자료가 필요하면 접수번호를 기준으로 보험사에 대상 날짜와 서류를 묻습니다.</li></ul>'),
'surgery-benefit/bph-surgery-benefit.html':dict(
 title='전립선비대증 수술비 몇 종? 내시경·레이저·결찰술 비교',
 lead='<strong>전립선비대증 수술비는 전립선 관혈수술과 비뇨기 내시경·경피적 수술을 구분해야 합니다.</strong> 이 글의 약관 예시는 전립선 관혈수술 2종, 해당 조건을 충족하는 비뇨기 내시경·경피적 수술 1종을 따로 둡니다. 레이저·결찰 장비 이름만으로 정하지 말고 실제 행위와 계약의 약관을 확인하세요.',
 heading='전립선 수술 2종·1종 예시와 방법별 확인표',
 body='<p>'+SCOPE+'</p>'+table(['치료 기록','이 예시에서 대조할 항목','추가 확인'],[('전립선 관혈수술','50항: 2종','실제 관혈수술인지 접근·행위 확인'),('경요도 내시경 수술','88-3항: 1종 검토','내시경 치료 수술의 조건과 사용 지침'),('레이저를 이용한 절제·적출·기화','장비 이름과 실제 행위를 분리','조직 제거 행위·접근 방식이 보이는 자료'),('결찰술','결찰 행위와 시행 부위·방법','특약의 수술 정의와 별도 분류·제외 조항')])+source_button(e.PDF,'전립선 수술분류표 예시')+'<p>위 표는 레이저나 결찰술의 지급을 일괄 인정하는 표가 아닙니다. 내 계약에서 해당 행위를 수술로 어떻게 정의하고 어느 항목에 넣는지 먼저 대조합니다.</p><h3>가상 예시: 장비명만 적힌 서류</h3><p>서류에 장비 이름만 있고 조직을 절제했는지 결찰했는지 불분명하다고 가정하겠습니다. 보험사에 부족한 사실을 물은 뒤 병원의 정확한 수술명·시행 방법을 확인합니다. 병원비가 고액이라는 이유로 2종이라고 입력하거나 기존 수술명을 임의로 바꾸지 않습니다.</p><h3>청구 전 네 가지</h3><ul><li>진단명·수술일·정확한 행위명을 확인합니다.</li><li>관혈·내시경·경피적 접근을 구분합니다.</li><li>실비를 함께 청구하면 영수증·세부내역서를 따로 확인합니다.</li><li>추가 기록은 보험사가 필요한 범위를 먼저 확인한 뒤 발급합니다.</li></ul>'),
'silbi/hospital-receipt-vs-payment-certificate.html':dict(
 title='진료비 납입확인서 영수증 차이, 실비 청구 서류 비교',
 lead='<strong>진료비 납입확인서는 일정 기간 낸 비용을 묶어 보여주는 자료이고, 진료비 계산서·영수증은 개별 진료의 비용을 확인하는 자료입니다.</strong> 실비 청구용 서류를 준비할 때는 연간 납부 총액만 보고 끝내지 말고, 보험사가 요구하는 진료일·급여·비급여·환자부담 구분이 있는지 확인하세요.',
 heading='납입확인서·영수증·세부내역서의 차이',
 body=table(['서류','중심 내용','실비 청구 때 확인'],[('진료비 납입확인서','일정 기간의 납부 내역·합계','연간 합계만으로 각 진료비 항목이 구분되는지 확인'),('진료비 계산서·영수증','해당 진료의 환자 부담과 비용 구분','보험사 담보별 기본 서류 안내와 대조'),('진료비 세부내역서','검사·처치·재료 등 세부 항목','비급여 등 추가 항목이 필요할 때 안내받아 준비')])+'<p>라이나손해보험 공식 안내도 실손의 입원·통원 비용 자료로 진료비 계산 영수증과 세부내역서를 안내합니다. 다른 보험사의 조건은 해당 회사에서 확인하되, “연말정산용 문서가 있으니 청구 준비도 끝났다”고 생각하지 않는 것이 좋습니다.</p>'+source_button(CLAIMS,'담보별 공식 청구서류')+'<h3>가상 예시: 1년 합계만 있는 문서</h3><p>연간 납입확인서에는 총 30만 원이 나오지만, 청구하려는 것은 6월의 한 번 진료라고 가정하겠습니다. 연간 총액을 그대로 청구액으로 옮기기보다 해당 진료일의 영수증과 필요한 세부내역을 확인합니다. 이 숫자는 서류의 쓰임을 보여주는 가정이며 지급액 계산 예시가 아닙니다.</p><h3>납입확인서만 받았다면</h3><ol><li>보험사에 필요한 문서명과 대상 진료 기간을 확인합니다.</li><li>원 병원에서 해당 진료의 계산서·영수증 및 필요한 내역서를 요청합니다.</li><li>온라인 발급 가능 여부, 본인·대리인 준비는 병원 안내를 확인합니다.</li><li>정정·환불이나 이미 청구한 날짜가 섞이지 않았는지 대조합니다.</li></ol>'+source_button('https://www.snuh.org/content/M002005004.do','서울대병원 영수증 재발급'))
}

def improve():
 for path,data in IMPROVEMENTS.items():
  backup(path);s=BeautifulSoup((ROOT/path).read_text('utf8'),'html.parser')
  metadata(s,data['title'],data['title']+'의 실제 약관·서류 예시와 청구 전 확인 순서를 정리합니다.')
  lead=s.main.select_one('.lead')
  if lead:lead.clear();lead.append(BeautifulSoup(data['lead'],'html.parser'))
  else:
   lead=s.new_tag('p',attrs={'class':'lead'});lead.append(BeautifulSoup(data['lead'],'html.parser'));s.h1.insert_after(lead)
  block=BeautifulSoup(section('practical-review-20261216',data['heading'],data['body']),'html.parser')
  # The article gains a concrete answer before the older explanatory sections.
  lead.insert_after(block)
  (ROOT/path).write_text(str(s),encoding='utf8')

def connect():
 # New pages are built before any parent link is inserted.
 parents={
 'surgery-benefit/fifth-tier-surgery-classification.html':POSTS[:4],
 'surgery-benefit/fourth-tier-surgery-classification.html':POSTS[3:],
 'surgery-benefit/ureteroscopy.html':[POSTS[4]],
 'claims/surgery-claim-documents.html':POSTS,
 'cancers/kidney-cancer.html':[POSTS[3]]}
 for path,posts in parents.items():
  backup(path);s=BeautifulSoup((ROOT/path).read_text('utf8'),'html.parser')
  content=section('related-surgeries-20261216','실제 수술명으로 확인하는 청구 안내',links([('/surgery-benefit/'+p['slug'],p['title']) for p in posts]))
  cta=s.main.select_one('.kakao-inquiry-cta')
  if cta:cta.insert_before(BeautifulSoup(content,'html.parser'))
  else:s.main.append(BeautifulSoup(content,'html.parser'))
  for tag in s.select('script[type="application/ld+json"]'):
   raw=tag.string or tag.get_text();tag.string=re.sub(r'"dateModified"\s*:\s*"[^"]+"','"dateModified":"'+DATE+'"',raw)
  (ROOT/path).write_text(str(s),encoding='utf8')
  if path not in IMPROVEMENTS:EXTRA.append(path)

EXTRA=[]
def index_files():
 path='surgery-benefit/index.html';backup(path);s=BeautifulSoup((ROOT/path).read_text('utf8'),'html.parser')
 block=section('published-20261216','실제 수술명별 수술비·서류 안내','<div class="post-list">'+''.join('<a href="/surgery-benefit/'+p['slug']+'"><span>수술비·청구서류</span><strong>'+p['title']+'</strong><small>실제 행위와 적용 약관, 필요한 자료를 비교합니다.</small></a>' for p in POSTS)+'</div>')
 s.main.append(BeautifulSoup(block,'html.parser'));(ROOT/path).write_text(str(s),encoding='utf8')
 changed=list(IMPROVEMENTS)+['surgery-benefit/'+p['slug']+'.html' for p in POSTS]+EXTRA
 xml=(ROOT/'sitemap.xml').read_text('utf8')
 for path in changed:
  url=e.BASE+'/'+path[:-5];pattern=r'<url>\s*<loc>'+re.escape(url)+r'</loc>.*?</url>'
  match=re.search(pattern,xml,re.S)
  if match:
   entry=match.group()
   if '<lastmod>' in entry:entry=re.sub(r'<lastmod>.*?</lastmod>',f'<lastmod>{DATE}</lastmod>',entry)
   else:entry=entry.replace('</loc>',f'</loc><lastmod>{DATE}</lastmod>',1)
   xml=xml[:match.start()]+entry+xml[match.end():]
  else:xml=xml.replace('</urlset>',f'<url><loc>{url}</loc><lastmod>{DATE}</lastmod></url>\n</urlset>')
 (ROOT/'sitemap.xml').write_text(xml,encoding='utf8')
 (OUT/'changed.json').write_text(json.dumps({'improved':list(IMPROVEMENTS),'new':['surgery-benefit/'+p['slug']+'.html' for p in POSTS],'internal_link_updates':EXTRA,'listing':'surgery-benefit/index.html'},ensure_ascii=False,indent=2),encoding='utf8')

if __name__=='__main__':
 OUT.mkdir(exist_ok=True)
 assert all(not (ROOT/('surgery-benefit/'+p['slug']+'.html')).exists() for p in POSTS), 'This publication batch has already run; use its report and do not replay mutations.'
 improve();publish_new();connect();index_files()
