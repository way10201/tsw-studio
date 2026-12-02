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
