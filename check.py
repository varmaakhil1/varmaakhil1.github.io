from pathlib import Path
from html.parser import HTMLParser
class Check(HTMLParser):
 def handle_starttag(self,tag,attrs):
  d=dict(attrs)
  if tag=='img':assert 'alt' in d
  for k in ('href','src'):
   v=d.get(k,'')
   if v and not v.startswith('https:'):
    path,_,frag=v.partition('#')
    target=Path(path) if path else page
    assert target.is_file(),v
    if frag:assert 'id="'+frag+'"' in target.read_text(encoding='utf8')
for page in Path('.').glob('*.html'):
 Check().feed(page.read_text(encoding='utf8'))
