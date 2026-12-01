"""Replace sitewide Auto ads loaders with a bounded article-only placement.

Uses the catalog as an eligibility boundary and preserves existing HTML bytes
outside the removed loader, added head assets, and end-of-main placement.
"""
from pathlib import Path
import json
import re
import subprocess
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'docs/ad-safety-2026-12-01'
LOADER = re.compile(r'<script\b(?=[^>]*\bsrc=["\']https://pagead2\.googlesyndication\.com/pagead/js/adsbygoogle\.js\?client=ca-pub-2258793659580551["\'])[^>]*>\s*</script>', re.I)
ASSETS = ('<link rel="stylesheet" href="/assets/article-ad-safety.css?v=20261201">'
          '<script defer src="/assets/article-ad-safety.js?v=20261201"></script>')
PLACEMENT = '''
<aside class="carelocal-ad-safety" aria-label="광고">
  <span class="carelocal-ad-label">광고</span>
  <div class="carelocal-ad-space">
    <ins class="adsbygoogle" style="display:inline-block;width:300px;height:250px" data-ad-client="ca-pub-2258793659580551" data-ad-slot="5847630452"></ins>
  </div>
</aside>
'''

def main():
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    catalog = json.loads((ROOT/'assets/article-catalog.json').read_text('utf-8-sig'))
    article_files = {x['path'].strip('/')+'.html' for x in catalog}
    tracked = subprocess.check_output(['git','ls-files','*.html'], cwd=ROOT, text=True).splitlines()
    rows = []
    for name in tracked:
        if name.startswith(('docs/', 'tmp/')): continue
        p = ROOT/name
        original = p.read_bytes().decode('utf-8')
        if 'carelocal-ad-safety' in original:
            raise RuntimeError('Already migrated; do not duplicate: '+name)
        if not LOADER.search(original): continue
        soup = BeautifulSoup(original, 'html.parser')
        main_tag = soup.find('main')
        # Count editorial paragraphs only, excluding nav, CTA text, link lists,
        # tables and headings. Thin guides stay ad-free.
        paragraphs = []
        if main_tag:
            for paragraph in main_tag.find_all('p'):
                if paragraph.find_parent(['nav','aside','footer']): continue
                if paragraph.find_parent(class_=re.compile(r'cta|actions|related|breadcrumb|source')): continue
                paragraphs.append(paragraph.get_text(' ',strip=True))
        prose_chars = len(''.join(paragraphs))
        eligible = name in article_files and prose_chars >= 1600 and bool(main_tag) and bool(soup.find('h1'))
        if soup.select('ins.adsbygoogle'): raise RuntimeError('Existing manual unit: '+name)
        updated, removed = LOADER.subn('', original)
        if removed != 1: raise RuntimeError('Unexpected loader count: '+name)
        if eligible:
            if updated.lower().count('</main>') != 1: raise RuntimeError('Ambiguous main: '+name)
            updated = re.sub(r'</head>', ASSETS+'</head>', updated, count=1, flags=re.I)
            updated = re.sub(r'</main>', '</main>'+PLACEMENT, updated, count=1, flags=re.I)
        rows.append(dict(file=name, prose_chars=prose_chars, manual_units=1 if eligible else 0))
        if args.apply:
            backup=OUT/'before'/name
            backup.parent.mkdir(parents=True,exist_ok=True)
            backup.write_bytes(original.encode('utf-8'))
            p.write_bytes(updated.encode('utf-8'))
    OUT.mkdir(parents=True,exist_ok=True)
    (OUT/('migration.json' if args.apply else 'migration-plan.json')).write_text(json.dumps(rows,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(dict(apply=args.apply,total=len(rows),one_unit=sum(x['manual_units'] for x in rows),ad_free=sum(not x['manual_units'] for x in rows))))

if __name__ == '__main__': main()
