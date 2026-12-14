import unittest,tempfile
from pathlib import Path
from svr.core import Catalog
class Tests(unittest.TestCase):
    def test_scope(self):
        with tempfile.TemporaryDirectory() as d:
            c=Catalog(Path(d)/"s.db")
            with self.assertRaises(PermissionError): c.register("a","cam","Demo")
            c.register("a","cam","Demo",authorized=True)
            c.index("a","cam","clip","a"*64)
            self.assertEqual(len(c.list("a","cam")),1)
            self.assertEqual(c.list("b","cam"),[])
            with self.assertRaises(PermissionError): c.index("b","cam","clip","a"*64)
    def test_digest(self):
        with tempfile.TemporaryDirectory() as d:
            c=Catalog(Path(d)/"s.db")
            c.register("a","cam","Demo",authorized=True)
            with self.assertRaises(ValueError): c.index("a","cam","clip","not-a-hash")
