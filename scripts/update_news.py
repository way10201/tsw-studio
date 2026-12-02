"""Fetch short NASA agency news-release summaries for public reading practice.
Run: python scripts/update_news.py (standard library only). No API key.
Source: https://www.nasa.gov/rss-feeds/ . Only government-agency releases, with conservative third-party filters; review if needed.
"""
import hashlib, json, re, sys
from pathlib import Path
from html.parser import HTMLParser
from urllib.request import Request, urlopen
from urllib.parse import urlparse
from xml.etree import ElementTree as ET
from email.utils import parsedate_to_datetime

ROOT=Path(__file__).resolve().parents[1]
FEED='https://www.nasa.gov/news-release/feed/'
class Plain(HTMLParser):
    def __init__(self): super().__init__(convert_charrefs=True); self.chunks=[]
    def handle_data(self,data): self.chunks.append(data)
def plain(raw):
    parser=Plain(); parser.feed(raw or ''); return re.sub(r'\s+',' ',' '.join(parser.chunks)).strip()
def extract(raw):
    root=ET.fromstring(raw); out=[]
    for item in root.findall('./channel/item'):
        url=(item.findtext('link') or '').strip()
        if urlparse(url).scheme!='https' or urlparse(url).hostname not in ('www.nasa.gov','nasa.gov') or '/news-release/' not in url: continue
        text=plain(item.findtext('description')); title=plain(item.findtext('title'))
        if not title or re.search(r'Associated Press|Reuters|Getty Images|copyright|©|Agence France-Presse|all rights reserved|provided by|courtesy of|permission|third.party|\[&?hellip;?\]|\[…\]',text,re.I): continue
        # Only complete sentences from the feed summary, never the full article.
        sentences=re.findall(r'[^.!?]+[.!?](?:["”’])?(?=\s|$)',text)
        selected=[]; count=0
        for sentence in sentences:
            sentence=sentence.strip(); n=len(sentence.split())
            if count+n>100: break
            selected.append(sentence);count+=n
        if count<40: continue
        try: date=parsedate_to_datetime(item.findtext('pubDate','')).date().isoformat()
        except (TypeError,ValueError,AttributeError): date=''
        out.append(dict(id='rss-'+hashlib.sha256(url.encode()).hexdigest()[:18],title=title,text=' '.join(selected),date=date,source='NASA RSS 보도자료 요약 발췌 · 시험형 각색 아님',sourceUrl=url))
    return out

def main():
    try:
        req=Request(FEED,headers={'User-Agent':'TSW-Studio personal educational reader (NASA RSS)'})
        with urlopen(req,timeout=20) as response: raw=response.read(5_000_000)
        items=extract(raw)
        if not items: raise ValueError('적합한 지문을 찾지 못했습니다.')
        path=ROOT/'data/news.json'; old=json.loads(path.read_text(encoding='utf-8')); combined={};
        for r in items+old: combined.setdefault(r['id'],r)
        new=list(combined.values())[:100]
        tmp=path.with_suffix('.tmp'); tmp.write_text(json.dumps(new,ensure_ascii=False,indent=2)+'\n',encoding='utf-8'); tmp.replace(path); print(f'{len(items)}개 후보, 총 {len(new)}개 뉴스 지문. 자동 필터링 결과이며 추가 검토가 필요할 수 있습니다.')
    except Exception as e: print(f'뉴스 수집 실패; 기존 파일 유지: {e}',file=sys.stderr); sys.exit(1)
if __name__=='__main__': main()
