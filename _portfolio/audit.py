"""Run from repository root after building. Add --live to compare public responses."""
import csv, json, re, sys, subprocess
from concurrent.futures import ThreadPoolExecutor
from html import unescape
from pathlib import Path
from xml.etree import ElementTree

base = 'https://mehdinoorzehi.ir'
urls = [loc.text for loc in ElementTree.parse('sitemap.xml').findall('./{*}url/{*}loc')]
assert len(set(urls)) == len(urls) and base+'/' in urls
assert 'Sitemap: '+base+'/sitemap.xml' in Path('robots.txt').read_text()

def verify(url, path):
    data = subprocess.check_output(['curl','-fsS','--compressed','--retry','2','--max-time','16','-i',url])
    headers,body = data.rsplit(b'\r\n\r\n',1)
    assert b' 200' in headers and b'noindex' not in headers.lower() and body == path.read_bytes(), url

live = '--live' in sys.argv
if live:
    for file in ['robots.txt','sitemap.xml']:
        verify(base+'/'+file,Path(file))

def audit(url):
    route = url.removeprefix(base)
    lang = 'en' if route.startswith('/en/') else 'fa'
    slug = route[3:] if lang == 'en' else route
    path = Path('.'+route)/'index.html'
    if live:
        verify(url,path)
    html = path.read_text()
    def one(pattern):
        values = re.findall(pattern,html)
        assert len(values)==1 and values[0].strip(),(url,pattern)
        return unescape(values[0])
    title = one('<title>(.*?)</title>')
    desc = one('<meta name="description" content="(.*?)">')
    h1 = one('<h1>(.*?)</h1>')
    assert one('<html lang="(.*?)"')==lang and 'noindex' not in html.lower(),url
    assert one('rel="canonical" href="(.*?)"')==url==one('property="og:url" content="(.*?)"'),url
    for code,prefix in [('fa',''),('en','/en'),('x-default','')]:
        ref = one('hreflang="'+code+'" href="(.*?)"')
        assert ref==base+prefix+slug and ref in urls,url
    schema=json.loads(one('application/ld\\+json">(.*?)</script>'))
    assert schema['url']==url and schema['name']==title and schema['inLanguage']==lang,url
    assert schema['description']==desc==one('property="og:description" content="(.*?)"')
    assert one('property="og:title" content="(.*?)"')==title
    assert Path('.'+one('property="og:image" content="(.*?)"').removeprefix(base)).is_file()
    for img in re.findall('<img [^>]*>',html):
        assert re.search('alt="[^"]+"',img) and 'width=' in img and 'height=' in img,url
        src=re.search('src="([^"]+)"',img)[1]
        if not src.startswith('data:'):
            assert Path('.'+src.removeprefix('https://mehdinoorzehi.github.io')).is_file(),src
    links=set(base+h for h in re.findall('<a [^>]*href="(/[^"]*)"',html) if not h.startswith("/assets/"))
    assert links.issubset(urls),url
    return [url,lang,title,desc,h1,schema['@type'],len(links)],links

with ThreadPoolExecutor(5) as pool:
    results=list(pool.map(audit,urls))
rows,links=zip(*results)
for col in [2,3]:
    assert len(set(r[col] for r in rows))==len(rows)
graph=dict(zip(urls,links))
found={base+'/'}
while True:
    more=set.union(*(graph[u] for u in found))-found
    if not more: break
    found.update(more)
assert found==set(urls),set(urls)-found
writer=csv.writer(sys.stdout)
writer.writerow(['URL','Language','Title','Description','H1','Schema','Internal links'])
writer.writerows(rows)

gallery_map = ElementTree.parse('image-sitemap.xml').getroot()
assert {item.find('{*}loc').text for item in gallery_map} == {base+'/photos/',base+'/en/photos/'}
if live:
    verify(base+'/image-sitemap.xml',Path('image-sitemap.xml'))
for item in gallery_map:
    images = item.findall('{*}image/{*}loc')
    assert len({entry.text for entry in images})==12
    gallery = (Path('.'+item.find('{*}loc').text.removeprefix(base))/'index.html').read_text()
    for entry in images:
        file = entry.text.removeprefix(base)
        assert file in gallery and Path('.'+file).is_file()
        if live:
            verify(entry.text,Path('.'+file))
