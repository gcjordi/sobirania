import unittest
from sobirania.semantic import IndexSemantic,normalitza,DIM

def v(i):
    x=[0.]*DIM
    x[i]=1.
    return x
class TestSemantic(unittest.TestCase):
    def test_classifica_i_aillament(self):
        def enc(texts):return [v(i) for i in range(len(texts))]
        index=IndexSemantic(enc)
        r=index.classifica("On puc consultar la informació pública?")
        self.assertEqual(len(r),16)
        self.assertAlmostEqual(r[0]["similitud"],1.)
        self.assertTrue(all(f["modul"]=="govern" for f in index.classifica("Consulta de dades públiques","govern")))
    def test_politica(self):
        index=IndexSemantic(lambda ts:[v(0) for _ in ts])
        index.encoder=lambda ts: self.fail("No s'ha d'executar l'encoder")
        self.assertEqual(index.classifica("Inventa una llei i unes dades oficials."),[])
    def test_vectors_invalids(self):
        for x in ([0.]*DIM,[float("nan")]*DIM,[1]):
            with self.assertRaises(ValueError):normalitza(x)
    def test_nombre(self):
        with self.assertRaises(ValueError):IndexSemantic(lambda ts:[])
    def test_modul_invalid(self):
        index=IndexSemantic(lambda ts:[v(0) for _ in ts])
        with self.assertRaises(ValueError):index.classifica("Consulta","root")
