"""Task-scoped editorial revisions. Back up originals; never alter ad placement."""
from pathlib import Path
from bs4 import BeautifulSoup
import json, re, shutil
from html import escape

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'docs/editorial-resume-2026-12-14'
DATE='2026-12-14'
BASE='https://hospital.hbuby.com'
PDF='https://www.abllife.co.kr/cms/pban/prdtPban/whlPrdt/__icsFiles/afieldfile/2023/11/01/20231101_NP_ABL%EC%9D%B8%ED%84%B0%EB%84%B7%EB%84%A4%EA%B0%9C%EB%94%B1%ED%8C%A8%ED%82%A4%EC%A7%80%EA%B1%B4%EA%B0%95%EB%B3%B4%ED%97%98%28%EA%B0%B1%EC%8B%A0%ED%98%95%29.pdf'
SCOPE='아래 수술 예시는 ABL생명 (무)ABL인터넷네개딱패키지건강보험(갱신형), 2023년 11월판의 1~5종 수술분류표를 설명합니다. 모든 보험의 공통표나 현재 판매 상품의 보장 안내가 아닙니다. 보험사·상품·특약·가입 시기에 따라 분류와 지급액이 다르며, 본인 계약의 적용 약관이 우선합니다.'
FOUR=[
 ('폐·기관지·흉막 관혈수술','폐의 일부를 절제하는 수술 등','개흉을 동반하는 항목. 흉강경은 해당 약관의 별도 주석도 함께 적용'),
 ('종격동종양·흉선 절제','가슴 안 종격동의 종양이나 흉선을 제거','개흉 조건이 있는 항목. 악성종양 근치수술은 별도 암 수술표 대조'),
 ('심낭 관혈수술','심장을 둘러싼 막에 직접 시행한 수술','심장 내부 수술과 구분. 개흉 조건 확인'),
 ('식도 이단수술','식도를 끊어 분리하는 수술','개흉·개복을 동반하는 항목. 모든 식도 처치가 해당하지 않음'),
 ('위 절제수술','위의 일부 또는 전부를 절제','개복 조건 및 복강경 주석 확인. 내시경 절제·암 수술과 구분'),
 ('간·췌장 관혈수술','간이나 췌장에 직접 시행한 수술','개복 조건 확인. 담낭·담도 수술은 이 표에서 3종으로 별도 분류'),
 ('소장·결장·직장·장간막 관혈수술','장 절제 등 해당 부위의 수술','개복 조건이 있으며 직장탈 근본수술은 제외'),
 ('신장·방광·신우·요관 관혈수술','해당 비뇨기 장기에 직접 시행한 수술','개복 조건. 경요도 조작·방광류·요실금 교정은 이 항목에서 제외'),
 ('부신 절제수술','부신을 절제한 경우','종양의 성격과 악성종양 수술표 적용 여부를 함께 확인'),
 ('척수종양 관혈적 절제','척수 종양을 직접 절제한 경우','일반적인 허리디스크 수술과 같은 항목으로 보지 않음')]
FIVE=[
 ('심장 내부 관혈수술','판막 수술 등 심장 안에 직접 시행하는 수술','개흉 조건이 있는 항목. 심낭 수술·카테터 시술과 구분'),
 ('대동맥·대정맥·폐동맥·관상동맥 관혈수술','해당 혈관에 직접 시행하는 수술','개흉·개복 조건 확인. 스텐트 등 카테터 수술을 자동 포함하지 않음'),
 ('두개내 관혈수술','머리뼈를 열어 두개내 병변에 직접 수술','개두 조건. 단순 검사·천자와 구분'),
 ('뇌하수체종양 절제','뇌하수체 종양을 절제한 경우','실제 접근 방식과 내시경·경피적 수술 지침까지 대조'),
 ('심장·폐·신장 이식','기증 장기를 이식받는 수술','수용자에 한함. 장기를 기증하는 사람의 수술은 이 항목과 다름'),
 ('간·췌장 이식','간 또는 췌장을 이식받는 수술','수용자·개복 조건. 췌장 항목은 랑게르한스섬 세포 이식을 제외'),
 ('관혈적 악성종양 근치수술','암의 원발 병소를 제거하는 근치 목적 수술','기타피부암은 별도 3종. 내시경·경피적 암 수술과 제자리암·경계성종양은 구분')]
TWO=[('충수절제술','충수를 절제한 실제 수술','맹장염 진단만 받고 약물치료한 경우와 구분'),('팔다리 뼈·관절 관혈수술','손·발가락을 제외한 뼈·관절의 수술','인대·힘줄 수술이나 핀 제거와 구분'),('자궁·난소·난관 관혈수술','해당 장기를 직접 수술한 경우','제왕절개·경질적 조작은 해당 항목에서 제외'),('전립선 관혈수술','전립선에 직접 시행한 수술','경요도·내시경 수술은 방식별 지침 별도 확인'),('골 이식수술','실제로 뼈를 이식한 경우','치과 처치 관련 제외 등 분류표의 공통 주석도 확인'),('망막박리 수술','망막박리에 시행한 수술','백내장 수술과 다르며 60일 내 반복수술 단위 확인'),('관혈적 고막성형','고막을 수술적으로 성형','고막 패치술 제외. 중이 튜브 유치는 별도 항목'),('신경 관혈수술','신경을 직접 수술한 경우','신경차단·주사만 시행한 경우와 구분'),('요로결석 체외충격파쇄석술','결석을 깨는 ESWL','통증 치료 ESWT와 다름. 반복수술 규정 확인'),('위·대장 내시경 양성 용종절제','내시경으로 실제 용종을 절제한 경우의 검토 예시','88-2항 및 수술 정의 충족 필요. 검사·생검만 한 경우와 구분')]
THREE=[('담낭·담도 관혈수술','담낭절제술 등을 검토하는 항목','복강경은 해당 부위 항목을 적용한다는 주석 확인'),('갑상선·부갑상선 관혈수술','해당 장기에 직접 시행한 수술','고주파 치료·악성종양 근치수술은 별도 기준'),('척추·골반·추간판 관혈수술','디스크 제거 등 실제 관혈적 행위','내시경·경피적 수술 지침과 구분'),('녹내장 관혈수술','녹내장에 시행한 관혈적 수술','백내장·수정체 수술과 다른 항목'),('체내 인공심박동기 매입','심박동기를 몸 안에 넣는 수술','모든 심장 수술을 같은 종수로 보지 않음'),('비장 절제수술','비장을 제거하는 수술','병변·수술 범위와 악성종양 수술표도 확인'),('25㎠ 이상 피부이식','해당 면적 이상의 피부이식','25㎠ 미만 이식과 다른 항목. 피판수술 제외 조건 별도'),('뇌·심장 부위의 내시경·경피적 수술','88-1항의 치료 목적 수술에 해당하는 경우','카테터 사용만으로 확정하지 않음. 단순 주입·검사와 구분')]

def table(headers, rows, caption=''):
 return '<table class="recovery-comparison">'+(f'<caption>{caption}</caption>' if caption else '')+'<thead><tr>'+''.join(f'<th scope="col">{h}</th>' for h in headers)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td><span class="cell-label" aria-hidden="true">{h}</span>{v}</td>' for h,v in zip(headers,row))+'</tr>' for row in rows)+'</tbody></table>'
def section(id,title,body): return f'<section id="{id}"><h2>{title}</h2>{body}</section>'
def figure(img): return '<figure class="guide-image-panel">'+str(img)+'</figure>'
def links(items): return '<ul>'+''.join(f'<li><a href="{u}">{t}</a></li>' for u,t in items)+'</ul>'
def source(): return f'<p>{SCOPE}</p><p><a class="button" href="{PDF}" target="_blank" rel="noopener">ABL생명 예시 약관 원문 보기</a></p><p>원문의 별표5 일반 수술표·악성신생물 수술표와 사용 지침을 함께 읽어야 합니다. 예시의 종수는 지급 확정 사례가 아닙니다.</p>'
def surgery_common(n):
 return section('method-difference','복강경·내시경·암 수술은 어떻게 나눌까요?', '<p>이 예시 약관은 복강경·흉강경을 해당 장기의 일반 수술 항목에 대조하도록 하고, 그 밖의 내시경·경피적 수술은 별도 항목을 둡니다. 작은 구멍으로 수술했다는 이유만으로 종수를 낮추거나 높이면 안 됩니다. 실제 절제 부위·방법과 주석이 기준입니다.</p><p>또한 같은 장기를 수술해도 악성종양 근치수술이면 별도의 암 수술표를 읽습니다. 제자리암·경계성종양, 조직검사, 주사·천자는 서로 구분합니다.</p>')+section('surgery-code','수술코드 하나로 종수를 확정할 수는 없습니다','<p>질병분류코드는 진단을, 병원의 행위코드는 시행한 의료행위를, 약관의 항목 번호는 분류표 안의 위치를 뜻합니다. 어느 것도 모든 계약의 종수를 자동으로 결정하지 않습니다. 진단명과 실제 수술명·방법을 함께 대조하세요.</p>')+section('document-checklist',f'{n}종 수술비 청구 전 확인할 체크리스트','<ul><li>보험증권에 종수술비 특약이 있는지, 1~3종인지 1~5종인지 확인합니다.</li><li>내 계약에 적용되는 약관의 수술 정의·분류표·주석을 준비합니다.</li><li>수술명·수술일·진단명이 적힌 서류를 확인합니다. 수술 방법이 부족하면 보험사가 필요한 추가 자료를 먼저 묻습니다.</li><li>종별 가입금액, 감액·면책, 동일일·동시수술, 재수술 제한을 각각 확인합니다.</li></ul><p><a href="/claims/surgery-claim-documents">수술확인서와 수술기록지 준비 방법</a>에서 서류 차이를 볼 수 있습니다.</p>')+section('benefit-example',f'{n}종이면 보험금은 얼마인가요?',f'<p>모든 계약에 공통인 금액은 없습니다. <strong>가상 계산 예시</strong>로 증권에 {n}종 지급액이 200만 원이고 감액이나 횟수 제한이 적용되지 않는 한 번의 수술이라면 기준액은 200만 원입니다. {n} × 임의의 금액으로 계산하지 않습니다. 이 숫자는 실제 판매 상품이나 지급 사례가 아닙니다.</p><p>같은 날 여러 수술을 했다는 이유로 각 종수 금액을 모두 더하지 마세요. 해당 특약의 지급 횟수와 중복수술 조항을 먼저 읽어야 합니다.</p>')+section('insurer-question','보험사에 이렇게 물어보세요',f'<blockquote>제 특약명은 __이고 수술명·방법은 __입니다. 적용 약관의 어느 항목이 {n}종 판단 근거인가요? 다른 종수로 안내된다면 해당 항목과 주석, 지급액·횟수 기준을 함께 알려주세요.</blockquote><p>주민등록번호나 진단서 원본은 공개 게시판·일반 상담 채팅에 올리지 말고 보험사가 안내하는 보안 접수 경로를 이용하세요.</p>')

def write_page(path,title,desc,lead,content,new=False,thumb=None,bodyimgs=None):
 p=ROOT/path
 if not new:
  backup=OUT/'before'/path; backup.parent.mkdir(parents=True,exist_ok=True)
  if not backup.exists(): shutil.copy2(p,backup)
  s=BeautifulSoup(p.read_text(encoding='utf8'),'html.parser')
 else:
  s=BeautifulSoup((ROOT/'surgery-benefit/second-tier-surgery-benefit.html').read_text(encoding='utf8'),'html.parser')
  for x in s.select('.carelocal-ad-safety,script[src*="article-ad-safety"],link[href*="article-ad-safety"]'): x.decompose()
 imgs=list(s.main.select('img'))
 cta=s.main.select_one('.kakao-inquiry-cta')
 cta=str(cta) if cta else ''
 category=path.split('/')[0]; catname={'claims':'보험금 청구','guides':'이용 안내','surgery-benefit':'수술비'}[category]
 if thumb:
  imgs[0]['src']=thumb; imgs[0]['alt']=title;imgs[0]['width']='1672';imgs[0]['height']='941'
 if bodyimgs:
  for img,src in zip(imgs[1:],bodyimgs): img['src']=src
 s.title.string=title
 for attr,key in [('name','description'),('property','og:title'),('property','og:description')]:
  tag=s.find('meta',attrs={attr:key})
  if tag: tag['content']=title if key=='og:title' else desc
 canonical=BASE+'/'+path[:-5]
 s.find('link',rel='canonical')['href']=canonical
 for key in ['og:image','og:url']:
  tag=s.find('meta',attrs={'property':key})
  if tag: tag['content']=BASE+imgs[0]['src'] if key=='og:image' else canonical
 for tag in s.select('script[type="application/ld+json"]'):
  try:
   data=json.loads(tag.string or tag.get_text())
   def walk(d):
    if isinstance(d,dict):
     if d.get('@type') in ('Article','BlogPosting'):
      d.update(headline=title,description=desc,dateModified=DATE,image=BASE+imgs[0]['src'],url=canonical)
      if new:d['datePublished']=DATE
     if d.get('@type')=='FAQPage': d.clear()
     for v in d.values():walk(v)
    elif isinstance(d,list):
     for v in d:walk(v)
   walk(data);tag.string=json.dumps(data,ensure_ascii=False)
  except (ValueError,TypeError):pass
 for href in ['/assets/recovery-comparison.css','/assets/editorial-resume.css?v=20261214']:
  if not s.find('link',href=href):
   tag=s.new_tag('link',rel='stylesheet',href=href);s.head.append(tag)
 m=s.main;m.clear();m['class']=['section','article-body','insurance-series-article','editorial-resume']
 header=f'<div class="breadcrumb"><a href="/">홈</a> / <a href="/{category}/">{catname}</a></div><h1>{title}</h1><p class="byline">작성·수정: 케어로컬 사이트 운영자 · <a href="/legal/contact">내용 수정 요청</a></p><p class="lead">{lead}</p>'
 # Explicit slots let each article put its existing images beside the relevant explanation.
 html=header+figure(imgs[0])+content
 for i,img in enumerate(imgs[1:],1):html=html.replace(f'{{{{IMAGE{i}}}}}',figure(img))
 html+='<nav class="article-actions" aria-label="보험사 공식 청구 안내"><a class="button" href="/insurance-companies/">보험사별 공식 청구 안내</a></nav>'+cta
 m.append(BeautifulSoup(html,'html.parser'))
 # Keep incoming deep links working after consolidation of repeated sections.
 if not new:
  old=BeautifulSoup(backup.read_text(encoding='utf8'),'html.parser')
  for el in old.main.select('[id]'):
   if not m.find(id=el['id']):
    alias=s.new_tag('span',id=el['id']);m.append(alias)
 p.write_text(str(s),encoding='utf8')

def tier_content(n,rows):
 return '<div class="notice">'+SCOPE+'</div>'+section('actual-examples',f'{n}종 수술 종류: 실제 약관에 있는 예시',table([f'{n}종 예시','실제 행위','조건·제외'],rows,f'ABL생명 2023년 11월판 예시이며 개인 계약의 분류를 확정하지 않습니다.'))+'{{IMAGE1}}'+section('difference','비슷한 수술을 구분하는 기준', {
  2:'<p>충수절제와 담낭절제는 모두 배에서 시행할 수 있지만 이 표에서는 각각 2종과 3종 항목입니다. 자궁 수술도 관혈수술과 경질적 수술이 구분됩니다. 부위가 비슷하거나 병원비가 같다고 같은 종수가 되지 않습니다.</p>',
  3:'<p>담낭절제는 이 예시에서 3종이지만 위 절제는 4종 항목입니다. 심박동기 매입과 심장 내부 관혈수술도 서로 다른 항목입니다. “큰 수술이라서 3종”이라고 외우기보다 시행한 행위를 먼저 찾으세요.</p>',
  4:'<p>위 절제와 다른 위 수술은 이 표에서 서로 다른 항목입니다. 간·췌장 수술과 담낭·담도 수술도 구분됩니다. “복부 수술”이라는 말만으로 모두 4종에 넣을 수 없습니다.</p>',
  5:'<p>심장 내부 관혈수술과 심낭 수술은 각각 다른 항목이고, 심장 카테터 치료도 별도로 분류합니다. 장기이식은 이식을 받는 수용자와 장기를 기증하는 사람을 구분합니다. “암 수술”이라는 진단명만으로 모두 5종이라고 판단해서도 안 됩니다.</p>'}[n])+surgery_common(n)+'{{IMAGE2}}'+section('policy-source-details','수술 예시의 공식 약관 근거',source())+section('related-tiers','다른 종수와 청구서류 이어 보기',links([('/surgery-benefit/surgery-classification','1~5종 수술분류표 전체 비교'),('/surgery-benefit/second-tier-surgery-benefit','2종 수술 종류'),('/surgery-benefit/third-tier-surgery-classification','3종 수술 종류'),('/claims/surgery-claim-documents','수술확인서·수술기록지 차이')]))

def improve_tiers():
 for n,slug,rows in [(2,'second-tier-surgery-benefit',TWO),(3,'third-tier-surgery-classification',THREE)]:
  title=f'{n}종 수술 종류와 수술분류표, 실제 예시·청구서류'
  lead=f'<strong>{n}종 수술 종류</strong>에는 '+('충수절제술, 팔다리 뼈·관절 관혈수술, 망막박리 수술 등' if n==2 else '담낭절제술을 검토하는 담낭·담도 관혈수술, 갑상선 관혈수술, 녹내장 관혈수술 등')+f'의 예시가 있습니다. 아래 표에서 수술명과 조건을 함께 확인하세요. 이 목록은 특정 약관의 예시이며, 내 보험의 {n}종 해당 여부는 적용 약관과 실제 수술기록을 대조해야 합니다.'
  body=tier_content(n,rows)
  if n==3:body='<span id="third-tier-note"></span>'+body
  write_page(f'surgery-benefit/{slug}.html',title,f'{n}종 수술의 실제 예시와 제외 조건, 1~5종 약관의 읽는 법, 수술확인서 준비와 지급액 확인 방법을 정리합니다.',lead,body)

def improve_overview(stage):
 p=ROOT/'surgery-benefit/surgery-classification.html';backup=OUT/'before/surgery-benefit/surgery-classification.html'
 if not backup.exists():backup.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,backup)
 s=BeautifulSoup(backup.read_text(encoding='utf8'),'html.parser')
 title='수술분류표 1~5종, 실제 수술 종류와 보험별 차이'
 s.title.string=title;s.h1.string=title
 s.main.select_one('.lead').clear();s.main.select_one('.lead').append(BeautifulSoup('<strong>수술분류표 1~5종</strong>은 보험이 정한 수술보험금 지급 분류입니다. 이 글의 약관 예시에서는 백내장 수술 1종, 충수절제술 2종, 담낭·담도 관혈수술 3종, 위 절제수술 4종, 심장 내부 관혈수술 5종으로 나뉩니다. 아래에서 실제 수술 종류와 조건을 비교하세요. 보험에 따라 분류가 다르며, 이 예시를 과거 1~3종 계약에 그대로 적용하면 안 됩니다.','html.parser'))
 for tag in s.select('meta[property="og:title"]'):tag['content']=title
 for tag in s.select('meta[name="description"],meta[property="og:description"]'):tag['content']='수술분류표 1종부터 5종까지 실제 수술 예시, 복강경·내시경 차이와 적용 약관을 비교합니다. 보험별로 다른 분류와 청구서류를 확인하세요.'
 for tag in s.select('script[type="application/ld+json"]'):
  raw=tag.string or tag.get_text();raw=raw.replace('수술분류표 1종·2종·3종, 실제 수술 종류와 약관 항목 비교',title)
  raw=re.sub(r'"dateModified"\s*:\s*"[^"]+"','"dateModified":"'+DATE+'"',raw);tag.string=raw
 for h in s.main.select('h2'):
  if h.get_text()=='1종·2종·3종에는 어떤 수술이 있나요?':h.string='1종부터 5종까지 어떤 수술이 있나요?'
  if h.get_text()=='1종·2종·3종 수술비는 얼마를 받나요?':h.string='1~5종 수술비는 얼마를 받나요?'
 first=s.main.select_one('table tbody')
 for row in [('위 절제수술','4종','개복 조건·복강경 주석, 암 수술 별도 기준 확인'),('심장 내부 관혈수술','5종','개흉 조건, 심낭 수술·카테터 치료와 구분'),('관혈적 악성종양 근치수술','5종','기타피부암·내시경 암 수술·제자리암은 구분')]:
  first.append(BeautifulSoup('<tr>'+''.join('<td>'+v+'</td>' for v in row)+'</tr>','html.parser'))
 before=s.main.select_one('#example-evidence')
 if not before:before=s.main.select_one('#method-difference')
 content=section('fourth-tier-examples','4종 수술에는 어떤 종류가 있나요?', '<p>'+SCOPE+'</p>'+table(['4종 예시','실제 행위','조건·제외'],FOUR))
 content+=section('fifth-tier-examples','5종 수술에는 어떤 종류가 있나요?', '<p>심장·뇌 수술, 장기이식, 악성종양 근치수술 등의 항목이 있지만 모든 심장 치료나 모든 암 치료가 해당하지는 않습니다.</p>'+table(['5종 예시','실제 행위','조건·제외'],FIVE))
 before.insert_before(BeautifulSoup(content,'html.parser'))
 nav=s.main.select_one('.reading-nav')
 if nav:
  nav.append(BeautifulSoup('<a href="#fourth-tier-examples">4종 수술 예시</a> <a href="#fifth-tier-examples">5종 수술 예시</a>','html.parser'))
 details=s.main.select_one('#surgery-examples')
 dest=details if details else s.main
 tierlinks=[('/surgery-benefit/second-tier-surgery-benefit','2종 수술 상세'),('/surgery-benefit/third-tier-surgery-classification','3종 수술 상세')]
 if stage>=4:tierlinks.append(('/surgery-benefit/fourth-tier-surgery-classification','4종 수술 상세'))
 if stage>=5:tierlinks.append(('/surgery-benefit/fifth-tier-surgery-classification','5종 수술 상세'))
 linkblock=BeautifulSoup(links(tierlinks),'html.parser')
 if dest.name in ['h2','h3']:dest.insert_after(linkblock)
 else:dest.append(linkblock)
 for href in ['/assets/recovery-comparison.css','/assets/editorial-resume.css?v=20261214']:
  if not s.find('link',href=href):s.head.append(s.new_tag('link',rel='stylesheet',href=href))
 s.main['class']=s.main.get('class',[])+['editorial-resume']
 p.write_text(str(s),encoding='utf8')

def improve_documents():
 title='병원 영수증 재발급 방법, 분실·온라인·대리발급 준비'
 lead='<strong>병원 영수증을 잃어버렸다면 진료받은 병원의 원무·제증명 창구에 진료비 계산서·영수증 재발급을 신청하세요.</strong> 온라인 발급이 가능한 병원도 있습니다. 카드 매출전표나 연말정산용 납입확인서는 보험 청구용 병원 영수증과 같지 않으므로, 필요한 서류 이름과 진료일을 먼저 확인하는 것이 좋습니다.'
 body=section('where','병원 영수증 재발급은 어디서 하나요?','<p>원래 진료받은 병원에서 신청하는 것이 기본 경로입니다. 병원 홈페이지의 증명서 발급 메뉴 또는 원무·제증명 창구에서 대상 진료일의 영수증을 선택할 수 있는지 확인하세요. 병원마다 온라인 대상 서류, 본인 인증, 수령 방식이 다릅니다.</p><p>서울대학교병원은 공식 안내에서 제증명 창구·원무 창구와 인터넷 증명서 발급 경로를 안내합니다. 다른 병원에도 동일한 위치·방식이 있다는 뜻은 아닙니다.</p><a class="button" href="https://www.snuh.org/content/M002005004.do" target="_blank" rel="noopener">서울대병원 영수증 재발급 안내</a>')+'{{IMAGE1}}'+section('documents','카드전표·영수증·세부내역서는 무엇이 다른가요?',table(['서류','알려주는 내용','청구할 때 주의'],[('카드 매출전표','카드 결제일·금액 등','진료내역이나 급여·비급여 항목을 대신하지 못함'),('진료비 계산서·영수증','해당 진료비와 환자 부담금','보험사가 안내한 진료일·입원 기간의 서류인지 확인'),('진료비 세부내역서','검사·처치·약제 등 비용 항목','영수증과 별개로 요구될 수 있음'),('납입확인서','일정 기간 낸 비용을 묶은 자료','개별 진료 영수증의 대체 가능 여부는 제출처에 확인')]))+section('proxy','가족이 대신 재발급받을 때','<p>환자 본인인지, 동의를 받은 친족인지, 다른 대리인인지에 따라 준비서류가 달라집니다. 가족이라는 이유만으로 신분증 하나로 발급된다고 생각하지 마세요. 해당 병원의 신청인 구분표에서 신분증·관계 증빙·동의서·위임장 중 필요한 항목을 확인합니다.</p><p>서울대병원은 영수증 재발급 신청서류에 의무기록 열람 기준을 준용한다고 안내합니다. 다른 병원에 이 기준을 일괄 적용하지 말고 발급 창구에 확인하세요.</p>')+section('check','재발급 전후 체크리스트','<ul><li>진료받은 병원·환자·진료일 또는 입원 기간을 확인합니다.</li><li>보험사에서 필요한 것이 영수증인지, 세부내역서도 필요한지 확인합니다.</li><li>발급 방법·신청인 서류·수수료·운영시간을 확인합니다.</li><li>출력 후 대상 진료일과 금액이 맞고 글자가 잘 보이는지 확인합니다.</li><li>기존 청구와 같은 진료비인지 확인해 중복 청구 입력을 피합니다.</li></ul>')+'{{IMAGE2}}'+section('example','영수증을 잘못 고르기 쉬운 가상 예시','<p>같은 병원에 6일과 20일 두 번 다녀온 사람이 20일 진료를 청구하려고 카드전표만 찾았다고 가정하겠습니다. 필요한 것은 카드 결제 내역 전체가 아니라 20일 진료의 병원 영수증입니다. 보험사에서 세부내역서를 추가로 안내했다면 같은 진료일의 서류를 함께 준비합니다. 이 예시는 실제 지급 사례가 아닙니다.</p>')+section('request-message','원무 창구에 이렇게 요청하세요','<blockquote>__일 외래 진료(또는 __일부터 __일까지 입원)한 환자입니다. 보험 청구용 진료비 계산서·영수증을 재발급받고 싶습니다. 세부내역서도 함께 발급 가능한지, 온라인으로 받을 수 있는지, 대리 신청 시 어떤 서류가 필요한지 알려주세요.</blockquote><p>서류 재발급 자체가 보험금 지급을 의미하지는 않습니다. 급여·비급여나 보장 범위는 가입 계약에서 따로 확인합니다.</p>')+section('related','함께 확인할 청구서류',links([('/claims/medical-receipt-vs-detail','영수증과 진료비 세부내역서 차이'),('/claims/surgery-claim-documents','수술비 청구서류'),('/guides/ct-mri-image-cd-transfer','MRI·CT 영상 CD와 판독지')]))
 # Resolve the actual pre-existing comparison article below, rather than inventing a destination.
 body=body.replace('/claims/medical-receipt-vs-detail','/claims/insurance-claim-process')
 write_page('claims/hospital-receipt-reissue.html',title,'병원 영수증 분실 시 재발급 경로, 온라인·대리발급 준비와 카드전표·세부내역서 차이를 정리합니다.',lead,body)
 title='수술확인서 수술기록지 차이, 수술비 청구서류 준비 순서'
 lead='<strong>수술확인서는 수술명·수술일 등을 요약해 확인하는 서류이고, 수술기록지는 실제 시행한 방법·범위를 자세히 기록한 의무기록입니다.</strong> 두 서류를 무조건 모두 발급받을 필요는 없습니다. 먼저 가입 보험사의 기본 수술 청구서류를 확인하고, 기존 서류에서 부족한 사실을 보완하는 순서로 준비하세요.'
 old=BeautifulSoup((ROOT/'claims/surgery-claim-documents.html').read_text(encoding='utf8'),'html.parser')
 prior=[]
 for a in old.main.select('a[href^="/"]'):
  u=a['href'];t=a.get_text(' ',strip=True)
  if u not in [x[0] for x in prior] and t and u not in ['/','/contact/','/insurance-companies/','/claims/']:prior.append((u,t))
 body=section('certificate-choice','수술확인서·수술기록지·진단서 비교',table(['서류','확인하는 사실','언제 먼저 볼까요?'],[('수술확인서','수술명·수술일·진단명 등 요약','보험사가 기본 수술서류로 안내한 경우'),('수술 내용이 적힌 진단서','진단과 수술명·수술일 등','보험사가 대체 서류로 인정하는지 확인한 경우'),('수술기록지','수술 중 실제 행위·방법·범위의 상세 기록','수술 방법·절제 범위를 추가로 확인해야 하는 경우')]))+section('document-checklist','수술비 청구서류는 이 순서로 준비하세요','<ol><li><strong>보험사 안내부터 확인합니다.</strong> 청구서·동의서·신분 확인과 수술 관련 서류를 구분합니다. 앱에서 입력·인증으로 처리되는 항목도 있습니다.</li><li><strong>기존 서류의 세 항목을 확인합니다.</strong> 진단명, 실제 수술명, 수술일이 보이는지 확인합니다.</li><li><strong>비용 서류는 담보에 맞춰 준비합니다.</strong> 실손의료비도 함께 청구하면 영수증·세부내역서 등 별도 비용 자료가 필요할 수 있습니다.</li><li><strong>추가 서류는 부족한 사실에 맞춰 발급합니다.</strong> 보험사에 수술기록지 전체가 필요한지, 어느 기간·항목이 필요한지 먼저 물어보세요.</li></ol><p>라이나손해보험(Chubb 공식 사이트)의 수술 청구 안내는 진단명·수술명·수술일이 포함된 진단서 또는 수술확인서를 선택 서류로 제시하고, 사고·상품 등에 따라 추가 자료를 요구할 수 있다고 안내합니다. 다른 보험사의 모든 청구에 같은 목록을 적용하지는 않습니다.</p><a class="button" href="https://www.chubb.com/kr-kr/claims-service/claims-documents-forms.html" target="_blank" rel="noopener">보험사 공식 수술 청구서류 보기</a>')+'{{IMAGE1}}'+section('operative-record-request','병원에 수술확인서가 없으면 어떻게 하나요?','<p>명칭이 꼭 같은 서류가 있는 것은 아닙니다. 서울대학교병원은 공식 FAQ에서 별도 수술확인서가 없고 수술명을 포함한 진단서나 수술기록지 사본을 안내합니다. 2017년에 게시되어 현재도 공개된 병원별 안내이므로 방문 전에 현재 발급 방법을 확인하세요.</p><p>병원에서 발급할 수 있는 서류와 보험사가 인정하는 대체 서류를 서로 확인해야 합니다. 수술기록지가 있다는 이유로 모든 보험사가 기본 확인서를 면제한다거나, 반대로 무조건 진단서를 새로 내야 한다고 단정할 수 없습니다.</p><a class="button" href="https://www.snuh.org/board/B052/view.do?bbs_no=4154" target="_blank" rel="noopener">서울대병원 수술확인서 안내</a>')+section('before-issuance','추가 발급 전에 확인할 네 가지','<ul><li>보험사가 부족하다고 한 정보가 수술명인지, 날짜인지, 방법·범위인지 확인합니다.</li><li>이미 발급받은 진단서·확인서에 그 내용이 있는지 확인합니다.</li><li>수술기록지가 필요하면 해당 수술 날짜·부위·필요 범위를 병원에 전달합니다.</li><li>본인·친족·대리인의 신분 및 동의 관련 서류와 발급 비용을 병원에서 확인합니다.</li></ul>')+section('example','복강경이라는 말만 적힌 가상 예시','<p>확인서에 “복강경 수술”만 있고 장기나 절제 내용이 불분명하다고 가정하겠습니다. 이 말은 접근 방식이므로 그것만으로 담낭절제인지 위 절제인지 알 수 없습니다. 먼저 수술명이 포함된 기존 서류를 확인하고, 보험사가 실제 행위를 더 요구할 때 해당 수술기록을 준비합니다. 서류에 임의로 내용을 추가하거나 종수를 적어 넣는 방식은 아닙니다.</p>')+'{{IMAGE2}}'+section('inquiry-note','보험사에 보내는 문의 문구','<blockquote>제출한 서류에 진단명 __, 수술명 __, 수술일 __이 있습니다. 기본 수술 청구서류로 접수 가능한가요? 부족하다면 확인이 필요한 사실과 추가 서류명·대상 날짜·원본 필요 여부를 안내해 주세요.</blockquote><p>병원은 실제 시행한 진료를 기록하고, 보험 종수는 적용 약관으로 판단합니다. “병원에서 3종이라고 써주면 끝”인 절차가 아닙니다.</p>')+section('surgery-specific-documents','수술별로 달라지는 서류 이어 보기','<p>검사 결과지·수술 방법·조직검사 등 필요한 내용은 실제 청구에 따라 다릅니다. 아래에서 해당 수술의 자료를 이어 확인하세요.</p><details><summary>관련 수술·청구 안내 펼치기</summary>'+links(prior)+'</details>')
 write_page('claims/surgery-claim-documents.html',title,'수술확인서와 수술기록지의 차이, 진단서 대체 여부와 불필요한 발급을 줄이는 수술비 청구서류 준비 순서를 정리합니다.',lead,body)
 title='MRI CT CD 발급 비용과 준비서류, 판독지·대리발급 차이'
 lead='<strong>MRI·CT CD는 검사 영상 파일이고 판독지는 의사가 영상을 읽어 작성한 결과 문서입니다.</strong> 다른 병원 진료나 보험 청구에 무엇이 필요한지 먼저 확인하세요. 서울대병원의 공개 안내는 CD 1장 1만 원·DVD 1장 2만 원이며, 실제 발급 비용과 매체·전송 방식은 검사받은 병원에서 확인해야 합니다.'
 body=section('read-1','MRI CT CD는 검사받은 병원에서 신청합니다','<p>의무기록·영상 사본 발급 창구 또는 병원이 안내하는 온라인 발급 경로를 확인합니다. 검사 날짜, 부위, MRI인지 CT인지 알려주면 필요한 영상을 특정하기 쉽습니다. 다른 병원으로 가져갈 목적이라면 받는 병원의 외부 영상 등록 방법도 먼저 확인하세요.</p>')+section('read-3','영상 CD와 판독지, 둘 다 필요한가요?',table(['자료','담긴 내용','사용 전 확인'],[('영상 CD·DVD','검사 영상 파일','받는 병원이 읽을 수 있는 매체·전송 방식인지 확인'),('영상 판독지','영상 소견을 기록한 문서','보험사가 영상 자체도 필요한지, 판독지만 필요한지 확인'),('휴대전화로 찍은 영상 사진','화면 일부를 촬영한 사진','원본 검사 영상·정식 판독지와 같지 않으므로 대체 가능하다고 가정하지 않음')]))+'{{IMAGE1}}'+section('read-5','MRI CT CD 발급 비용: 병원별 안내를 확인하세요',table(['서울대병원 안내 예시','금액','범위'],[('영상 CD','1장당 10,000원','발급 용량에 따라 매체·장수 달라질 수 있음'),('영상 DVD','1장당 20,000원','영상 사본 매체 비용'),('종이 의무기록 사본','1~5장 장당 1,000원, 6장부터 장당 100원','영상 매체와 다른 비용 항목')])+'<p>이 금액은 서울대병원 공식 안내의 예시이며 전국 병원이 같은 비용을 받는다는 의미가 아닙니다. 출력 장수·매체·추가 자료가 무엇인지 확인한 뒤 신청하세요. 사본 발급비의 실비 보장 여부도 해당 계약과 청구 기준을 별도로 확인해야 합니다.</p><a class="button" href="https://www.snuh.org/content/M002005006.do" target="_blank" rel="noopener">서울대병원 영상 사본 비용·준비서류</a>')+section('read-4','본인·가족·대리인 준비서류가 다릅니다','<p>본인이 신청할 때는 신분 확인을 준비합니다. 동의를 받은 친족과 그 밖의 대리인은 관계 증빙, 동의서, 위임장 등의 요구가 서로 다릅니다. 미성년자나 환자가 동의할 수 없는 상황도 별도 구분이 있으므로 병원 공식 구비서류 표에서 해당 조건을 확인하세요.</p><p>단순히 가족이라는 이유로 환자의 영상에 제한 없이 접근할 수는 없습니다. 위 공식 안내의 신청인별 표와 병원 양식을 이용하고, 발급 가능 여부는 창구에 확인합니다.</p>')+section('read-2','다른 병원에 가져가기 전 체크리스트','<ul><li>진료할 병원에 외부 영상 등록 장소·마감 시간·허용 매체를 묻습니다.</li><li>검사한 날짜·부위·환자가 맞는지 확인합니다.</li><li>영상과 판독지 중 필요한 자료를 빠짐없이 준비합니다.</li><li>병원 간 전송을 이용할 수 있는지는 두 기관에 확인합니다. CD가 항상 면제된다고 가정하지 않습니다.</li><li>원본 매체를 맡기는 경우 반환 여부와 추가 보관용 사본이 필요한지 확인합니다.</li></ul>')+'{{IMAGE2}}'+section('example','영상 대신 판독지만 가져온 가상 예시','<p>다른 병원에서 무릎 MRI를 보고 진료하기로 했는데 판독지만 가져왔다고 가정하겠습니다. 판독지에는 소견이 있지만 의사가 직접 비교할 영상 파일은 없습니다. 예약 전에 “영상 CD와 판독지 모두 필요한지, 전송도 가능한지”를 확인하면 다시 방문하는 일을 줄일 수 있습니다. 실제 재촬영 필요 여부는 진료 의사가 판단합니다.</p>')+section('related','서류 준비와 이어 읽기',links([('/claims/hospital-receipt-reissue','병원 영수증 재발급'),('/claims/surgery-claim-documents','수술확인서·수술기록지 차이'),('/claims/insurance-claim-process','보험금 청구 절차')]))
 write_page('guides/ct-mri-image-cd-transfer.html',title,'MRI·CT 영상 CD와 판독지 차이, 서울대병원 발급 비용 예시, 본인·가족·대리인 준비와 다른 병원 영상 등록을 정리합니다.',lead,body)

def new_tier(n):
 slug='fourth-tier-surgery-classification' if n==4 else 'fifth-tier-surgery-classification'
 title=f'{n}종 수술 종류와 분류표, '+('위·장·폐 수술 예시' if n==4 else '심장·뇌·장기이식·암 수술 예시')
 lead=f'<strong>{n}종 수술 종류</strong>에는 '+('위 절제, 장 관혈수술, 폐·기관지 관혈수술 등' if n==4 else '심장 내부 관혈수술, 두개내 관혈수술, 수용자의 장기이식, 일부 악성종양 근치수술 등')+'이 포함되는 약관 예시가 있습니다. 아래에서 실제 수술명과 조건을 함께 확인하세요. 장기 이름이나 진단명만으로 종수를 확정하지 않으며, 보험별 적용 약관이 다릅니다.'
 body=tier_content(n,FOUR if n==4 else FIVE)
 if n==4:
  focused=section('worked-example','위 수술을 비교하는 가상 예시','<p>한 사람은 양성 위 병변을 내시경으로 절제했고, 다른 사람은 복강경으로 위 일부를 절제했다고 가정하겠습니다. 둘 다 “위 수술”이지만 시행 행위와 접근 방식이 다릅니다. 첫 수술은 내시경 수술 항목과 정의를, 두 번째는 위 절제 항목과 복강경 주석을 대조합니다. 실제 분류가 4종인지 확인할 때는 이 차이를 보여주는 수술명을 먼저 찾으세요.</p><p>가상의 비교이며 실제 개인의 지급 결과가 아닙니다. 암 근치수술이었다면 위 예시만 적용하지 않고 악성종양 수술표도 따로 확인해야 합니다.</p>')
 else:
  focused=section('worked-example','심장 수술인데 5종이 아닌 경우도 있나요?', '<p>이 예시 약관의 심장 내부 관혈수술과 뇌·심장 부위 카테터 등 경피적 수술은 서로 다른 항목입니다. 따라서 심장 판막을 직접 수술한 기록과 관상동맥 스텐트 시술 기록을 같은 항목에 넣으면 안 됩니다. “심장 치료를 받았다”는 사실보다 실제 행위와 방법이 중요합니다.</p>')+section('cancer-exceptions','암 수술 5종에서 특히 확인할 예외','<p>이 약관은 기타피부암의 관혈적 근치수술과 내시경·경피적 악성종양 수술을 별도 3종으로 두고, 제자리암·경계성종양은 일반 수술표를 적용하도록 안내합니다. 비고형암의 비관혈적 근치수술에는 별도 지침이 있으며, 약을 넣기 위한 중심정맥관 삽입만으로는 5종에 해당한다고 볼 수 없습니다.</p><p>병리 결과의 종양 분류, 실제 시행 치료, 계약상 수술 정의를 함께 확인하세요. 암 진단비와 종수술비는 각각 가입한 담보의 다른 지급 기준을 적용합니다.</p>')
 body=body.replace('{{IMAGE2}}',focused+'{{IMAGE2}}')
 write_page(f'surgery-benefit/{slug}.html',title,f'{n}종 수술의 실제 약관 예시, 방법·제외 조건과 청구서류를 정리합니다. 상품·가입 시기에 따라 종수가 달라지는 점을 확인하세요.',lead,body,new=True,thumb=f'/assets/images/{slug}-thumb-20261214.webp',bodyimgs=['/assets/images/second-tier-surgery-benefit-policy.webp','/assets/images/second-tier-surgery-benefit-records.webp'])

def refresh(stage):
 improve_overview(stage)
 # Add published child pages only; never create links to a not-yet-published article.
 paths=['surgery-benefit/second-tier-surgery-benefit.html','surgery-benefit/third-tier-surgery-classification.html','claims/surgery-claim-documents.html']
 if stage>=4:paths.append('surgery-benefit/fourth-tier-surgery-classification.html')
 if stage>=5:paths.append('surgery-benefit/fifth-tier-surgery-classification.html')
 for path in paths:
  s=BeautifulSoup((ROOT/path).read_text(encoding='utf8'),'html.parser')
  target=s.main.select_one('#related-tiers') or s.main.select_one('#surgery-specific-documents')
  for n in [4,5]:
   if stage>=n:
    slug='fourth' if n==4 else 'fifth';u=f'/surgery-benefit/{slug}-tier-surgery-classification'
    if path[:-5]!=u.lstrip('/') and not target.find('a',href=u):target.append(BeautifulSoup(f'<p><a href="{u}">{n}종 수술 종류와 실제 예시</a></p>','html.parser'))
  (ROOT/path).write_text(str(s),encoding='utf8')
 p=ROOT/'surgery-benefit/index.html';s=BeautifulSoup(p.read_text(encoding='utf8'),'html.parser')
 for n in [4,5]:
  if stage>=n:
   slug='fourth' if n==4 else 'fifth';u=f'/surgery-benefit/{slug}-tier-surgery-classification'
   if not s.main.find('a',href=u):s.main.select_one('.grid').append(BeautifulSoup(f'<a class="card" href="{u}"><span class="card-label">{n}종 수술</span><h3>{n}종 수술 종류와 약관 예시</h3><p>실제 수술명·방법·제외 조건과 청구서류를 확인합니다.</p></a>','html.parser'))
 for a in s.main.select('a[href="/surgery-benefit/surgery-classification"]'):
  h=a.find(['h3','strong'])
  if h:h.string='수술분류표 1~5종 실제 예시'
 for meta in s.select('meta[name="description"]'):meta['content']=meta['content'].replace('1종·2종·3종','1~5종')
 p.write_text(str(s),encoding='utf8')
 # Preserve formatting and all unrelated entries.
 sitemap=(ROOT/'sitemap.xml').read_text(encoding='utf8')
 changed=['surgery-benefit/surgery-classification','surgery-benefit/second-tier-surgery-benefit','surgery-benefit/third-tier-surgery-classification','claims/hospital-receipt-reissue','claims/surgery-claim-documents','guides/ct-mri-image-cd-transfer']
 if stage>=4:changed.append('surgery-benefit/fourth-tier-surgery-classification')
 if stage>=5:changed.append('surgery-benefit/fifth-tier-surgery-classification')
 for path in changed:
  url=BASE+'/'+path
  pattern=r'<url>\s*<loc>'+re.escape(url)+r'</loc>.*?</url>'
  match=re.search(pattern,sitemap,re.S)
  if match:
   entry=match.group()
   if '<lastmod>' in entry:entry=re.sub(r'<lastmod>.*?</lastmod>',f'<lastmod>{DATE}</lastmod>',entry)
   else:entry=entry.replace('</loc>',f'</loc><lastmod>{DATE}</lastmod>',1)
   sitemap=sitemap[:match.start()]+entry+sitemap[match.end():]
  else:sitemap=sitemap.replace('</urlset>',f'  <url><loc>{url}</loc><lastmod>{DATE}</lastmod></url>\n</urlset>')
 (ROOT/'sitemap.xml').write_text(sitemap,encoding='utf8')
 (OUT/'changed.json').write_text(json.dumps([x+'.html' for x in changed],ensure_ascii=False,indent=2),encoding='utf8')

if __name__=='__main__':
 import sys
 stage=int(sys.argv[1])
 if stage==0:improve_tiers();improve_documents()
 if stage in [4,5]:new_tier(stage)
 refresh(stage)
