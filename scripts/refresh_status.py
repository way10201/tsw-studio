import json, datetime as dt
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
PATH=ROOT/'data'/'refresh-status.json'
def now():return dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds')
def read():
    try:
        x=json.loads(PATH.read_text(encoding='utf-8'));return x if isinstance(x,dict) else {}
    except (OSError,ValueError):return {}
def status(kind,**fields):
    x=read();x[kind]={'at':now(),**fields};p=PATH.with_suffix('.tmp');p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');p.replace(PATH)
