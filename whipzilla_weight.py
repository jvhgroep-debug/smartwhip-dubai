"""Apply the owner's confirmed 4.5 kg product label to all Whipzilla text."""
from pathlib import Path
from urllib.parse import urlsplit,parse_qs,quote
import re,json
root=Path(__file__).parent/'dist'
pattern=r'Whipzilla (?:Original|Origineel)(?: \(4[.,]5 kg\))?'
updated=[]
for p in root.rglob('*.html'):
 s=p.read_text()
 if 'whipzilla' not in s.lower():continue
 lang='en'
 m=re.search(r'<html[^>]*lang="([^"]+)"',s)
 if m:lang=m.group(1)
 name='Whipzilla Original ('+('4.5 kg' if lang=='en' else '4,5 kg')+')'
 new=re.sub(pattern,lambda _:name,s)
 def order_link(m):
  url=m.group(0)
  if 'text=' not in url:return url
  message=parse_qs(urlsplit(url).query).get('text',[''])[0]
  if not re.search(pattern,message):return url
  message=re.sub(pattern,lambda _:name,message)
  return url.split('?')[0]+'?text='+quote(message)
 new=re.sub(r'https://wa\.me/[^"\s<>]+',order_link,new)
 if 'blog/whipzilla-original-dubai' in str(p):new=new.replace('"dateModified": "2026-12-12T10:45:00+04:00"','"dateModified": "2026-12-13T12:00:00+04:00"')
 if new!=s:p.write_text(new);updated.append(str(p.relative_to(root.parent)))
print(json.dumps(updated))
