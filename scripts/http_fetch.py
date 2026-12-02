"""Polite bounded HTTP fetcher. Stop on long server cooldown, never retry aggressively."""
import os, time, datetime as dt
from email.utils import parsedate_to_datetime
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

UA = 'TSW-Studio/0.5 (personal study bank; https://github.com/'+os.environ.get('GITHUB_REPOSITORY','way10201/tsw-studio')+'/issues)'
class Cooldown(RuntimeError):
    def __init__(self, seconds, message):
        super().__init__(message); self.seconds=seconds

def retry_seconds(value, default=30, now=None):
    if not value:return default
    try:return max(1,int(value))
    except (ValueError,TypeError):
        try:return max(1,int((parsedate_to_datetime(value)-(now or dt.datetime.now(dt.timezone.utc))).total_seconds()+1))
        except (ValueError,TypeError,OverflowError):return default

def fetch(url, accept, limit=5_000_000, attempts=2, sleeper=time.sleep, opener=urlopen):
    for i in range(attempts):
        try:
            req=Request(url,headers={'User-Agent':UA,'Accept':accept})
            with opener(req,timeout=25) as r:
                raw=r.read(limit+1)
                if len(raw)>limit:raise ValueError('response too large')
                return raw
        except HTTPError as exc:
            if exc.code in (429,503):
                wait=retry_seconds(exc.headers.get('Retry-After'),30*(2**i))
                if i+1>=attempts or wait>45:raise Cooldown(wait,f'HTTP {exc.code}; retry after {wait}s') from exc
                sleeper(wait)
            elif exc.code in (500,502,504) and i+1<attempts:sleeper(10*(2**i))
            else:raise
        except (URLError,TimeoutError) as exc:
            if i+1>=attempts:raise
            sleeper(10*(2**i))
