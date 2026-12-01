import re,sys
from bs4 import BeautifulSoup
src=BeautifulSoup(open(sys.argv[1],encoding='utf-8').read(),'lxml').find('main')
out=BeautifulSoup(open(sys.argv[2],encoding='utf-8').read(),'lxml').body
def norm(t): return re.sub(r'[\s­]+','',t)
O=norm(out.get_text(' '))
for sel in ['nav.cap-nav','.hs-pie','.hs-flecha','.botones','.bajar-pista','.matriz-barra','svg','button.copiar','ol.indice','.niveles-tabs','.sr','.vacio','.sin-resultados','.eti-logo']:
    for e in src.select(sel): e.decompose()
miss=[];n=0
for e in src.find_all(['p','li','td','th','h1','h2','h3','h4','blockquote','figcaption','dt','dd','small','time','b','strong','em','span','div','cite']):
    if e.find(['p','li','td','th','h1','h2','h3','h4','blockquote','div','dt','dd','table','ul','ol','article','section']): continue
    t=' '.join(e.get_text(' ',strip=True).split())
    if len(t)<2: continue
    n+=1
    if norm(t) not in O: miss.append((e.name,'.'.join(e.get('class',[])),t[:110]))
print('bloques',n,'faltan',len(miss))
seen=set()
for m in miss:
    if m in seen: continue
    seen.add(m); print(m)
