"""Five follow-up procedure guides, explicit policy example and bounded scope."""
from pathlib import Path
from bs4 import BeautifulSoup
import json,re,shutil
import editorial_resume_20261214 as e

ROOT=e.ROOT;OUT=ROOT/'docs/follow-five-2026-12-18';DATE='2026-12-18'
S=e.section;T=e.table;L=e.links
CLAIMS='https://www.chubb.com/kr-kr/claims-service/claims-documents-forms.html'
MED=json.loads((OUT/'sources/checks.json').read_text('utf8'))
def B(url,label):return f'<p><a class="button" href="{url}" target="_blank" rel="noopener">{label}</a></p>'

POSTS=[dict(
 key='orchiopexy',slug='orchiopexy-undescended-torsion-claim-documents',
 title='고환고정술 수술비, 잠복고환·고환염전 청구서류 구분',
 lead='고환고정술 수술비는 고환을 고정한 수술 방법뿐 아니라 잠복고환·고환염전 등 수술 원인부터 확인합니다. 아래 약관은 고환 관혈수술을 2종으로 두지만 선천성 질환 제외도 있어, 잠복고환 수술에 2종 보험금이 자동 지급된다는 뜻은 아닙니다.',
 medical='고환고정술은 고환을 제거하는 절제술과 달리 위치를 바로잡거나 꼬임을 풀고 고정하는 수술입니다. 서울아산병원은 잠복고환 교정과 고환꼬임을 관련 상황으로 설명합니다. 수술확인서에는 실제 시행한 고정·절제 행위와 좌우가 구분되어야 합니다.',source=0,
 rows=[('잠복고환 교정','진단명·분류기호, 내려 고정한 부위·방법','선천성 질환의 보장·제외와 별도 특약부터 확인'),('고환염전 관련 수술','꼬임 해소·고정·절제 중 실제 시행 행위','염전이라는 이름만으로 상해·선천성으로 단정하지 않음'),('반대쪽 고정 동반','양쪽 고정인지 한쪽 절제와 반대쪽 고정인지','수술명·좌우와 동시수술 지급 단위 확인')],
 heading='고환고정술 2종 예시보다 먼저 볼 선천성 제외',
 policy='ABL생명 2023년 11월판 예시의 일반 수술표 50항은 고환 등 관혈수술을 2종, 51항은 음낭 관혈수술을 1종으로 구분합니다. 피부 절개 위치만으로 두 항목을 선택하지 않고 실제 수술 대상과 방법을 봅니다. 더 중요한 것은 이 상품의 질병·재해 분류표가 선천 기형·변형·염색체 이상(Q00~Q99)을 제외한다는 점입니다. 실제 진단이 그 범주에 해당하면 수술표의 숫자만 보고 지급을 예상할 수 없습니다.',
 nuance='다른 어린이보험·선천이상 수술 특약의 보장 범위는 이 예시와 다를 수 있습니다. 잠복고환과 고환염전의 진단을 임의로 서로 바꾸거나, 청구를 위해 질병분류기호를 수정해서는 안 됩니다. 가입한 담보명과 실제 진단으로 보장 여부를 먼저 문의하세요.',
 docs=[('기본 수술 자료','실제 진단명·수술명·수술일·좌우가 적힌 서류','고정술과 절제술, 한쪽과 양쪽을 구분'),('원인 확인이 필요할 때','보험사가 지정한 진단·진료 경과 자료','선천성 여부와 보장·제외 판단에 어떤 부분이 필요한지 문의'),('행위 확인이 부족할 때','요청받은 수술기록의 관련 부분','고정·꼬임 해소·절제와 접근 방법 확인')],
 example='왼쪽 고환염전으로 왼쪽을 고정하고 오른쪽도 고정했다고 가정하겠습니다. 두 부위의 행위와 날짜를 기록하되 두 건 지급으로 먼저 계산하지 않습니다. 이 예시 상품의 동일 신체부위 규정은 눈·귀·팔·다리 등을 좌우로 나누지만 고환을 그 목록에 따로 적지 않으므로, 양측 고정이 어떻게 계산되는지 해당 특약 조항으로 확인합니다.',
 question='제 진단은 __, 수술은 __쪽 고환고정술입니다. 이 특약에서 원인 질환이 보장 대상인지, 적용 수술 항목과 양측·동시수술 지급 단위가 무엇인지 알려주세요.',
 related=[('surgery-benefit/orchiectomy-surgery-benefit-pathology-documents','고환절제술과 고정술의 행위 차이'),('claims/surgery-claim-documents','수술확인서와 수술기록지 준비')],
 faq=[('고환고정술은 모두 2종인가요?','아닙니다. 고환 관혈수술 2종은 아래 특정 상품의 분류 예시입니다. 수술 방법과 보장 대상 질병, 선천성 제외·특약을 먼저 확인해야 합니다.'),('염전이면 사고로 청구하나요?','염전이라는 진단명만으로 외상이나 상해를 확정하지 않습니다. 실제 발생 원인과 진단·진료 기록, 해당 담보의 정의를 확인합니다.')]),
dict(key='cystectomy',slug='radical-cystectomy-urinary-diversion-claim-documents',
 title='방광전절제술 수술비, 요로전환술·청구서류 확인',
 lead='방광전절제술 수술비는 방광을 제거한 범위와 요로전환을 어떻게 시행했는지 확인합니다. 일반 관혈수술 4종과 악성종양 근치수술 5종은 아래 약관의 조건부 예시이며, 방광 제거와 요로전환을 했다고 보험금 두 건이 자동 지급되지는 않습니다.',
 medical='방광전절제는 요도를 통해 종양을 절제하는 TURBT와 수술 범위가 다릅니다. 질병관리청은 방광을 적출한 뒤 소변의 저장·배출 경로를 마련하는 요로전환을 설명하며 회장도관과 신방광 방식을 구분합니다. 개인에게 시행한 방식은 수술기록에서 확인합니다.',source=1,
 rows=[('방광전절제','방광 전체 제거·접근 방식·동반 절제 부위','일반 방광 관혈 항목과 암 근치 정의 대조'),('회장도관·신방광 등 요로전환','소변 경로를 만든 실제 재건 방법·시행일','전절제와 같은 수술에서 시행했는지·동시수술 규정'),('TURBT·추적 방광경','내시경 절제인지 관찰·검사인지','전절제와 다른 행위로 기록하며 기존 TURBT 글에서 구분')],
 heading='방광전절제 4종·암 근치수술 5종 예시의 조건',
 policy='예시 일반 수술표 45항은 개복을 동반하는 방광 등 관혈수술을 4종으로 두고 경요도 조작과 방광류·요실금 교정은 제외합니다. 별도 악성신생물 표는 관혈적 악성종양 근치수술 5종을 두며, 원발 병소를 완전히 제거하는 등 그 정의도 충족해야 합니다. 암 진단, 수술 목적·범위, 접근 기록과 약관의 사용 지침을 함께 봅니다. 복강경은 해당 부위 항목을 적용한다는 예시 주석이 있지만 로봇 사용료만으로 종수를 판단하지 않습니다.',
 nuance='이 예시 특약은 동시수술에서 가장 높은 급여금 한 종류를 원칙으로 하고, 서로 다른 신체부위의 독립적 치료 목적 수술에 대한 예외를 둡니다. 복부장기·비뇨생식기를 묶은 신체부위 정의도 있으므로 수술 이름이나 사용한 장기가 여러 개라는 이유로 예외를 충족한다고 볼 수 없습니다. 요로전환의 별도 지급 여부는 자신의 담보와 실제 기록으로 확인합니다.',
 docs=[('기본 수술 자료','방광전절제의 명칭·수술일·확정 진단을 확인할 서류','TURBT와 혼동하지 않도록 정확한 수술명 확인'),('근치·암 분류 확인 요청 시','최종 병리·진단 자료와 필요한 수술기록','원발 병소·진단 성격·실제 절제 범위'),('동시수술 확인 요청 시','전절제·요로전환의 시행일과 재건 기록','같은 수술의 구성 행위인지 별도 수술인지 문의')],
 example='같은 날 근치적 방광전절제와 회장도관 조성을 받았다고 가정하겠습니다. 두 행위를 모두 기록하되 장을 사용했다는 이유로 장 수술비와 방광 수술비를 먼저 합산하지 않습니다. 보유 특약의 동시수술 원칙·예외와 신체부위 정의에 적용한 근거를 보험사에 요청합니다.',
 question='방광전절제와 __ 방식 요로전환을 같은 날 받았습니다. 적용할 수술표와 근치수술 정의, 동시수술 계산 조항을 각각 알려주세요. 추가 기록이 필요하면 대상 부분도 안내해 주세요.',
 related=[('surgery-benefit/tur-bt-bladder-tumor-resection-claim-documents','TURBT 내시경 절제의 보험·서류'),('cancers/bladder-cancer','방광암 치료법과 병원 확인'),('surgery-benefit/fifth-tier-surgery-classification','5종 암 수술 예시와 제외 조건')],
 faq=[('방광전절제와 요로전환은 두 번 지급되나요?','수술 이름 두 개만으로 정할 수 없습니다. 실제 시행일·행위와 가입 특약의 동시수술 및 신체부위 정의를 확인합니다.'),('요루가 생기면 별도 보험금도 나오나요?','종수술비와 장해·별도 진단 담보는 서로 다른 요건입니다. 요루가 있다는 사실만으로 별도 지급을 확정하지 않습니다.')]),
dict(key='neck',slug='neck-lymph-node-dissection-claim-documents',
 title='경부림프절절제술 수술비, 조직검사·동시수술 청구서류',
 lead='경부림프절절제술 수술비는 조직검사를 위해 일부를 채취한 경우와 치료 목적으로 절제·곽청한 경우를 구분합니다. 암 수술과 함께 시행했는지, 나중에 림프절만 수술했는지에 따라 확인할 기록이 달라지며 목 수술이라는 이유만으로 갑상선 수술 종수를 적용하지 않습니다.',
 medical='서울아산병원은 림프절절제술에서 국소적인 절제와 넓은 범위의 절제를 구분하고, 전이 확인을 위한 생검도 설명합니다. 경부에서는 수술명과 함께 좌우·절제한 구역, 원발 부위 수술 동반 여부를 확인하면 검사와 치료 행위를 나누기 쉽습니다.',source=2,
 rows=[('세침검사·진단 목적 생검','검사 목적·채취 방법·시행일','진단 목적 수술 제외와 치료 수술 정의'),('치료 목적 경부 절제·곽청','실제 절제 부위·범위·치료 목적','그 자체에 적용할 항목을 계약에서 확인'),('원발암 절제와 동시 시행','원발 병소 절제와 림프절 절제가 한 수술인지','암 근치 정의 및 동시수술 지급 규정'),('추후 림프절만 수술','이전 수술일·원발 진단·이번 행위','원발 병소를 이번에 제거했다고 바꾸어 적지 않음')],
 heading='림프절 절제만으로 암 근치수술 5종을 확정하지 마세요',
 policy='예시 약관의 악성종양 근치수술 정의는 관혈적 방법으로 원발 병소를 완전히 제거하거나 그와 함께 곽청술을 시행한 경우를 설명합니다. 따라서 전이 림프절을 절제했다는 사실만으로 원발암 절제와 같은 5종이라고 단정할 수 없습니다. 별도 악성신생물 표의 기타 수술 항목 등 실제 적용 항목을 확인해야 합니다. 이 글은 모든 경부림프절절제술의 공통 종수를 제시하지 않습니다.',
 nuance='같은 예시의 사용 지침은 검사·진단을 위한 생검을 수술급여금 대상에서 제외합니다. 그렇다고 최종 병리가 양성이면 치료 목적 절제도 무조건 제외된다는 뜻은 아닙니다. 수술 목적과 실제 시행 행위, 해당 계약의 정의가 함께 필요합니다. 갑상선·이하선과 함께 절제했다면 주수술과 곽청을 각각 적되 별도 지급은 동시수술 조항으로 확인합니다.',
 docs=[('기본 수술 자료','정확한 수술명·수술일·진단이 확인되는 서류','생검·절제·곽청을 구분'),('검체·범위 확인 요청 시','병리의 검체 부위와 필요한 수술기록','좌우·구역·원발 부위 동반 절제 확인'),('추가 수술을 받은 경우','이전·이번 수술 날짜와 실제 행위','재수술·동시수술 지급 단위와 원발 진단 대조')],
 example='갑상선 수술 때 경부림프절 절제를 함께 받고, 이후 다른 날 림프절 수술만 받았다고 가정하겠습니다. 첫 수술과 두 번째 수술의 행위·목적을 나눠 문의합니다. 병리 결과지의 림프절 개수를 보험금 지급 횟수로 계산하거나, 두 번째 수술에도 원발 갑상선 절제가 있었다고 적지 않습니다.',
 question='이번 행위는 __ 목적의 경부림프절 __술입니다. 원발 부위 절제 동반 여부와 병리 자료를 기준으로 어떤 수술 정의·분류표 항목을 적용하는지 알려주세요. 동시수술 또는 후속 수술 제한도 확인하고 싶습니다.',
 related=[('surgery-benefit/parotid-tumor-parotidectomy-claim-documents','이하선종양 절제의 부위·병리 확인'),('surgery-benefit/thyroid-surgery-benefit','갑상선 절제와 암 수술표 비교'),('claims/surgery-claim-documents','수술확인서·수술기록지 차이')],
 faq=[('림프절을 여러 개 제거하면 여러 번 지급되나요?','검체의 개수는 보험금 지급 횟수가 아닙니다. 실제 수술과 특약의 지급 단위가 기준입니다.'),('림프절 생검도 모두 수술비가 되나요?','아닙니다. 이 예시 약관은 검사·진단 목적 생검을 제외합니다. 실제 목적·방법과 본인 약관을 대조해야 합니다.')]),
dict(key='bile',slug='bile-duct-resection-reconstruction-claim-documents',
 title='담관절제술 수술비, 담낭절제·ERCP와 청구서류 차이',
 lead='담관절제술 수술비는 담낭을 제거한 것인지, 담관을 절제하고 연결을 재건한 것인지 구분합니다. 예시 일반 수술표는 담낭·담도 관혈수술 3종과 간·췌장 관혈수술 4종을 나누며 악성종양 근치수술은 별도 조건으로 확인합니다.',
 medical='담낭은 담즙을 저장하는 주머니이고 담관은 담즙이 흐르는 통로입니다. 국가암정보센터는 담도암의 위치에 따라 담도·간 또는 췌십이지장의 절제 범위가 달라질 수 있다고 설명합니다. ERCP로 시행한 내시경 치료와 담관을 절제·재건한 수술은 서류에서 별도로 확인합니다.',source=3,
 rows=[('담관 절제·담도 재건','어느 담관을 제거하고 무엇과 연결했는지','담도 관혈 항목·수술 정의'),('담낭절제','담낭만 제거했는지 다른 행위가 동반됐는지','같은 예시 항목이어도 실제 수술명은 구분'),('간 절제·휘플 동반','실제 간·췌장 절제 범위와 병리','다른 장기 항목·암 수술표·동시수술 규정'),('ERCP·스텐트·배액','내시경·경피 접근과 실제 치료 행위','절제·재건과 같은 수술로 기재하지 않음')],
 heading='담관절제 3종 예시와 동반 장기 절제를 나눠 읽기',
 policy='예시의 일반 수술표 36항은 개복을 수반하는 담낭·담도 관혈수술 3종이고, 35항은 개복을 수반하는 간·췌장 관혈수술 4종입니다. 복강경은 해당 부위 수술 항목을 적용한다는 주석도 함께 봅니다. 담도암 수술이라면 일반표 숫자에 앞서 실제 악성 진단과 원발 병소 절제 등 암 근치 정의·분류표를 대조합니다. 담관이라는 이름 하나로 모든 행위를 3종이라고 하지 않습니다.',
 nuance='담도와 장을 연결하는 재건 기록이 있다고 장 절제까지 했다고 가정하지 않습니다. 반대로 간이나 췌장을 함께 절제했다면 수술기록대로 범위를 확인합니다. 같은 수술에 여러 행위가 포함되어도 보험금은 단순 합산하지 않고 동시수술 조항을 적용합니다. 휘플 수술 자체의 자세한 범위는 아래 췌장절제술 글로 연결합니다.',
 docs=[('기본 수술 자료','수술명·수술일·진단 확인 서류','담관·담낭·ERCP 명칭 구분'),('절제·재건 확인 요청 시','필요한 수술기록의 절제와 문합 부분','담관 위치·동반 장기 절제·접근 방식'),('종양 성격 확인 요청 시','최종 병리·진단 자료','양성·악성 및 원발 병소와 암 정의 대조')],
 example='먼저 ERCP로 배액을 받고 뒤에 담관절제와 담도 재건을 받았다고 가정하겠습니다. 두 날짜의 치료를 각각 기록하고, 배액관 제거일을 새로운 담관절제일로 입력하지 않습니다. 전후 치료가 각각 어떤 담보에 해당하는지와 반복·동시수술 제한은 계약에 맞춰 문의합니다.',
 question='수술기록에는 담관 __부 절제와 __ 문합이 적혀 있습니다. 실제 동반 절제는 __입니다. 일반표와 암 수술표 중 어느 항목을 적용하는지, 여러 행위의 지급 단위는 어떻게 계산하는지 알려주세요.',
 related=[('surgery-benefit/ercp','ERCP 결석 제거·검사와 치료 구분'),('surgery-benefit/pancreatectomy-whipple-distal-claim-documents','휘플·췌장절제술의 범위와 서류'),('surgery-benefit/gallbladder-surgery-benefit','담낭절제술 수술비와 청구서류')],
 faq=[('담관절제와 담낭절제는 같은 수술인가요?','수술 부위와 행위가 다릅니다. 특정 약관에서 같은 항목으로 분류하더라도 실제 수술명은 서류대로 구분합니다.'),('스텐트 제거도 담관절제로 청구하나요?','스텐트 제거는 담관 조직 절제와 다른 행위입니다. 실제 시행 내용을 확인하고 해당 계약의 수술 정의·항목을 문의합니다.')]),
dict(key='liver',slug='hepatectomy-partial-ablation-claim-documents',
 title='간절제술 수술비, 부분절제·소작술과 청구서류 비교',
 lead='간절제술 수술비는 간 조직을 실제로 절제했는지, 고주파 등으로 병변을 소작했는지 구분합니다. 이 글의 일반표 예시는 간 관혈수술 4종이며 악성종양 근치수술 5종은 별도 정의가 있습니다. 절제 범위가 넓거나 로봇을 썼다는 이유만으로 종수가 정해지지는 않습니다.',
 medical='서울아산병원은 개복·복강경·로봇 간절제 과정을 안내합니다. 국가암정보센터의 고주파열치료 설명에서 다루는 소작은 조직을 잘라 제거하는 절제와 방식이 다릅니다. 진단명 외에 실제 수술명과 접근, 절제 범위를 확인하는 것이 청구 자료 정리의 출발점입니다.',source=4,
 rows=[('간 부분·구역·엽 절제','실제 제거한 간 부위·범위·방법','일반 간 관혈 항목과 암 근치 정의'),('복강경·로봇 간절제','장비명과 실제 절제 행위를 따로 확인','복강경 주석·수술 정의를 함께 대조'),('고주파·경피 소작','전극·바늘을 이용한 실제 치료 방법','절제로 바꾸지 않고 경피 수술·암 수술 항목 확인'),('검사·추적 영상','생검 또는 경과 확인만 했는지','검사 목적 제외와 실제 치료 행위 구분')],
 heading='간절제 4종과 암 근치수술 5종 예시의 차이',
 policy='예시 일반 수술표 35항은 개복을 동반하는 간·췌장 관혈수술을 4종으로 둡니다. 별도 악성신생물 표의 관혈적 근치수술 5종은 원발 병소 제거 등 약관 정의를 충족해야 합니다. 간에 악성 병변이 있다고 모두 원발성 간암인 것은 아니므로 최종 진단과 원발 부위를 기록대로 확인합니다. 간이식의 수용자 항목은 간 일부를 절제한 수술과도 다릅니다.',
 nuance='경피 고주파 치료를 관혈 절제로 바꾸어 판단하지 않습니다. 이 예시의 악성신생물 표에는 고주파 전극 등을 이용한 경피 수술 3종과 반복수술 조건이 별도로 있습니다. 양성 병변은 다른 표와 수술 정의를 대조해야 합니다. 치료 방법의 의학적 선택이나 비용 크기를 보험 종수의 우열로 해석하지 마세요.',
 docs=[('기본 수술 자료','정확한 간절제 명칭·수술일·확정 진단','부분·구역·엽 절제와 소작 구분'),('범위 확인 요청 시','절제 부위·접근이 적힌 수술기록','복강경·로봇 사용과 실제 시행 행위'),('진단 성격 확인 요청 시','최종 병리·진단 자료, 필요한 원발 진단 기록','양성·원발암·전이 병변을 임의로 바꾸지 않음')],
 example='양성 병변으로 간 부분절제를 받은 경우와 악성 병변을 경피 고주파로 치료한 경우를 가정하겠습니다. 둘 다 간 치료지만 실제 행위·진단이 다르므로 같은 4종 또는 5종으로 묶지 않습니다. 소작 후 추적 CT를 받은 날짜도 새로운 소작 수술 횟수로 계산하지 않습니다.',
 question='제 치료는 __ 부위 __술이며 원발 진단은 __입니다. 일반 간 수술표인지 악성신생물 수술표인지, 접근 방식과 반복수술 조건을 포함해 적용 항목을 알려주세요.',
 related=[('cancers/liver-cancer','간암 치료법과 병원 확인'),('surgery-benefit/pancreatectomy-whipple-distal-claim-documents','간·췌장 수술표와 췌장절제 기록'),('surgery-benefit/fourth-tier-surgery-classification','4종 수술 예시와 조건')],
 faq=[('간 부분절제는 엽 절제보다 낮은 종수인가요?','절제량만으로 종수를 매기지 않습니다. 실제 행위가 계약의 어느 항목에 해당하는지와 목적·방법을 함께 확인합니다.'),('고주파 치료도 간절제술과 같나요?','소작과 절제는 다른 행위입니다. 이 예시 약관도 경피 수술에 별도 항목을 두므로 수술명을 바꿔 대조하면 안 됩니다.')])]

def body(p):
 h='<nav aria-label="본문 목차"><ul><li><a href="#procedure">수술 방법 비교</a></li><li><a href="#policy">약관 예시와 예외</a></li><li><a href="#documents">청구서류 체크리스트</a></li><li><a href="#example">기록 정리 예시</a></li></ul></nav>'
 h+=S('procedure',p['title'].split(' 수술비')[0]+'의 실제 수술명부터 구분하세요','<p>'+p['medical']+'</p>'+B(MED[p['source']]['url'],'공식 의료기관 수술 안내')+T(['행위·상황','확인할 기록','보험에서 볼 내용'],p['rows']))+'{{IMAGE1}}'
 h+=S('policy',p['heading'],'<p>'+p['policy']+'</p><p>'+p['nuance']+'</p><div class="notice">아래 수치는 ABL생명 ABL인터넷네개딱패키지건강보험(갱신형) 2023년 11월판 약관의 예시입니다. 모든 보험이나 현재 판매 상품의 공통 기준이 아니며 가입 상품·특약·시기·수술 방법에 따라 달라집니다.</div>'+B(e.PDF,'종수·예외 조건의 공식 약관 원문'))
 h+=S('documents',p['title'].split(' 수술비')[0]+' 청구서류: 기본 자료와 추가 요청 구분','<p>라이나손해보험 공식 안내는 진단명·수술명·수술일을 확인할 진단서 또는 수술확인서를 안내합니다. 두 서류를 무조건 함께 발급받기 전에 기존 자료로 접수 가능한지 확인하세요. 다른 회사·담보의 요구 자료는 다를 수 있습니다.</p>'+T(['준비 단계','자료','확인할 내용'],p['docs'])+'<ul><li>증권에서 보유 담보·가입금액과 적용 약관을 확인합니다.</li><li>실손도 함께 청구한다면 진료비 영수증·세부내역서 등 해당 실손의 필요서류를 따로 확인합니다.</li><li>추가 자료 요청을 받으면 필요한 날짜·범위·요청 이유를 확인하고 발급합니다.</li></ul>'+B(CLAIMS,'보험사 공식 청구서류 안내'))+'{{IMAGE2}}'
 h+=S('example','가상 예시로 기록 정리하기','<p>'+p['example']+'</p><p>이 상황은 이해를 돕는 가정이며 실제 지급 사례나 지급 보장이 아닙니다.</p>')
 h+=S('question','보험사에 확인할 질문','<blockquote>'+p['question']+'</blockquote><p>주민등록번호·진단서 원본 등 민감한 자료는 공개 댓글이나 일반 상담 채팅에 올리지 말고 보험사의 보안 접수 경로를 이용하세요.</p>')
 h+=S('faq','자주 묻는 내용',''.join('<details><summary>'+q+'</summary><p>'+a+'</p></details>' for q,a in p['faq']))
 h+=S('related','관련 수술·서류 이어 보기',L([('/'+u,t) for u,t in p['related']]))
 if p['key']=='liver':h+=S('official-ablation','소작술의 공식 의료 설명',B(MED[7]['url'],'국가암정보센터 고주파열치료 안내'))
 return h

def backup(path):
 q=OUT/'before'/path;q.parent.mkdir(parents=True,exist_ok=True)
 if not q.exists():shutil.copy2(ROOT/path,q)

def run():
 e.OUT=OUT;e.DATE=DATE
 assert not any((ROOT/'surgery-benefit'/f'{p["slug"]}.html').exists() for p in POSTS),'Do not replay an existing batch.'
 changed={'new':[],'internal_link_updates':[],'listing':'surgery-benefit/index.html'}
 for p in POSTS:
  path='surgery-benefit/'+p['slug']+'.html';changed['new'].append(path)
  e.write_page(path,p['title'],p['lead'],p['lead'],body(p),new=True,thumb='/assets/images/'+p['slug']+'-thumb-20261218.webp',bodyimgs=['/assets/images/third-tier-surgery-classification-policy.webp','/assets/images/second-tier-surgery-benefit-records.webp'])
  soup=BeautifulSoup((ROOT/path).read_text('utf8'),'html.parser')
  soup.main.select_one('.lead').insert_after(BeautifulSoup('<p><a class="button" href="/insurance-companies/">보험사별 공식 청구 안내</a></p>','html.parser'))
  for i,img in enumerate(soup.main.select('img')):
   img['alt']=[p['title']+' 대표 안내 이미지',p['title'].split(' 수술비')[0]+'의 수술 방법과 약관을 비교하는 장면',p['title'].split(' 수술비')[0]+'의 수술확인서와 추가 자료를 준비하는 장면'][i]
  for fig in soup.main.select('figure'):
   if not fig.find('figcaption'):
    cap=soup.new_tag('figcaption');cap.string='이해를 돕는 생성 이미지이며 실제 환자나 의료기록이 아닙니다.';fig.append(cap)
  for tag in soup.select('script[type="application/ld+json"]'):
   data=json.loads(tag.string or tag.get_text())
   def fix(x):
    if isinstance(x,dict):
     if x.get('@type')=='BreadcrumbList':x['itemListElement']=[{'@type':'ListItem','position':1,'name':'홈','item':e.BASE+'/'},{'@type':'ListItem','position':2,'name':'수술비','item':e.BASE+'/surgery-benefit/'},{'@type':'ListItem','position':3,'name':p['title'],'item':e.BASE+'/'+path[:-5]}]
     for v in x.values():fix(v)
    elif isinstance(x,list):
     for v in x:fix(v)
   fix(data);tag.string=json.dumps(data,ensure_ascii=False)
  (ROOT/path).write_text(str(soup),encoding='utf8')
 parents={}
 for p in POSTS:
  for parent,label in p['related'][:2]:
   if parent.startswith(('claims/','surgery-benefit/fourth','surgery-benefit/fifth')):continue
   parents.setdefault(parent+'.html',[]).append(p)
 for path,posts in parents.items():
  backup(path);s=BeautifulSoup((ROOT/path).read_text('utf8'),'html.parser')
  block=BeautifulSoup(S('follow-up-claims-20261218','관련 수술의 청구서류 더 보기',L([('/surgery-benefit/'+p['slug'],p['title']) for p in posts])),'html.parser')
  cta=s.main.select_one('.kakao-inquiry-cta');cta.insert_before(block) if cta else s.main.append(block)
  (ROOT/path).write_text(str(s),encoding='utf8');changed['internal_link_updates'].append(path)
 path=changed['listing'];backup(path);s=BeautifulSoup((ROOT/path).read_text('utf8'),'html.parser');s.main.append(BeautifulSoup(S('follow-up-20261218','절제·고정·재건 수술의 청구서류',L([('/surgery-benefit/'+p['slug'],p['title']) for p in POSTS])),'html.parser'));(ROOT/path).write_text(str(s),encoding='utf8')
 xml=(ROOT/'sitemap.xml').read_text('utf8')
 for path in changed['new']+changed['internal_link_updates']+[changed['listing']]:
  url=e.BASE+'/'+(path[:-10] if path.endswith('index.html') else path[:-5]);entry=f'<url><loc>{url}</loc><lastmod>{DATE}</lastmod></url>'
  m=re.search(r'<url>\s*<loc>'+re.escape(url)+r'</loc>.*?</url>',xml,re.S)
  xml=xml[:m.start()]+entry+xml[m.end():] if m else xml.replace('</urlset>',entry+'\n</urlset>')
 (ROOT/'sitemap.xml').write_text(xml,encoding='utf8');(OUT/'changed.json').write_text(json.dumps(changed,ensure_ascii=False,indent=2),encoding='utf8')
if __name__=='__main__':run()
