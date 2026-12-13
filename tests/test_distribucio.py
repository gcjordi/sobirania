import tempfile
import unittest
import zipfile
from pathlib import Path
from lab.distribucio import paquet,verifica,FITXERS,comprova_enllacos

class TestDistribucio(unittest.TestCase):
    def test_llista_tancada(self):
        self.assertEqual(len(FITXERS),len(set(FITXERS)))
        self.assertTrue(all(not p.startswith(("lab/","tests/",".github/")) for p in FITXERS))
    def test_reproduccio(self):
        d={"a":b"exemple","b":b"segon"}
        self.assertEqual(paquet(d),paquet(d))
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)/"p.zip";p.write_bytes(paquet(d))
            r=verifica(p,d)
            self.assertEqual(r["fitxers_verificats"],2)
            self.assertFalse(r["autoritzacio_publica"])
    def test_alterat(self):
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)/"p.zip";p.write_bytes(paquet({"a":b"altre"}))
            with self.assertRaises(ValueError):verifica(p,{"a":b"prova"})
    def test_extra(self):
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)/"p.zip";p.write_bytes(paquet({"a":b"a","../extra":b"x"}))
            with self.assertRaises(ValueError):verifica(p,{"a":b"a"})
    def test_duplicat(self):
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)/"p.zip";p.write_bytes(paquet({"a":b"a"}))
            with zipfile.ZipFile(p,"a") as z:
                with self.assertWarns(UserWarning):z.writestr("a",b"b")
            with self.assertRaises(ValueError):verifica(p,{"a":b"a"})

    def test_enllacos_interns(self):
        comprova_enllacos({"README.md":b"[guia](docs/guia.md#apartat)", "docs/guia.md":b"[inici](../README.md) [seccio](#apartat)"})
    def test_enllacos_externs(self):
        comprova_enllacos({"README.md":b"[font](https://github.com/exemple/prova) [contacte](mailto:exemple@example.org)"})
    def test_enllac_absent(self):
        with self.assertRaises(ValueError):
            comprova_enllacos({"README.md":b"[guia](docs/no-hi-es.md)"})
