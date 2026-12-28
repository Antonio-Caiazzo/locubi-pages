from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, parse_qs
class Check(HTMLParser):
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  assert tag not in ['script','iframe','form']
  if tag=='html':assert a['lang']==lang
  if tag=='h1':self.h+=1
  for key in ['href','src']:
   if not a.get(key):continue
   u=urlsplit(a[key])
   if u.scheme=='mailto':
    assert u.path=='locubi.support@gmail.com'
    if 'body' in parse_qs(u.query):self.request=True
   elif u.scheme:assert u.scheme=='https'
   elif u.path:
    target=(p.parent/u.path).resolve()
    assert target.is_relative_to(Path.cwd())
    assert (target/'index.html' if target.is_dir() else target).is_file(),target
files=list(Path('.').rglob('index.html'))
assert len(files)==25
for p in files:
 lang=p.parts[0] if p.parts[0] in ('fr','en','de','es') else 'it'
 c=Check()
 c.h=0
 c.request=False
 c.feed(p.read_text())
 assert c.h==1
 assert c.request==('delete-account' in p.parts)
print('25 pages, internal links, locale, deletion requests and contact address OK')
