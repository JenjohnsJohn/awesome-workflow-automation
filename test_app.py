import unittest,app
class Tests(unittest.TestCase):
    def test_workflow(self):
        self.assertEqual(app.order(["fetch","transform","publish"],[("fetch","transform"),("transform","publish")]),["fetch","transform","publish"])
        with self.assertRaises(ValueError):app.order(["a","b"],[("a","b"),("b","a")])
if __name__=="__main__":unittest.main()
