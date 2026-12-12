"""Leave quantity empty in prepared WhatsApp messages until a visitor enters it."""
from pathlib import Path
from urllib.parse import urlsplit,parse_qs,quote
import re
root=Path(__file__).parent/'dist'
old_js='const n=Math.max(1,Math.min(1000,Number(this.value)||1));'
new_js="const n=this.value.trim()===''?'':Math.max(1,Math.min(1000,Number(this.value)||1));"
def blank_url(match):
 url=match.group(0)
 if 'text=' not in url:return url
 text=parse_qs(urlsplit(url).query).get('text',[''])[0]
 new=re.sub(r'(?m)^((?:Quantity|Aantal|Quantité)[ \t]*:[ \t]*)1[ \t]*(?=\r?$)',r'\1',text)
 return url if new==text else url.split('?')[0]+'?text='+quote(new)
count=0
for p in root.rglob('*.html'):
 s=p.read_text();new=re.sub(r'https://wa\.me/[^"\s<>]+',blank_url,s)
 new=re.sub(r'(<input\b[^>]*\bid="qty"[^>]*\bvalue=")1(")',r'\1\2',new)
 new=new.replace(old_js,new_js)
 if new!=s:p.write_text(new);count+=1
print(f'Removed default quantity 1 from {count} pages; explicit customer quantity selection still works.')
