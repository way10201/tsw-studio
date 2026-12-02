"""Public-source reading snippets. Only complete, short English passages; never scrape full articles."""
import hashlib,json,re,sys
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlparse
from xml.etree import ElementTree as ET
from email.utils import parsedate_to_datetime
from http_fetch import fetch,Cooldown
from refresh_status import status
ROOT=Path(__file__).resolve().parents[1]
FEEDS=[('VOA Learning English · All About America','https://learningenglish.voanews.com/api/zbmroml-vomx-tpeqboo_','voa'),('VOA Learning English · Arts & Culture','https://learningenglish.voanews.com/api/zpyp_l-vomx-tpe_rym','voa'),('VOA Learning English · Education Tips','https://learningenglish.voanews.com/api/z_gjqyl-vomx-tpevmrov','voa'),('NASA 보도자료','https://www.nasa.gov/news-release/feed/','nasa')]
class Plain(HTMLParser):
    def __init__(self):super().__init__(convert_charrefs=True);self.chunks=[]
    def handle_data(self,data):self.chunks.append(data)
def plain(raw):
    p=Plain();p.feed(raw or '');return re.sub(r'\s+',' ',' '.join(p.chunks)).strip()
BAD=re.compile(r'Associated Press|Reuters|Getty Images|copyright|©|Agence France-Presse|all rights reserved|provided by|courtesy of|permission|third.party|\bAP\b|\bAFP\b',re.I)
def extract(raw,kind='nasa',label='NASA 보도자료'):
    root=ET.fromstring(raw);out=[]
    for item in root.findall('./channel/item'):
        url=(item.findtext('link') or '').strip();host=urlparse(url).hostname
        if urlparse(url).scheme!='https':continue
        if kind=='nasa' and (host not in ('www.nasa.gov','nasa.gov') or '/news-release/' not in url):continue
        if kind=='voa' and host!='learningenglish.voanews.com':continue
        text=plain(item.findtext('description'));title=plain(item.findtext('title'))
        # Conservative provenance check; VOA-owned text only when the feed explicitly identifies it.
        creator=' '.join(plain(x.text) for x in item if x.tag.rsplit('}',1)[-1] in ('creator','author','copyright','rights'))
        if not title or BAD.search(' '.join([title,text,creator])):continue
        if kind=='voa' and not re.search(r'\b(?:VOA|Voice of America)\b',creator,re.I):continue
        if re.search(r'\[\s*(?:…|\.\.\.)\s*\]|\.\.\.|…',text):continue
        # Protect common abbreviations from being mistaken for sentence endings.
        protected=re.sub(r'\b(?:Mr|Mrs|Ms|Dr|St|U\.S|U\.K)\.',lambda m:m.group().replace('.','\u2024'),text)
        selected=[];count=0
        for sentence in re.findall(r'[^.!?]+[.!?](?:["”’])?(?=\s|$)',protected):
            sentence=sentence.strip().replace('\u2024','.');n=len(sentence.split())
            if count+n>90:break
            selected.append(sentence);count+=n
        if count<40:continue # feeds may only offer 40–64 words; still useful supplementary reading
        try:date=parsedate_to_datetime(item.findtext('pubDate','')).date().isoformat()
        except (TypeError,ValueError,AttributeError):date=''
        out.append(dict(id='rss-'+hashlib.sha256(url.encode()).hexdigest()[:18],title=title,text=' '.join(selected),date=date,source=label+' · RSS 요약 발췌 (자동 선별)',sourceUrl=url))
    return out

def main():
    path=ROOT/'data/news.json';old=json.loads(path.read_text(encoding='utf-8'));items=[];results=[];voa_cool=False
    for label,url,kind in FEEDS:
        if kind=='voa' and voa_cool:continue
        try:
            found=extract(fetch(url,'application/rss+xml, application/xml, text/xml'),kind,label);items.extend(found);results.append(f'{label}: {len(found)} candidates')
        except Cooldown as e:
            if kind=='voa':voa_cool=True
            results.append(f'{label}: {e}')
        except Exception as e:results.append(f'{label}: {e}')
    combined={};texts=set()
    for r in items+old:
        key=re.sub(r'\s+',' ',r['text']).strip().casefold()
        if r['id'] not in combined and key not in texts:combined[r['id']]=r;texts.add(key)
    new=list(combined.values())[:100];added=len({r['id'] for r in new}-{r['id'] for r in old})
    if items:
        tmp=path.with_suffix('.tmp');tmp.write_text(json.dumps(new,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');tmp.replace(path)
    status('news',state='ok' if items else 'partial',count=len(new),added=added,message='; '.join(results))
    print('\n'.join(results));print(f'News bank: {len(new)}; {added} new.')
    if not items:print('::warning::No eligible news excerpt; existing bank retained.')
if __name__=='__main__':main()
