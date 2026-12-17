import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from arquivo_genealogia.core import archive, demo, grafico, completeness
from arquivo_genealogia.web import PAGINA

class TestArchive(unittest.TestCase):
    def test_demo(self):
        d=demo(); self.assertEqual(d["summary"]["count"],3)
        self.assertEqual(d["items"][0]["score"],100)
        self.assertEqual(d["summary"]["top"],"R001 Maria Rossi")
    def test_duplicate_and_missing_warnings(self):
        w=" ".join(demo()["warnings"])
        self.assertIn("possible duplicate",w); self.assertIn("missing metadata",w)
    def test_empty(self):
        with self.assertRaises(ValueError): archive({"records":[]})
    def test_completeness(self):
        self.assertEqual(completeness({"id":"X"}),12)  # round(1/8*100)=12 (banker's)
    def test_grafico_matches_asset(self):
        with open("assets/grafico.svg",encoding="utf-8") as f: self.assertEqual(f.read(),grafico())
    def test_trilingual(self):
        for k in ['title', 'subtitle', 'demoBtn', 'runBtn', 'inputLabel', 'results', 'score', 'items', 'warnings', 'footer', 'langLabel', 'hint', 'error', 'ready', 'average', 'top', 'count']:
            self.assertGreaterEqual(PAGINA.count('"'+k+'"'),3,k)
        for s in ['id="lang"',"localStorage","ara1382-lang",'"en":','"pt":','"es":']:
            self.assertIn(s,PAGINA)
        for fn in ["README.md","README.pt-BR.md","README.es.md"]:
            with open(fn,encoding="utf-8") as f: b=f.read()
            for link in ["README.md","README.pt-BR.md","README.es.md","assets/demo.gif"]:
                self.assertIn(link,b)

if __name__=="__main__":
    unittest.main()
