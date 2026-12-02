import unittest
from update_photos import candidate, matches
from update_news import extract

class RefreshTests(unittest.TestCase):
    def fixture(self):
        return {'pageid': 12345, 'title':'File:People cooking in kitchen.jpg','imageinfo':[{'mime':'image/jpeg','width':1200,'height':800,'thumburl':'https://upload.wikimedia.org/example.jpg','descriptionurl':'https://commons.wikimedia.org/wiki/File:Example.jpg','sha1':'abc','extmetadata':{'Artist':{'value':'<b>Example author</b>'},'LicenseShortName':{'value':'CC BY 4.0'},'LicenseUrl':{'value':'https://creativecommons.org/licenses/by/4.0/'},'ImageDescription':{'value':'People cooking in a kitchen.'}}}]}
    def test_photo_candidate(self):
        p=candidate(self.fixture(),('cook','kitchen'),'2026-12-03');self.assertEqual(p['id'],'commons-12345');self.assertEqual(p['author'],'Example author');self.assertEqual(p['words'],['cook','kitchen'])
    def test_ineligible_metadata(self):
        x=self.fixture();x['imageinfo'][0]['extmetadata']['LicenseShortName']['value']='CC BY-NC 4.0';self.assertIsNone(candidate(x,('cook','kitchen'),'2026-12-03'));self.assertIsNone(candidate(self.fixture(),('cook','train'),'2026-12-03'))
    def test_news_filter(self):
        body=('The agency will hold a public event in the visitor center. Members of the public can attend an educational presentation about ongoing science research. The event will provide information about projects and allow visitors to ask questions of researchers who work with the agency. ')
        xml=f'<rss><channel><item><title>Science news</title><link>https://www.nasa.gov/news-release/example/</link><description>{body}</description></item><item><title>Third party</title><link>https://www.nasa.gov/news-release/other/</link><description>Reuters. {body}</description></item></channel></rss>'
        rows=extract(xml.encode());self.assertEqual(len(rows),1);self.assertTrue(rows[0]['id'].startswith('rss-'))
    def test_inflection(self):
        self.assertTrue(matches('people','Students working in a classroom'));self.assertTrue(matches('carry','carrying boxes'));self.assertFalse(matches('car','carpet'))
if __name__=='__main__': unittest.main()

from http_fetch import fetch, retry_seconds, Cooldown
from urllib.error import HTTPError
from email.message import Message
import datetime as dt
class NewRefreshTests(unittest.TestCase):
    def test_retry_after(self):
        self.assertEqual(retry_seconds('120'),120)
        self.assertEqual(retry_seconds('Thu, 03 Dec 2026 00:01:00 GMT',now=dt.datetime(2026,12,3,tzinfo=dt.timezone.utc)),61)
    def test_long_cooldown_stops_without_retry(self):
        calls=[];headers=Message();headers['Retry-After']='120'
        def opener(*a,**kw):calls.append(1);raise HTTPError('https://example.org',429,'Too many',headers,None)
        with self.assertRaises(Cooldown) as result:fetch('https://example.org','application/json',opener=opener,sleeper=lambda s:self.fail('must not sleep'))
        self.assertEqual(result.exception.seconds,120);self.assertEqual(len(calls),1)
    def test_short_retry_respects_header(self):
        calls=[];waits=[];headers=Message();headers['Retry-After']='3'
        class Resp:
            def __enter__(self):return self
            def __exit__(self,*args):pass
            def read(self,n):return b'{}'
        def opener(*a,**kw):
            calls.append(1)
            if len(calls)==1:raise HTTPError('https://example.org',429,'Too many',headers,None)
            return Resp()
        self.assertEqual(fetch('https://example.org','application/json',opener=opener,sleeper=waits.append),b'{}');self.assertEqual(waits,[3])
    def test_reject_portrait(self):
        p=RefreshTests().fixture();p['title']='File:Portrait of people cooking in kitchen.jpg';self.assertIsNone(candidate(p,('cook','kitchen'),'2026-12-03'))
    def test_voa_requires_provenance(self):
        body='The library plans to open a new reading room next month. Visitors can register for a tour by contacting the main office. Local residents will be able to borrow books and attend workshops that help them develop new practical skills for everyday life.'
        template='<rss><channel><item><title>Library update</title><link>https://learningenglish.voanews.com/a/test.html</link><author>{}</author><description>'+body+'</description></item></channel></rss>'
        self.assertEqual(len(extract(template.format('VOA Learning English').encode(),'voa')),1)
        self.assertEqual(len(extract(template.format('Reuters').encode(),'voa')),0)
        self.assertEqual(len(extract(template.format('').encode(),'voa')),0)
