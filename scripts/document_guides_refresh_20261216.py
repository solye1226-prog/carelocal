"""Targeted revisions of three existing document guides; no advertising changes."""
from pathlib import Path
from bs4 import BeautifulSoup
import json, re, shutil

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'docs/document-guides-refresh-2026-12-16'
OUT.mkdir(parents=True,exist_ok=True)

def fragment(html):
    return BeautifulSoup(html,'html.parser')

def replace_contents(node,html):
    node.clear()
    for child in list(fragment(html).contents): node.append(child)

def insert_before(node,html):
    for child in list(fragment(html).contents): node.insert_before(child)

def table(headers,rows):
    return '<table class="recovery-comparison"><thead><tr>'+''.join(f'<th scope="col">{h}</th>' for h in headers)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td><span aria-hidden="true" class="cell-label">{h}</span>{v}</td>' for h,v in zip(headers,row))+'</tr>' for row in rows)+'</tbody></table>'

POSTS=[
('claims/hospital-receipt-reissue.html','병원 영수증 재발급: 온라인 신청·방문 준비물과 실비 청구',
'병원 영수증 재발급의 온라인·방문 신청 순서, 가족 대리 신청 준비와 진료일 확인 방법을 정리합니다. 카드전표와 병원 영수증의 차이도 확인하세요.',
'<strong>병원 영수증 재발급은 진료받은 병원의 홈페이지·앱에서 발급 대상인지 확인하거나 원무·제증명 창구에 신청하면 됩니다.</strong> 실비 청구용이라면 서류 이름을 “진료비 계산서·영수증”으로 지정하고 진료일이나 입원 기간을 알려주세요. 온라인 제공 여부와 대리 신청 준비물은 병원마다 다르며, 카드전표를 다시 출력하는 것과는 다릅니다.'),
('guides/ct-mri-image-cd-transfer.html','MRI·CT CD 발급 비용·준비물: 판독지와 타병원 등록 방법',
'MRI·CT CD 발급 비용과 본인·대리인 준비물, 판독지와의 차이 및 다른 병원 외부영상 등록 순서를 안내합니다. 서울대병원 비용은 병원별 예시입니다.',
'<strong>MRI·CT CD는 촬영한 병원에 검사 날짜와 부위를 지정해 발급받는 영상 사본이며, 판독지는 의사가 영상 소견을 적은 별도 문서입니다.</strong> 서울대병원 안내는 CD 1장 1만 원, DVD 1장 2만 원입니다. 다른 병원 진료에 사용할 때는 영상·판독지 준비와 받는 병원의 외부영상 등록을 각각 확인해야 합니다. 실제 비용·매체·신청 방식은 발급 병원에 따라 다릅니다.'),
('guides/tertiary-hospital-referral-checkup.html','진료의뢰서 발급·유효기간: 대학병원 제출과 검진결과서 차이',
'상급종합병원 진료의뢰서 발급 경로와 유효기간, 의사소견이 있는 검진결과서 인정 조건을 설명합니다. 건강보험·의료급여와 원본 제출을 구분하세요.',
'<strong>상급종합병원 진료의뢰서는 진료받은 병·의원에서 의사의 진료 판단에 따라 발급받아, 방문할 병원에 제출하는 서류입니다.</strong> 건강보험 진료가 목적이라면 요양급여의뢰서 또는 상급종합병원 진료가 필요하다는 의사소견이 있는 검진결과서를 준비합니다. 숫자만 적힌 결과표나 일반 소견서가 자동으로 대신하는 것은 아닙니다. 건강보험과 의료급여는 제출 절차·기한을 구분해야 합니다.')]

for path,title,description,lead in POSTS:
    file=ROOT/path
    backup=OUT/'before'/path
    backup.parent.mkdir(parents=True,exist_ok=True)
    if not backup.exists(): shutil.copy2(file,backup)
    soup=BeautifulSoup(file.read_text(encoding='utf8'),'html.parser')
    soup.title.string=title
    soup.h1.clear();soup.h1.string=title
    for key in ['description','og:title','og:description','twitter:title','twitter:description']:
        attr='property' if key.startswith('og:') else 'name'
        tag=soup.find('meta',attrs={attr:key})
        if tag: tag['content']=title if 'title' in key else description
    for tag in soup.select('script[type="application/ld+json"]'):
        data=json.loads(tag.string)
        if data.get('@type')=='Article':
            data.update(headline=title,description=description,dateModified='2026-12-16')
            tag.string=json.dumps(data,ensure_ascii=False)
    replace_contents(soup.select_one('.lead'),lead)
    main=soup.main
    classes=main.get('class',[])
    if 'editorial-resume' not in classes: classes.append('editorial-resume')
    main['class']=classes
    if not soup.select_one('link[href^="/assets/editorial-resume.css"]'):
        soup.head.append(fragment('<link rel="stylesheet" href="/assets/editorial-resume.css?v=20261214"/>'))
    if not soup.select_one('link[href="/assets/recovery-comparison.css"]'):
        soup.head.append(fragment('<link rel="stylesheet" href="/assets/recovery-comparison.css"/>'))
    if not main.select_one('.byline'):
        soup.h1.insert_after(fragment('<p class="byline">작성·수정: 케어로컬 사이트 운영자 · <a href="/legal/contact">내용 수정 요청</a></p>'))

    if path.startswith('claims/'):
        sec=soup.select_one('#where')
        replace_contents(sec,'<h2>병원 영수증 재발급 온라인·방문 신청 순서</h2><ol><li><strong>온라인:</strong> 진료받은 병원 공식 홈페이지·앱에서 증명서 발급 메뉴를 찾습니다. 로그인·본인 인증 후 영수증 제공 여부와 해당 진료일을 확인하고 출력·저장합니다. 메뉴에 없다면 원무과에 발급 경로를 문의합니다.</li><li><strong>방문:</strong> 원무·제증명 창구에 진료일 또는 입원 기간과 필요한 서류 이름을 전달합니다. 본인 신분 확인 자료, 대리 신청 구비서류, 발급 가능 시간을 미리 확인하세요.</li><li><strong>수령 후:</strong> 환자·병원·진료일·금액을 확인합니다. 세부내역서도 요구받았다면 같은 진료일 자료를 따로 요청합니다.</li></ol><p>서울대병원은 외래 영수증을 대한외래 지하 2층 제증명 창구 등에서, 입원 영수증을 본원 2층 입원원무 창구 등에서 발급하며 인터넷 증명서 발급도 안내합니다. 다른 병원에 같은 위치·방식이 적용되는 것은 아닙니다.</p><a class="button" href="https://www.snuh.org/content/M002005004.do" rel="noopener" target="_blank">서울대병원 영수증 재발급 장소 확인</a> <a class="button" href="https://sdoc.snuh.org/" rel="noopener" target="_blank">서울대병원 온라인 증명서 발급</a>')
        insert_before(soup.select_one('#check'),'<section id="fee-date"><h2>재발급 비용·오래된 진료일은 어떻게 확인하나요?</h2><p>재발급이 언제나 무료라고 단정하지 마세요. 병원과 서류 종류, 온라인 발급 방식에 따라 비용 안내를 확인해야 합니다. 영수증·세부내역서·진단서를 한꺼번에 신청하지 말고 제출처가 필요한 자료부터 고르면 불필요한 발급을 줄일 수 있습니다.</p><p>오래된 진료일이 홈페이지에서 조회되지 않는다면 즉시 발급 불가로 판단하지 말고 원무과에 해당 기간의 발급 가능 여부를 문의하세요. 병원이 폐업한 경우도 일반 온라인 재출력과 다른 상황이므로 관할 보건소에 기록 이관 여부와 확인 경로를 문의하고, 보험사에는 대체 자료 인정 여부를 확인합니다.</p></section>')
        related=soup.select_one('#related ul')
        related.append(fragment('<li><a href="/silbi/hospital-receipt-vs-payment-certificate">진료비 납입확인서와 영수증 차이</a></li>'))
        insert_before(soup.select_one('.article-actions'),'<section id="sources"><h2>공식 확인처</h2><ul><li><a href="https://www.snuh.org/content/M002005004.do" target="_blank" rel="noopener">서울대병원 진료비계산서: 방문·인터넷 재발급 안내</a></li><li><a href="https://www.snuh.org/content/M002005006.do" target="_blank" rel="noopener">서울대병원 사본발급: 신청인별 구비서류</a></li></ul></section>')
    elif 'ct-mri' in path:
        replace_contents(soup.select_one('#read-1'),'<h2>MRI·CT CD 발급 방법: 촬영 병원에 날짜·부위를 지정하세요</h2><ol><li>촬영한 병원의 의무기록·영상 발급 창구에서 신청 경로를 확인합니다.</li><li>“어느 날짜의 어느 부위 MRI 또는 CT”인지 지정하고, 비교할 이전 영상도 필요한지는 진료할 병원에 확인합니다.</li><li>영상 사본과 판독지의 발급 항목을 각각 확인하고 본인·대리인 구비서류를 준비합니다.</li><li>받은 매체의 환자·검사일·부위를 확인한 뒤 방문 병원의 외부영상 등록 절차를 따릅니다.</li></ol><p><strong>온라인 증명서 발급과 영상 CD 발급은 같은 서비스가 아닙니다.</strong> 분당서울대병원은 영상자료 CD를 방문 발급 대상으로 안내합니다. 종이 증명서가 인터넷으로 된다고 영상 파일도 바로 내려받을 수 있다고 생각하지 마세요. <a href="https://www.snubh.org/personal/certi/ctfIssue00.do" target="_blank" rel="noopener">분당서울대병원 증명서·영상 발급 안내</a></p>')
        sec=soup.select_one('#read-4')
        sec.h2.string='MRI·CT CD 대리발급 준비물: 가족과 일반 대리인을 구분하세요'
        sec.append(fragment(table(['신청인','서울대병원 공식 안내의 기본 준비','주의할 상황'],[
            ('환자 본인','본인 신분증','미성년자는 나이·의사능력과 신청 주체를 별도 확인'),
            ('동의를 받은 친족','신청인 신분증, 친족관계 자료, 환자가 서명한 동의서','배우자·직계존비속 등 안내 대상인지 확인'),
            ('그 밖의 대리인','환자 신분증 사본, 신청인 신분증, 동의서, 위임장','형제자매·지인 등은 친족 항목과 동일하게 처리하지 않음')
        ])+'<p>위 표는 동의 가능한 환자의 기본 상황을 줄인 안내입니다. 미성년자·사망·의식불명 등은 별도 조건과 서류가 있으므로 <a href="https://www.snuh.org/content/M002005006.do" target="_blank" rel="noopener">병원 공식 신청인별 전체 표</a>를 이용하세요.</p>'))
        soup.select_one('#read-2 h2').string='타병원 MRI·CT CD 등록: 예약만으로 영상이 전달되지는 않습니다'
        soup.select_one('#read-2').append(fragment('<p>발급 병원에서 CD를 받는 것과 진료할 병원에 영상을 등록하는 것은 별개입니다. 접수한 뒤에도 인식되지 않거나 다른 검사만 들어 있다면 등록 담당 창구에 알리고 발급 병원에 재확인을 요청하세요. CD를 가져왔다는 사실만으로 재촬영이 불필요하다고 보장할 수 없으며, 진료에 필요한 검사는 의료진이 판단합니다.</p>'))
        soup.select_one('#related ul').append(fragment('<li><a href="/guides/tertiary-hospital-referral-checkup">진료의뢰서와 검진결과서 제출 기준</a></li>'))
    else:
        # Replace the shorter old guide with a focused procedure, preserving image and related-link blocks.
        oldfigures=[str(x) for x in main.select('figure')]
        specific=[str(main.select_one('#'+x)) for x in ['hospital-specific-links','hospital-services20-links'] if main.select_one('#'+x)]
        breadcrumb=str(main.select_one('.breadcrumb'));byline=str(main.select_one('.byline'))
        html=breadcrumb+f'<h1>{title}</h1>'+byline+f'<p class="lead">{lead}</p>'+oldfigures[0]
        html+='<section id="issue"><h2>진료의뢰서 발급 방법: 진료받은 병·의원에서 상담합니다</h2><ol><li>방문할 병원과 진료과, 예약일을 확인합니다.</li><li>현재 진료받는 병·의원 또는 검진기관에 결과를 보여주고 상급종합병원 진료 필요성에 대해 상담합니다. 발급 여부와 기재 내용은 의사가 판단합니다.</li><li>발급받은 서류의 환자 정보와 진료소견을 확인합니다. 발급 비용·수령 방식은 해당 기관에 문의하세요.</li><li>예약한 병원에 원본 제출과 전자 의뢰 접수 방법을 확인합니다. 예약 완료와 의뢰서 접수 완료를 구분합니다.</li></ol><p>일반 소견서를 받았다고 요양급여의뢰서를 준비한 것과 같다고 보지 마세요. 서울대병원은 일반 소견서로 갈음할 수 없다고 안내합니다. <a href="https://www.snuh.org/content/M002005001.do" target="_blank" rel="noopener">서울대병원 진료의뢰서·원본 제출 안내</a></p></section>'
        html+='<section id="report"><h2>진료의뢰서·검진결과서·영상 CD 차이</h2>'+table(['자료','역할','제출 전 확인'],[
            ('요양급여의뢰서','다른 의료기관 진료를 의뢰하는 자료','방문 진료과 관련 소견과 원본·전자 접수 방식'),
            ('의사소견이 있는 검진결과서','상급종합병원 진료 필요성이 적힌 건강진단·검진 자료','단순 수치표가 아니라 필요한 의사소견이 있는지 병원에 확인'),
            ('일반 소견서','진료 의견을 적은 문서','요양급여의뢰서와 자동으로 동일하게 취급하지 않음'),
            ('영상 CD·판독지','검사 영상과 영상 소견 자료','의뢰서 대신이 아니라 진료를 위한 추가 자료')
        ])+'<p>분당서울대병원도 건강보험 환자에게 요양급여의뢰서 원본 또는 진료소견이 기재된 검진결과서를 안내합니다. 인정 여부는 실제 서류 내용과 방문 기관의 접수 기준을 대조하세요. <a href="https://www.snubh.org/medical/out/clinic03.do" target="_blank" rel="noopener">분당서울대병원 진료의뢰서 안내</a></p></section>'+oldfigures[1]
        html+='<section id="difference"><h2>진료의뢰서 유효기간: 건강보험과 의료급여는 다릅니다</h2>'+table(['구분','서울대병원 공식 안내','준비할 때 확인'],[
            ('건강보험 요양급여의뢰서','별도 유효기간은 없으나 최근 상태 자료를 권고','오래된 서류·진료과 변경은 예약 병원에 확인'),
            ('의료급여의뢰서','발급일부터 7일 이내 제출, 공휴일 제외','자격과 발급 기관·진료일·실제 제출일을 별도 확인')
        ])+'<p>“대학병원 의뢰서는 모두 7일”이라고 생각하지 마세요. 의료급여는 건강보험과 진료 절차가 다르며, 분당서울대병원은 2차 의료급여기관에서 발급한 원본을 진료 당일 제출하도록 안내합니다. 본인 자격에 맞는 안내를 받는 것이 우선입니다.</p></section>'
        html+='<section id="missing"><h2>진료의뢰서 없이 진료하면 건강보험 적용은?</h2><p>서울대병원은 의뢰서 미제출 시 진료 자체는 가능하지만 건강보험 수가 전액을 본인이 부담하고, 이후 의뢰서 제출일부터 보험 적용을 받는다고 안내합니다. 서류를 나중에 냈다고 이전 진료비가 자동으로 소급 환불된다고 보장하지 않습니다.</p><p>응급환자·분만 등 예외도 있지만 단순히 응급실을 방문했다는 사실만으로 해당하지는 않습니다. 예외 적용과 이미 낸 진료비 정산은 병원 원무 창구에 확인하세요. 여기서 말하는 건강보험 적용은 민간 실비보험 지급 여부와 별개입니다.</p></section>'+oldfigures[2]
        html+='<section id="visit"><h2>대학병원 방문 전 준비물 체크리스트</h2><ul><li>예약한 병원이 상급종합병원인지, 본인 자격이 건강보험인지 의료급여인지 확인합니다.</li><li>의뢰서 또는 인정 가능한 검진결과서와 신분 확인 자료를 준비합니다.</li><li>의뢰서의 진료과·소견과 원본 제출 방법을 확인합니다.</li><li>기존 영상 CD·판독지·복용약 정보 중 진료에 필요한 자료를 별도로 준비합니다.</li><li>진료 전에 의뢰서 접수와 건강보험 적용 상태를 확인합니다.</li></ul></section>'
        html+='<section id="example"><h2>검진결과서만 가지고 예약한 가상 예시</h2><p>검진결과표에 “이상 수치”만 적혀 있고 대학병원 진료를 예약한 상황을 가정하겠습니다. 예약이 됐다는 이유로 서류가 인정됐다고 보지 말고, 진료소견이 있는 결과서인지 예약 병원에 확인합니다. 부족하다면 검진기관이나 진료받는 의원에서 상담해 필요한 서류를 준비합니다. 이 예시는 특정 환자에 대한 진료·보험 판단이 아닙니다.</p></section>'
        html+='<section id="request"><h2>예약 병원에 문의할 내용</h2><blockquote>__과 __일 진료 예약자이고 건강보험(또는 의료급여) 환자입니다. 가지고 있는 것은 __기관의 __서류입니다. 이 서류로 접수할 수 있나요? 의뢰서 원본이나 전자 의뢰가 별도로 필요한지, 방문 전 어디에 제출해야 하는지 알려주세요.</blockquote></section>'
        html+='<section id="related"><h2>진료 전 함께 준비할 서류</h2><ul><li><a href="/guides/ct-mri-image-cd-transfer">MRI·CT CD 발급과 타병원 등록</a></li><li><a href="/claims/hospital-receipt-reissue">진료 후 병원 영수증 재발급</a></li><li><a href="/checkups/health-checkup-confirmatory-test">건강검진 확진검사 지원 기준</a></li></ul></section>'
        html+='<section id="sources"><h2>공식 확인처</h2><ul><li><a href="https://www.snuh.org/content/M002005001.do" target="_blank" rel="noopener">서울대병원: 의뢰서 유효기간·검진결과서·미제출 안내</a></li><li><a href="https://www.snubh.org/medical/out/clinic03.do" target="_blank" rel="noopener">분당서울대병원: 건강보험·의료급여 제출 기준</a></li></ul></section>'+''.join(specific)
        replace_contents(main,html)
        main['class']=['section','article-body','insurance-series-article','editorial-resume']
    file.write_text(str(soup),encoding='utf8')

sitemap=ROOT/'sitemap.xml'
text=sitemap.read_text(encoding='utf8')
for path,_,_,_ in POSTS:
    url='https://hospital.hbuby.com/'+path.removesuffix('.html')
    pattern=r'(<url>\s*<loc>'+re.escape(url)+r'</loc>)(.*?)(</url>)'
    def update(m):
        middle=m[2]
        middle=re.sub(r'<lastmod>.*?</lastmod>','<lastmod>2026-12-16</lastmod>',middle) if '<lastmod>' in middle else '<lastmod>2026-12-16</lastmod>'+middle
        return m[1]+middle+m[3]
    text,count=re.subn(pattern,update,text,flags=re.S)
    assert count==1,(path,count)
sitemap.write_text(text,encoding='utf8')
(OUT/'changed.json').write_text(json.dumps([p[0] for p in POSTS],ensure_ascii=False,indent=2),encoding='utf8')
print('Updated three guides and sitemap lastmod.')
