"""Collect candidate everyday-scene JPEG photos with explicit Commons license metadata.
No API key. Preserve IDs and original source links. Automated keywords are heuristic,
not visually reviewed; use data/photo-blocklist.json to exclude unsuitable files.
"""
import datetime as dt
import hashlib, json, re, sys, time
from pathlib import Path
from urllib.parse import urlencode, urlparse
from urllib.request import Request, urlopen
from html import unescape
from html.parser import HTMLParser

ROOT=Path(__file__).resolve().parents[1]
API='https://commons.wikimedia.org/w/api.php'
UA='TSW-Studio/0.4 educational open-source practice bank (Wikimedia Commons API; personal study)'
# Each pair of keywords must be supported by title or description (heuristic).
TOPICS=[('people cooking','cook','kitchen'),('people reading books','read','book'),('people working office','work','office'),('students using computers','student','computer'),('people waiting bus','wait','bus'),('people riding bicycles','ride','bicycle'),('people shopping market','shop','market'),('people walking street','walk','street'),('people sitting park','sit','park'),('people gardening','garden','plant'),('watering plants','water','plant'),('people washing dishes','wash','dish'),('people playing tennis','play','tennis'),('people playing basketball','play','basketball'),('people playing musical instruments','play','instrument'),('people at restaurant','people','restaurant'),('people meeting office','meeting','office'),('people at library','people','library'),('people at airport','people','airport'),('people on train','people','train'),('people cleaning street','clean','street'),('people sweeping floor','sweep','floor'),('people repairing bicycle','repair','bicycle'),('people carrying boxes','carry','box'),('people painting wall','paint','wall'),('people taking photographs','take','photograph'),('people standing queue','stand','queue'),('people crossing street','cross','street'),('people working kitchen','work','kitchen'),('people at outdoor market','people','market'),('people walking dog','walk','dog'),('people eating lunch','eat','lunch'),('people writing classroom','write','classroom'),('people studying library','study','library'),('people exercising gym','exercise','gym'),('people hiking trail','hike','trail'),('people rowing boat','row','boat'),('people using laptop','use','laptop'),('people talking table','talk','table'),('people planting trees','plant','tree'),('people cleaning beach','clean','beach'),('people working workshop','work','workshop'),('people baking bread','bake','bread'),('people visiting museum','visit','museum'),('people serving food','serve','food'),('people loading truck','load','truck'),('people at exhibition','people','exhibition'),('people in conference','people','conference'),('people on beach','people','beach'),('people in a classroom','people','classroom'),('people in garden','people','garden'),('people at desk','people','desk'),('people at railway station','people','station'),('people on stairs','people','stairs'),('people at picnic','people','picnic'),('people in workshop','people','workshop'),('people at concert','people','concert'),('people in a shop','people','shop'),('people at cafe','people','cafe'),('people in a kitchen','people','kitchen')]
BAD=re.compile(r'\b(nud(e|ity)|naked|porn\w*|sex\w*|erotic|autopsy|corpse|dead body|injur\w*|wound\w*|weapon\w*|firearm\w*|military|warfare|battle|protest|riot|arrest\w*|prison|surgery|medical procedure|mugshot|celebrity|logo|diagram|illustration|painting of|drawing of|sculpture|statue|screenshot|poster|cartoon|advertisement)\b',re.I)
class Plain(HTMLParser):
    def __init__(self): super().__init__(convert_charrefs=True);self.parts=[]
    def handle_data(self,s): self.parts.append(s)
def plain(s):
    p=Plain();p.feed(s or '');return re.sub(r'\s+',' ',' '.join(p.parts)).strip()
def read(name):return json.loads((ROOT/'data'/name).read_text(encoding='utf-8'))
def write(name,data):
    p=ROOT/'data'/name;tmp=p.with_suffix('.tmp');tmp.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');tmp.replace(p)
def url_ok(s,hosts):
    u=urlparse(s or '');return u.scheme=='https' and u.hostname in hosts

def matches(word, text):
    variants={'people':r'people|persons?|men|women|man|woman|students?|workers?|visitors?|participants?', 'ride':r'rid(?:e|es|ing|den)|rode', 'take':r'tak(?:e|es|ing|en)|took', 'write':r'writ(?:e|es|ing|ten)|wrote', 'use':r'us(?:e|es|ing|ed)', 'sit':r'sit(?:s|ting)?|sat', 'run':r'run(?:s|ning)?|ran', 'shop':r'shop(?:s|ping|ped)?', 'carry':r'carr(?:y|ies|ying|ied)', 'study':r'stud(?:y|ies|ying|ied)', 'bake':r'bak(?:e|es|ing|ed)', 'hike':r'hik(?:e|es|ing|ed)', 'serve':r'serv(?:e|es|ing|ed)', 'exercise':r'exercis(?:e|es|ing|ed)', 'box':r'box(?:es)?', 'bicycle':r'bicycl(?:e|es|ing)|bikes?', 'queue':r'queues?|line(?:s)?', 'cafe':r'caf[eé]s?', 'dish':r'dish(?:es)?', 'photograph':r'photograph(?:s|y|ing|ed)?|photos?', 'swim':r'swim(?:s|ming)?|swam'}
    pat=variants.get(word,re.escape(word)+r'(?:s|es|ing|ed)?');return bool(re.search(r'\b(?:'+pat+r')\b',text,re.I))
def key(file):return file.replace('_',' ').strip().casefold()
def candidate(page,words,today):
    if not page.get('imageinfo'):return None
    ii=page['imageinfo'][0];meta=ii.get('extmetadata',{});v=lambda k:plain(meta.get(k,{}).get('value',''))
    file=page.get('title','').removeprefix('File:');title=file.rsplit('.',1)[0].replace('_',' ');desc=v('ImageDescription');cat=v('Categories');text=title+' '+desc
    if not file or BAD.search(text+' '+cat) or not all(matches(w,text) for w in words):return None
    # Require the filename itself to match at least one keyword and not just metadata.
    if not any(matches(w,title) for w in words):return None
    if ii.get('mime')!='image/jpeg' or ii.get('width',0)<600 or ii.get('height',0)<400 or ii.get('width',0)/max(1,ii.get('height',0))>3.0:return None
    license=v('LicenseShortName');license_url=v('LicenseUrl');author=v('Artist');restrictions=v('Restrictions');
    if restrictions.casefold() not in ('','none','no restrictions') or not author or len(author)>300:return None
    accepted=re.fullmatch(r'CC BY(?:-SA)? (?:2\.0|2\.5|3\.0|4\.0)',license) or license in ('CC0','CC0 1.0','Public domain')
    if not accepted:return None
    if license=='Public domain' and not license_url:license_url=ii.get('descriptionurl','')
    if not url_ok(license_url,{'creativecommons.org','commons.wikimedia.org'}):return None
    image=ii.get('thumburl');source=ii.get('descriptionurl');
    if not url_ok(image,{'upload.wikimedia.org'}) or not url_ok(source,{'commons.wikimedia.org'}):return None
    return dict(id='commons-'+str(page['pageid']),file=file,author=author,license=license,licenseUrl=license_url,words=list(words),source=source,image=image,added=today,sha1=ii.get('sha1',''),review='auto-candidate')

def request(query):
    params=dict(action='query',format='json',formatversion=2,generator='search',gsrnamespace=6,gsrsearch=query+' filetype:bitmap',gsrlimit=35,prop='imageinfo',iiprop='url|size|mime|sha1|extmetadata',iiurlwidth=640,iiextmetadatafilter='Artist|LicenseShortName|LicenseUrl|ImageDescription|Categories|Restrictions',iiextmetadatalanguage='en',maxlag=5)
    req=Request(API+'?'+urlencode(params),headers={'User-Agent':UA,'Accept':'application/json'})
    with urlopen(req,timeout=30) as r: data=json.loads(r.read(12_000_000))
    if 'error' in data:raise RuntimeError(data['error'].get('code','API error'))
    return data.get('query',{}).get('pages',[])

def main():
    today=dt.date.today().isoformat();now=dt.date.today();seeds=read('photo-seeds.json');old=read('photos.json');blocked={str(x).casefold() for x in read('photo-blocklist.json')};old=[p for p in old if p['id'].casefold() not in blocked and key(p['file']) not in blocked];capacity=100-len(seeds);need=max(0,capacity-len(old));
    # Replace up to five oldest collected photos on Sundays; do not refresh twice that day.
    if need==0 and now.weekday()==6 and not any(p.get('added')==today for p in old):need=5
    if not need:print(f'Photo bank: {len(seeds)+len(old)}/100; no refresh due.');write('photos.json',old);return
    used_files={key(p['file']) for p in seeds+old};used_hashes={p.get('sha1') for p in old if p.get('sha1')};used_ids={p['id'] for p in old};new=[];errors=0
    # Rotate topic starting point by week, limit requests and balance topics.
    shift=(now.toordinal()//7)%len(TOPICS);topics=TOPICS[shift:]+TOPICS[:shift];
    for topic,w1,w2 in topics:
        if len(new)>=need:break
        try: pages=request(topic);errors=0
        except Exception as exc:
            print(f'::warning::Commons query failed: {exc}',file=sys.stderr);errors+=1
            if errors>=3:break
            time.sleep(2);continue
        found=0
        for page in pages:
            p=candidate(page,(w1,w2),today)
            if not p or p['id'] in used_ids or p['id'].casefold() in blocked or key(p['file']) in used_files or key(p['file']) in blocked or (p['sha1'] and p['sha1'] in used_hashes):continue
            new.append(p);used_ids.add(p['id']);used_files.add(key(p['file']));used_hashes.add(p['sha1']);found+=1
            if len(new)>=need or found>=4:break
        time.sleep(0.65)
    # Keep existing material on partial failure. Evict only when a replacement exists.
    bank=(old+new)[-capacity:];write('photos.json',bank);print(f'Collected {len(new)} candidates; total {len(seeds)+len(bank)}/100.')
    if len(bank)<capacity:print('::warning::Photo bank not full; future scheduled runs will attempt to fill remaining slots.')
    if not new:print('::warning::No new eligible photos; existing bank retained.')
if __name__=='__main__':main()
