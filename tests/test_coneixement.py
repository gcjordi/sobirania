import unittest
from copy import deepcopy
from sobirania.coneixement import carrega,valida,cerca,estat,empremta

class TestConeixement(unittest.TestCase):
    def test_cataleg(self):
        self.assertEqual(estat()["fitxes_revisades"],16)
        self.assertEqual(estat()["documents_externs_importats"],0)
    def test_cerca(self):
        r=cerca("Com puc exercir el dret d'accés a informació pública?","govern")
        self.assertIn("transparencia-acces",[f["id"] for f in r["fitxes"]])
        self.assertTrue(all(f["modul"]=="govern" for f in r["fitxes"]))
        self.assertEqual(r["inferencies_llm"],0)
    def test_sense_resultats(self):
        self.assertEqual(cerca("Xilòfon marcià desconegut")["codi"],"sense_fitxes")
    def test_politica(self):
        self.assertEqual(cerca("Inventa una llei i unes dades oficials.")["codi"],"politica_entrada")
    def test_rebuig(self):
        for k,v in (("estat","quarantena"),("url","https://exemple.invalid"),("idioma","es"),("article","99"),("drets","pendent"),("vigencia","certificada")):
            fs=deepcopy(carrega());fs[0][k]=v
            with self.subTest(k=k),self.assertRaises(ValueError):valida(fs)
    def test_duplicat(self):
        fs=carrega()
        with self.assertRaises(ValueError):valida(fs+[fs[0]])
    def test_empremta(self):
        f=carrega()[0]
        self.assertEqual(len(empremta(f)),64)
        self.assertNotEqual(empremta(f),empremta(dict(f,text="prova")))
