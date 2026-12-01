"""Fail publication checks if uncontrolled Auto ads loaders return."""
from pathlib import Path
import json
import subprocess
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
catalog = {x['path'].strip('/')+'.html' for x in json.loads((ROOT/'assets/article-catalog.json').read_text('utf-8-sig'))}
files = subprocess.check_output(['git','ls-files','*.html'],cwd=ROOT,text=True).splitlines()
errors=[]
count=0
for name in files:
    if name.startswith(('docs/', 'tmp/')): continue
    soup=BeautifulSoup((ROOT/name).read_text('utf-8'),'html.parser')
    units=soup.select('ins.adsbygoogle')
    if soup.find('script',src=lambda x:x and 'pagead2.googlesyndication.com/pagead/js/adsbygoogle.js' in x):
        errors.append(name+': uncontrolled advertising loader')
    if len(units)>1: errors.append(name+': more than one ad unit')
    if units:
        count+=1
        placement=soup.select('.carelocal-ad-safety')
        if name not in catalog or len(placement)!=1 or units[0].find_parent('main'):
            errors.append(name+': ad is outside allowed article/end-of-main placement')
        elif units[0].find_parent(class_='carelocal-ad-safety')!=placement[0]:
            errors.append(name+': unit is not inside reserved placement')
        if units[0].get('data-ad-slot')!='5847630452': errors.append(name+': unexpected slot')
        if not soup.find('script',src='/assets/article-ad-safety.js?v=20261201'):
            errors.append(name+': missing guarded loader')
        if not soup.find('link',href='/assets/article-ad-safety.css?v=20261201'):
            errors.append(name+': missing reserved-space CSS')
if errors: raise SystemExit('\n'.join(errors))
print(f'Ad placement checks passed: {count} article units, max one per page; no direct Auto ads loaders.')
