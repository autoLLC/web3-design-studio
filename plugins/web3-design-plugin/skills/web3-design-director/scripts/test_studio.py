import unittest, studio
from pathlib import Path
from unittest.mock import patch
from tempfile import TemporaryDirectory
class Routes(unittest.TestCase):
    def test_files(self):
        r=studio.check()
        self.assertGreaterEqual(r['jobs'],36)
        self.assertEqual(r['skills'],20)
    def test_scope(self):
        for key in studio.JOBS:
            for m in ('plan','brief','review','test'):
                r=studio.route(key,m)
                self.assertEqual(r['mode'],m)
                self.assertIn('boundary',r)
                self.assertLessEqual(len(r['open_in_order']),4)
        for key in ('audit','brief','rewrite'):
            self.assertRaises(ValueError,studio.route,key,'build')
    def test_fail_closed(self):
        with TemporaryDirectory() as tmp, patch.object(studio,'ROOT',Path(tmp)):
            self.assertTrue(studio.route('wallet','review')['missing'])
            self.assertRaises(ValueError,studio.check)
        self.assertRaises(ValueError,studio.route,'../../sample','plan')
    def test_different_owners(self):
        for key,name in [('chart','panelui-web'),('proof','onchain-proof'),('docs','anti-ai-design'),('swap','web3-product-ux'),('diagram','diagram-design')]:
            self.assertEqual(studio.JOBS[key]['read'][0],name)
    def test_aliases(self):
        for name,expected in studio.ALIASES.items():
            self.assertEqual(studio.route(name.upper(),'plan')['job'],expected)
        self.assertEqual(studio.route('receipt','build')['job'],'rewards')
        self.assertRaises(ValueError,studio.route,'reframe','build')
    def test_search(self):
        self.assertEqual(studio.search(''),[])
        r=studio.search('wallet',3,{'web3-product-ux'})
        self.assertTrue(r and all(x['path'].startswith('web3-product-ux/') for x in r))
        self.assertEqual(studio.search('zzzzunrecognizedword'),[])
if __name__=='__main__':unittest.main()
