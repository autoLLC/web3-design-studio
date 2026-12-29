"""Fictional, in-memory marks for the local preflight."""
import unittest
from check_mark import inspect
def svg(body):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32">'+body+'</svg>').encode()
class MarkTests(unittest.TestCase):
    def test_path(self):
        self.assertEqual(inspect(svg('<path fill="currentColor" d="M1 1 L3 1 L2 4 Z"/>')),([],[]))
    def test_reject(self):
        for body in ('<script/>','<image/>','<text>ABC</text>', '<path d="M0 0" onload=""/>','<path d="M0 0" fill="url(#local)"/>','<rect style=""/>','<path/>','<svg><line/></svg>'):
            self.assertTrue(inspect(svg(body))[0])
        for data in (b'<svg>',b'x'*512001,b'<!DOCTYPE svg>'+svg('<line/>'),svg('<circle/>').replace(b'32 32',b'NaN 1'),svg('<circle/>').replace(b'32 32',b'0 1')):
            self.assertTrue(inspect(data)[0])
    def test_variants(self):
        self.assertTrue(inspect(svg('<circle fill="#000"/><rect fill="#aaa"/>'))[1])
if __name__=='__main__':
    unittest.main()
