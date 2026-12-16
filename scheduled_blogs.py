from pathlib import Path
from datetime import datetime
from html import escape
import json,re,xml.etree.ElementTree as ET
root=Path(__file__).parent/'dist'
origin='https://creamchargersdubai.com'
posts=json.loads((root.parent/'editorial/scheduled-blogs.json').read_text())
def route(lang,path=''):return ('/'+lang if lang!='en' else '')+'/'+path
def e(s):return escape(s,quote=True)
def edit_meta(prefix,key,value):
 pattern=r'<meta '+key+r' content="[^"]*"\s*/?>'
 tag=f'<meta {key} content="{e(value)}">'
 return re.sub(pattern,lambda _:tag,prefix) if re.search(pattern,prefix) else prefix.replace('</head>',tag+'</head>')
for p in posts:
 if not p['datePublished'] or datetime.fromisoformat(p['publishAt'])>datetime.now().astimezone() or datetime.fromisoformat(p['datePublished'])>datetime.now().astimezone():continue
 slug=p['slug']; image=p['photo']; date=datetime.fromisoformat(p['datePublished']); label=date.strftime('%d / %m / %Y')
 for lang,c in p['languages'].items():
  home=(root/route(lang).lstrip('/')/'index.html').read_text()
  # Existing header and footer preserve language layout and WhatsApp prefill.
  prefix=home.split('<main')[0];footer=home[home.index('<footer'):]
  prefix=re.sub(r'<title>.*?</title>',lambda _:'<title>'+e(c['title'])+' | Smartwhip Dubai</title>',prefix)
  for key,v in [('name="description"',c['description']),('property="og:title"',c['title']),('property="og:description"',c['description']),('property="og:image"',origin+image),('property="og:url"',origin+route(lang,slug)),('property="og:type"','article')]:prefix=edit_meta(prefix,key,v)
  prefix=re.sub(r'<link rel="(?:alternate|canonical)"[^>]*>','',prefix)
  prefix=re.sub(r'<!-- SEO SCHEMA -->.*?<!-- SEO SCHEMA END -->','',prefix,flags=re.S)
  prefix=re.sub(r'<script[^>]*type="application/ld\+json"[^>]*>.*?</script>','',prefix,flags=re.S)
  url=origin+route(lang,slug)
  tags=f'<link rel="canonical" href="{url}"><link rel="stylesheet" href="/whipzilla-blog.css">'
  tags+=''.join(f'<link rel="alternate" hreflang="{l}" href="{origin+route(l,slug)}">' for l in p['languages'])
  tags+=f'<link rel="alternate" hreflang="x-default" href="{origin+route("en",slug)}">'
  schema={'@context':'https://schema.org','@type':'BlogPosting','headline':c['title'],'description':c['description'],'datePublished':p['datePublished'],'dateModified':p['datePublished'],'inLanguage':lang,'author':{'@type':'Organization','name':'Smartwhip Dubai'},'publisher':{'@type':'Organization','name':'Smartwhip Dubai'},'image':origin+image,'mainEntityOfPage':url}
  prefix=prefix.replace('</head>',tags+'<script type="application/ld+json">'+json.dumps(schema,ensure_ascii=False)+'</script></head>')
  for l in p['languages']:prefix=prefix.replace(f'href="{route(l)}" lang="{l}"',f'href="{route(l,slug)}" lang="{l}"')
  wa=re.search(r'href="(https://wa.me/[^"]+)"',home)[1]
  flags={'en':'🇬🇧 English','nl':'🇳🇱 Nederlands','fr':'🇫🇷 Français'}
  bar='<nav class="whipzilla-blog-languages" aria-label="Language">'+''.join(f'<a href="{route(l,slug)}" lang="{l}" hreflang="{l}"'+(' aria-current="page"' if l==lang else '')+'>'+flags[l]+'</a>' for l in flags)+'</nav>'
  image_width=p.get('photoWidth',1024)
  image_height=p.get('photoHeight',1536)
  image_style=f' style="max-width:{image_width}px;margin-inline:auto"' if 'photoWidth' in p else ''
  card_style=f'object-fit:contain;max-width:{image_width}px;margin-inline:auto' if 'photoWidth' in p else 'object-fit:contain'
  body=f'<main><article class="article blog-article whipzilla-blog">{bar}<div class="crumb"><a href="{route(lang,"blog/")}">{e(c["back"])}</a></div><p class="eyebrow">{label}</p><h1>{e(c["title"])}</h1><p class="blog-lead">{e(c["lead"])}</p><figure class="whipzilla-blog-image"><img src="{image}" alt="{e(c["photoAlt"])}" width="{image_width}" height="{image_height}" loading="lazy"{image_style}></figure>'
  for h,t in c['sections']:body+=f'<h2>{e(h)}</h2><p>{e(t)}</p>'
  body+=f'<p><a href="{e(p["source"])}">{e(c["manual"])}</a></p><h2>{e(c["products"])}</h2><div class="area-links"><a href="{route(lang,"smartwhip-silver/")}">Smartwhip Silver</a><a href="{route(lang,"cream-deluxe-cylinder/")}">Cream Deluxe</a><a href="{route(lang,"blog/whipzilla-original-dubai/")}">Whipzilla Original</a></div><div class="actions"><a class="btn" href="{wa}">{e(c["contact"])}</a></div></article></main>'
  dest=root/route(lang,slug).lstrip('/');dest.mkdir(parents=True,exist_ok=True);(dest/'index.html').write_text(prefix+body+footer)
  listing=root/route(lang,'blog/').lstrip('/')/'index.html';s=listing.read_text()
  marker='SCHEDULED BLOG '+slug
  s=re.sub(r'<!-- '+re.escape(marker)+r' -->.*?<!-- /'+re.escape(marker)+r' -->','',s,flags=re.S)
  card=f'<!-- {marker} --><article class="blog-card"><img src="{image}" alt="{e(c["photoAlt"])}" loading="lazy" style="{card_style}"><div><span class="eyebrow">{label}</span><h2>{e(c["title"])}</h2><p>{e(c["lead"])}</p><a class="btn outline" href="{route(lang,slug)}">{e(c["read"])}</a></div></article><!-- /{marker} -->'
  idx=s.index('</h1>')+len('</h1>');listing.write_text(s[:idx]+card+s[idx:])
  sitemap=root/'sitemap.xml';s=sitemap.read_text()
  if url not in s:s=s.replace('</urlset>','<url><loc>'+url+'</loc></url></urlset>')
  ET.fromstring(s);sitemap.write_text(s)
