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
from http_fetch import fetch, Cooldown
from refresh_status import status, read as read_status
# Eight everyday TOEIC-style scene groups. Each query requires an action AND an object/location.
GROUPS={
'office':(15,[('people working office','work','office'),('people using laptop','use','laptop'),('people reviewing documents','review','document'),('people talking table','talk','table'),('people typing computer','type','computer')]),
'shopping':(15,[('people shopping market','shop','market'),('people selling vegetables','sell','vegetable'),('people buying fruit','buy','fruit'),('people carrying shopping bags','carry','bag'),('vendors arranging goods','arrange','goods')]),
'food':(15,[('people cooking kitchen','cook','kitchen'),('people serving food','serve','food'),('people washing dishes','wash','dish'),('people eating lunch','eat','lunch'),('people baking bread','bake','bread')]),
 'transport':(10,[('people waiting bus','wait','bus'),('people carrying luggage','carry','luggage'),('people boarding train','board','train'),('people crossing street','cross','street'),('people riding bicycles','ride','bicycle')]),
 'worksite':(10,[('people carrying boxes','carry','box'),('people loading truck','load','truck'),('people repairing bicycle','repair','bicycle'),('people painting wall','paint','wall'),('people sweeping floor','sweep','floor')]),
 'outdoors':(15,[('people walking park','walk','park'),('people sitting park','sit','park'),('people playing tennis','play','tennis'),('people walking dog','walk','dog'),('people hiking trail','hike','trail')]),
 'education':(10,[('people reading books','read','book'),('students using computers','student','computer'),('people writing classroom','write','classroom'),('people studying library','study','library'),('people visiting museum','visit','museum')]),
 'home':(10,[('people watering plants','water','plant'),('people planting trees','plant','tree'),('people gardening garden','garden','plant'),('people cleaning floor','clean','floor'),('people setting table','set','table')])}
BAD=re.compile(r'\b(nud(e|ity)|naked|porn\w*|sex\w*|erotic|autopsy|corpse|dead body|injur\w*|wound\w*|weapon\w*|firearm\w*|military|warfare|battle|protest|riot|arrest\w*|prison|surgery|medical procedure|mugshot|celebrity|logo|diagram|illustration|painting of|drawing of|sculpture|statue|screenshot|poster|cartoon|advertisement|portrait|headshot|selfie|passport photo|group photo|posed|collage|montage|map|flag|landscape|aerial view|drone view|animal portrait|fashion model|award ceremony)\b',re.I)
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
    if ii.get('mime')!='image/jpeg' or ii.get('width',0)<600 or ii.get('height',0)<400 or not 0.72<=ii.get('width',0)/max(1,ii.get('height',0))<=2.2:return None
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
    data=json.loads(fetch(API+'?'+urlencode(params),'application/json',limit=12_000_000))
    if 'error' in data:
        code=data['error'].get('code','API error')
        if code in ('maxlag','ratelimited'):raise Cooldown(60,code)
        raise RuntimeError(code)
    return data.get('query',{}).get('pages',[])

def category(p):
    if p.get('category') in GROUPS:return p['category']
    text=' '.join([p.get('file',''),*p.get('words',[])])
    for k,(_,topics) in GROUPS.items():
        if any(matches(w1,text) and matches(w2,text) for _,w1,w2 in topics):return k
    return 'unclassified'

def main():
    now=dt.date.today();today=now.isoformat();seeds=read('photo-seeds.json');old=read('photos.json');blocked={key(str(x)) for x in read('photo-blocklist.json')};old=[p for p in old if key(p['id']) not in blocked and key(p['file']) not in blocked]
    capacity=100-len(seeds);old=old[:capacity];need=max(0,capacity-len(old));rotate=not need and now.weekday()==6 and not any(p.get('added')==today for p in old)
    need=min(12,need) if need else (5 if rotate else 0)
    prior=read_status().get('photos',{});cool=prior.get('retry_until','')
    if cool:
        try:
            if dt.datetime.fromisoformat(cool)>dt.datetime.now(dt.timezone.utc):
                write('photos.json',old);print('::warning::Commons cooldown still active; existing bank retained.');return
        except ValueError:pass
    if not need:
        write('photos.json',old);status('photos',state='no_refresh',count=len(seeds)+len(old),added=0,message='No refresh due');return
    counts={k:0 for k in GROUPS}
    for p in seeds+old:
        k=category(p)
        if k in counts:counts[k]+=1
    used_files={key(p['file']) for p in seeds+old};used_hashes={p.get('sha1') for p in old if p.get('sha1')};used_ids={p['id'] for p in seeds+old};new=[];errors=[];retry_until=''
    # One query per group, max eight requests (plus at most one bounded retry per request).
    # Rotate action keywords daily; groups with the largest proportional deficit come first.
    order=sorted(GROUPS,key=lambda k:(counts[k]/GROUPS[k][0],k))
    for k in order:
        if len(new)>=need:break
        _,topics=GROUPS[k];topic,w1,w2=topics[now.toordinal()%len(topics)]
        try:pages=request(topic)
        except Cooldown as exc:
            errors.append(str(exc));retry_until=(dt.datetime.now(dt.timezone.utc)+dt.timedelta(seconds=exc.seconds)).isoformat();print(f'::warning::Commons cooling down: {exc}');break
        except Exception as exc:
            errors.append(str(exc));print(f'::warning::Commons query failed: {exc}');break
        found=0
        for page in pages:
            p=candidate(page,(w1,w2),today)
            if not p or p['id'] in used_ids or key(p['id']) in blocked or key(p['file']) in used_files or key(p['file']) in blocked or (p['sha1'] and p['sha1'] in used_hashes):continue
            p['category']=k;new.append(p);used_ids.add(p['id']);used_files.add(key(p['file']));used_hashes.add(p['sha1']);found+=1;counts[k]+=1
            if len(new)>=need or found>=3:break
        if len(new)<need:time.sleep(8)
    bank=(old+new)[-capacity:];write('photos.json',bank)
    total=len(seeds)+len(bank);result='partial' if errors or total<100 else 'ok';status('photos',state=result,count=total,added=len(new),message='; '.join(errors) or ('More candidates needed' if total<100 else 'Bank ready'),retry_until=retry_until)
    print(f'Collected {len(new)} candidates; total {total}/100.')
    if total<100:print('::warning::Photo bank not full; future scheduled runs will attempt to fill remaining slots.')
if __name__=='__main__':main()
