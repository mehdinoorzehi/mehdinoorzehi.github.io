from pathlib import Path
from html import escape
import json,hashlib,base64,io
from functools import lru_cache
from PIL import Image
base='https://mehdinoorzehi.ir'
assets=Path('assets/work')
font=base64.b64encode(Path('_portfolio/fa.woff2').read_bytes()).decode()
sheet=Path('_portfolio/main.css').read_text()
metrics=Path('assets/js/metrics.0e0aed62c5d8.js').read_text()
thumbs=Path('assets/thumbs')
thumbs.mkdir(exist_ok=True)
@lru_cache(None)
def preview(path,width,inline,quality=73):
 with Image.open(path) as im:
  im.thumbnail((width, width*2))
  buf=io.BytesIO()
  im.save(buf,'WEBP',quality=quality)
  data=buf.getvalue()
 if inline:
  return 'data:image/webp;base64,'+base64.b64encode(data).decode()
 dest=thumbs/(hashlib.sha256(data).hexdigest()[:16]+'.webp')
 dest.write_bytes(data)
 return '/'+str(dest)
work=[s.split('|') for s in Path('_portfolio/work.txt').read_text().splitlines()]
urls=[]
portraits=['assets/portraits/mehdi-noorzehi-'+key+'.v2.webp' for key in ('office','courtyard','formal','arch','library','coast','skyline','forest','cafe','dunes','mono','museum')]
profile=portraits[2]
def image(path,alt,lazy=True,src=None):
 w,h=Image.open(path).size
 if path==profile and not src:src=preview(path,250,True,60)
 src=src or "/"+str(path)
 bg=f' style="background-image:url({preview(path,32,True,30)})"' if src.startswith('/') else ''
 return f'<img{bg} decoding="async" src="{src}" width="{w}" height="{h}" alt="{escape(alt)}" loading="{"lazy" if lazy else "eager"}">'
mark='<svg viewBox="0 0 36 36" fill="none" aria-hidden="true"><path fill="#57ddff" d="M2 18 17 3h10L12 18l5 5-5 5z"/><path fill="#459bff" d="M15 18 26 7l6 6-11 11z"/><path fill="#2766da" d="m15 25 6-6 12 12H21z"/></svg>'
globe='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><circle cx="12" cy="12" r="10"/><ellipse cx="12" cy="12" rx="4" ry="10"/><path d="M2 12h20"/></svg>'
for en in (0,1):
 def t(f,e):return (f,e)[en]
 lang=t('fa','en')
 css=sheet.split('\n',1)[1] if en else sheet.replace('url(vazir.v1.woff2)',f'url(data:font/woff2;base64,{font})')
 root=t('/','/en/')
 name=t('مهدی نورزهی','Mehdi Noorzehi')
 role=t('توسعه‌دهنده نرم‌افزار و متخصص فلاتر','Software developer and Flutter specialist')
 bio=t('اپلیکیشن موبایل، وب‌سایت و پنل مدیریت می‌سازم. تخصص اصلی‌ام فلاتر است و از طراحی رابط کاربری تا اتصال به سرویس‌های سمت سرور روی محصول کار می‌کنم.','I build mobile apps, websites and dashboards. Flutter is my specialty. My work ranges from interface design to connecting apps with backend services.')
 projects=t('پروژه‌ها','Projects')
 contact=t('تماس','Contact')
 about=t('درباره من','About')
 links=[('',t('خانه','Home')),('projects/',projects),('about/',about),('contact/',contact)]
 def device():
  return f'''<div class="stage"><div class="phone"><div class="screen">{image(profile,name,False)}<div class="code" aria-hidden="true"><i>class</i> <b>Mehdi</b> {{<br> &nbsp; <i>final</i> stack = [<br> &nbsp; &nbsp; <span>'Flutter', 'Web'</span><br> &nbsp; ];<br>}}</div></div></div><span class="chip flutter">{mark}Flutter</span><span class="chip dev"><b>&lt;/&gt;</b> Web</span></div>'''
 def page(path,title,desc,body,photo=profile,kind='WebPage'):
  url=base+root+path
  urls.append(url)
  nav=''.join(f'<a href="{root}{p}" '+('aria-current="page"' if p==path or (p=='projects/' and path.startswith(p)) else '')+'>'+v+'</a>' for p,v in links)
  alt=''.join(f'<link rel="alternate" hreflang="{l}" href="{base}{x}{path}">' for l,x in [('fa','/'),('en','/en/'),('x-default','/')])
  person=dict(name=name,alternateName=t('Mehdi Noorzehi','مهدی نورزهی'),jobTitle=role,url=base+root,image=base+'/'+profile,sameAs=['https://github.com/mehdinoorzehi','https://www.linkedin.com/in/mehdi-noorzehi-b90419281/'])
  person.update({'@type':'Person','@id':base+'/#mehdi','affiliation':[
   {'@type':'Organization','name':org,'url':site,'founder':{'@id':base+'/#mehdi'}}
   for org,site in [(t('کاما','Kama'),'https://kamateam.ir/'),(t('سکانیک','Sekanik'),'https://sekanik.ir/')]
  ]})
  data={'@context':'https://schema.org','@type':kind,'url':url,'name':title,'description':desc,'image':base+'/'+str(photo),'inLanguage':lang,'author':person}
  if kind=='ImageGallery':
   data['about']=person
   data['hasPart']=[{'@type':'ImageObject','contentUrl':base+'/'+file,'caption':caption,'about':{'@id':base+'/#mehdi'}} for file,caption in zip(portraits,captions)]
  if kind=='ProfilePage':data['mainEntity']=person
  out=Path((root+path).lstrip('/'))/'index.html'
  out.parent.mkdir(exist_ok=True,parents=True)
  if 'class="gallery"' in body:
   body+=f'''<dialog aria-label="{t('نمایش تصاویر','Image viewer')}"><div class="row" dir="ltr"><button aria-label="{t('قبلی','Previous')}">←</button><output aria-live="polite"></output><button aria-label="{t('بعدی','Next')}">→</button><button aria-label="{t('بستن','Close')}">×</button></div></dialog>'''
  out.write_text(f'''<!doctype html>
<html lang="{lang}" dir="{t('rtl','ltr')}"><head>
<meta charset="utf-8"><meta name="robots" content="max-image-preview:large"><meta name="theme-color" content="#080f19"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title><meta name="description" content="{escape(desc)}">
<link rel="canonical" href="{url}">{alt}
<meta property="og:title" content="{escape(title)}"><meta property="og:description" content="{escape(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{base}/{photo}"><meta property="og:type" content="website"><meta name="twitter:card" content="summary_large_image">
<style>{css}</style><script type="application/ld+json">{json.dumps(data,ensure_ascii=False)}</script></head>
<body><header><a class="logo" dir="ltr" href="{root}">{mark}<span>MEHDI <b>NOORZEHI</b></span></a><nav>{nav}</nav><a class="lang" lang="{t('en','fa')}" href="{t('/en/','/')}{path}">{globe}{t('English','فارسی')}</a></header>
<main>{body}</main>
<footer><a href="{root}photos/">{t("گالری تصاویر","Photos")}</a><a href="{root}about/">{name} © 2026</a><a href="https://github.com/mehdinoorzehi">GitHub</a><a href="https://t.me/mehdinoorzehi">Telegram</a><a href="{root}contact/">{t('شروع همکاری','Work with me')} ↗</a></footer>
<script>{''.join(Path('_portfolio/'+n+'.js').read_text() for n in ('gallery','search','recovery','navigation'))}</script>
<script>{metrics}</script></body></html>''')
 per_page=8
 cards=[]
 for i,row in enumerate(work):
  key,fa,eng,tech,short,long,detail,text=row
  label=t(fa,eng)
  sub=t(short,long)
  desc=t(detail,text)
  paths=sorted(assets.glob(key+'.*.webp'))
  portrait=Image.open(paths[0]).height>Image.open(paths[0]).width
  archive=tech=='archive'
  if archive:tech=t('تصاویر آرشیوی','Archived screens')
  # Lightweight card previews. The original screenshots stay on detail pages.
  def card_source(x):
   return preview(x,260 if portrait else 760,False,80)
  cover=''.join(image(x,label+' — '+sub,True,card_source(x)) for x in paths[:3 if portrait else 1])
  slug='projects/'+key+'/'
  back='projects/'+(f'page/{i//per_page+1}/' if i>=per_page else '')
  cards.append(f'<a class="card" href="{root}{slug}"><div class="media {"phones" if portrait else ""}">{cover}</div><section><div class="row"><h3>{label}</h3><em>↗</em></div><p>{sub}</p><small dir="ltr">{tech.replace(",", " · ")}</small></section></a>')
  note=''
  if key in ('behyar','behyar-doctor','behyar-admin','behyar-technician','behyar-equipment','badgiran-admin','admin-panel','kama-workspace','sekanik-admin','merinos-admin','kariminia-admin','shahryar-support','yazd60-admin','mining','shahryar-operator'):
   note='<small>'+t('نمایش آزمایشی با داده‌های ساختگی','Demo screens with sample data')+'</small>'
  tags=''.join(f'<span>{x}</span>' for x in tech.split(','))
  gallery=''
  for n,x in enumerate(paths):
   w,h=Image.open(x).size
   cls='vertical' if h>w else 'wide' if n==0 else ''
   gallery+=f'<a class="{cls}" href="/{x}">'+image(x,label+' — '+sub+' · '+str(n+1),n>0)+'</a>'
  nxt=work[(i+1)%len(work)]
  title=label+' | '+sub
  if len(title+' | '+name)<=68:title+=' | '+name
  snippet=label+' — '+sub+'. '+t('تصاویر پروژه و جزئیات پیاده‌سازی با ','Screenshots and implementation details with ')+tech.replace(',',', ')+'.'
  if archive:snippet=label+' — '+sub+'. '+t('مشاهدهٔ تصاویر آرشیوی و بررسی رابط کاربری این پروژه.','Browse archived screens and explore the interface design.')
  page(slug,title,snippet,f'''<div class="intro"><a class="more" href="{root}{back}">{projects} / {label}</a><h1>{label}</h1><h2>{sub}</h2><p>{desc}</p><h3>{t('منبع تصاویر','Image source') if archive else t('فناوری‌ها','Technologies')}</h3><div class="tags" dir="ltr">{tags}</div></div><h2>{t('تصاویر پروژه','Project gallery')}</h2>{note}<div class="gallery">{gallery}</div><article><a class="btn" href="{root}projects/{nxt[0]}/">{t('پروژه بعدی','Next project')} · {nxt[1+en]} ↗</a></article>''',paths[0],'CreativeWork')
 def grid(n,start=0):return '<div class="grid">'+''.join(cards[start:start+n])+'</div>'
 cta=f'<a class="btn" href="{root}contact/">{t("گفت‌وگو درباره پروژه","Discuss a project")} ↗</a>'
 allwork=t('همهٔ پروژه‌ها','All projects')
 captions=[
  t('مهدی نورزهی با کت خاکستری در قاب دفتر کار','Mehdi Noorzehi in a grey suit against a studio backdrop'),
  t('مهدی نورزهی با عینک آفتابی در حیاطی با طاق‌های سفید','Mehdi Noorzehi in sunglasses against white courtyard arches'),
  t('پرترهٔ رسمی مهدی نورزهی، توسعه‌دهنده نرم‌افزار','Formal portrait of software developer Mehdi Noorzehi'),
  t('مهدی نورزهی در حال قدم زدن زیر طاق آجری','Mehdi Noorzehi walking under a brick arch'),
  t('مهدی نورزهی با کتابی باز کنار پنجرهٔ کتابخانه','Mehdi Noorzehi with an open book by a library window'),
  t('مهدی نورزهی با پیراهن سفید در منظرهٔ قایق‌های بادبانی','Mehdi Noorzehi in white against a bay of sailboats'),
  t('مهدی نورزهی با پالتوی تیره و چراغ‌های شهر در غروب','Mehdi Noorzehi in a charcoal coat against the city at dusk'),
  t('مهدی نورزهی با کوله‌پشتی در مسیر جنگلی مه‌آلود','Mehdi Noorzehi with a backpack on a misty forest trail'),
  t('مهدی نورزهی پشت میز کافه با لپ‌تاپ و اسپرسو','Mehdi Noorzehi at a café table with a laptop and espresso'),
  t('مهدی نورزهی در قاب غروب و تپه‌های شنی','Mehdi Noorzehi framed by sand dunes at sunset'),
  t('پرترهٔ سیاه‌وسفید مهدی نورزهی با نور جانبی','Black and white portrait of Mehdi Noorzehi in side light'),
  t('مهدی نورزهی با کاپشن مشکی در کنار سازهٔ قرمز','Mehdi Noorzehi in a black jacket beside a red steel sculpture')]
 photos=''
 for i,index in enumerate([4,5,6,7,8,9,10,11,0,1,2,3]):
  file,caption=portraits[index],captions[index]
  photos+=f'<figure class="frame-{index//2}"><a data-full="true" href="/{file.replace('.v2.', '.v1.')}">{image(file,caption,i>1,"/"+file)}</a><figcaption>{caption}</figcaption></figure>'
 heading=t('تصاویر مهدی نورزهی','Photos of Mehdi Noorzehi')
 intro=t('دوازده پرتره از مهدی نورزهی، مؤسس کاما و سکانیک، از فضای کتابخانه و کافه تا ساحل و کویر. برای دیدن هر عکس در اندازهٔ بزرگ‌تر روی آن بزنید.','Twelve portraits of Mehdi Noorzehi, founder of Kama and Sekanik, from a library and café to the coast and desert. Select a portrait to enlarge it.')
 page('photos/',heading+' | '+t('گالری شخصی','Portrait gallery'),intro,f'<div class="intro"><h1>{heading}</h1><p>{intro}</p></div><div class="gallery">{photos}</div>',profile,'ImageGallery')
 home_desc=t('مهدی نورزهی، مؤسس کاما و سکانیک، توسعه‌دهنده نرم‌افزار و متخصص فلاتر. نمونه‌کارهای موبایل، وب و پنل‌های مدیریت را با تصاویر و جزئیات فنی ببینید.','Mehdi Noorzehi, founder of Kama and Sekanik, software developer and Flutter specialist. Explore mobile apps, websites and dashboards with screenshots.')
 page('',name+' | '+role,home_desc,f'''<section class="ventures">
 <h2>{t('مؤسس کاما و سکانیک','Founder of Kama and Sekanik')}</h2>
 <div><a href="https://kamateam.ir/" dir="ltr"><b aria-hidden="true">K</b>kamateam.ir <span>↗</span></a>
 <a href="https://sekanik.ir/" dir="ltr"><b aria-hidden="true">S</b>sekanik.ir <span>↗</span></a></div>
 </section><div class="hero"><div>
 <span class="eyebrow">MOBILE &amp; WEB DEVELOPER</span>
 <h1>{name}</h1><h2>{role}</h2>
 <p>{t('برای اندروید و iOS اپلیکیشن می‌سازم و فروشگاه‌های آنلاین و پنل‌های مدیریتی توسعه می‌دهم. نمونه‌کارهایم را ببینید یا دربارهٔ پروژه‌تان با من صحبت کنید.','I build Android and iOS apps, online stores and dashboards. Explore my work or tell me about the product you have in mind.')}</p>
 <div class="actions"><a class="btn" href="{root}projects/">{t('مشاهده پروژه‌ها','Explore projects')} <span>↗</span></a><a class="secondary" href="{root}contact/">{t('ارتباط با من','Contact me')}</a></div>
 <div class="stats"><a class="more" href="{root}photos/">{t('گالری تصاویر','Photos')} ↗</a><span><strong>{t(str(len(work)).translate(str.maketrans('0123456789','۰۱۲۳۴۵۶۷۸۹')),len(work))}</strong>{t('نمونه‌کار','projects')}</span><span>{t('فعال از ','Since ')}<strong>{t('۲۰۲۲','2022')}</strong></span></div>
 </div>{device()}</div><div class="row section-head"><h2>{t('پروژه‌های منتخب','Selected projects')}</h2><a class="more btn" href="{root}projects/">{allwork} <span>↗</span></a></div>{grid(4)}<article>{cta}</article>''',kind='ProfilePage')
 lead=t('از بهیار و پنل‌های مدیریتی تا حمل‌ونقل شهری، کشاورزی و فروشگاه‌های آنلاین. هر پروژه را باز کنید تا تصاویر و جزئیات فنی آن را ببینید.','Explore healthcare, business dashboards, urban mobility, farming and online stores. Open a project for screenshots and technical details.')
 catalog=['projects/'+(f'page/{n+1}/' if n else '') for n in range((len(cards)+per_page-1)//per_page)]
 for n,route in enumerate(catalog):
  pager='<nav class="pages" aria-label="'+t('صفحات پروژه‌ها','Project pages')+'">'
  for j,target in enumerate(catalog):
   current=' aria-current="page"' if j==n else ''
   pager+=f'<a href="{root}{target}"{current}>{j+1}</a>'
  pager+='</nav>'
  start=n*per_page
  heading=allwork+(' · '+t('صفحه ','Page ')+str(n+1) if n else '')
  summary=t('نمونه‌کارهای این صفحه','On this page')+' — '+', '.join(item[1+en] for item in work[start:start+per_page])
  listing=grid(per_page,start)
  search_data=json.dumps([[x[0],x[1+en],x[2-en],x[3],x[4+en]] for x in work],ensure_ascii=False)
  search=f'''<div class="lookup" hidden><input type="search" placeholder="{t('جست‌وجوی نام پروژه یا فناوری','Search projects or technologies')}" aria-label="{t('جست‌وجو در همهٔ پروژه‌ها','Search all projects')}"><output aria-live="polite"></output></div><div id="matches"></div>
  <script type="application/json" id="search-index">{search_data}</script>'''
  page(route,heading+' | '+name,summary,f'<div class="intro"><h1>{heading}</h1><p>{lead}</p></div>'+search+'<div id="listing">'+pager+listing+pager+'</div>',kind='CollectionPage')
 page('about/',about+' | '+name,name+' — '+bio,f'''<div class="hero"><div><small>{about}</small><h1>{name}</h1><p>{bio}</p><p>{t('از سال ۲۰۲۲ در شرکت سها مدرن روی توسعهٔ موبایل کار کرده‌ام و از ۲۰۲۳ پروژه‌های مستقل هم انجام داده‌ام. برای مدیریت وضعیت در فلاتر با BLoC و GetX کار می‌کنم.','I started working on mobile development at Soha Modern in 2022 and took on freelance projects in 2023. I work with BLoC and GetX for state management in Flutter.')}</p>{cta}</div>{device()}</div><h2>{projects}</h2>{grid(2)}''',kind='ProfilePage')
 msg=t('برای ساخت اپلیکیشن، وب‌سایت یا پنل مدیریت، در تلگرام پیام بدهید. اگر ایده‌ای دارید، کمی از کاربران محصول و مسئله‌ای که می‌خواهید حل کنید بنویسید.','For mobile apps, websites or dashboards, message me on Telegram. Tell me who will use your product and what problem you want to solve.')
 page('contact/',contact+' | '+name,msg,f'''<article><small>{name}</small><h1>{t('از پروژه‌تان بگویید','Tell me about your project')}</h1><p>{msg}</p><a class="btn" href="https://t.me/mehdinoorzehi">Telegram ↗</a><a class="btn" href="https://www.linkedin.com/in/mehdi-noorzehi-b90419281/">LinkedIn ↗</a><p><a href="https://cvbuilder.me/Resume/en/42879b9f-c877-4532-ac4d-8799b276d8b8?template=Template20">{t('مشاهده رزومه','View résumé')} ↗</a></p></article>''',kind='ContactPage')
Path('sitemap.xml').write_text('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join('<url><loc>'+x+'</loc></url>\n' for x in urls)+'</urlset>')
image_nodes=''.join('<image:image><image:loc>'+base+'/'+file+'</image:loc></image:image>' for file in portraits)
Path('image-sitemap.xml').write_text('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">'+''.join('<url><loc>'+base+route+'</loc>'+image_nodes+'</url>' for route in ('/photos/','/en/photos/'))+'</urlset>')
# Both hosts share the same versioned CDN assets.
if __import__('os').environ.get('LOCAL') != '1':
 for url in urls:
  file=Path(url[len(base)+1:])/'index.html'
  file.write_text(file.read_text().replace('="/assets/', '="https://mehdinoorzehi.github.io/assets/'))
