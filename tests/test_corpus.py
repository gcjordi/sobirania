import unittest
from sobirania.corpus import cataleg,valida_cataleg
class TestCorpus(unittest.TestCase):
    def test_registres(self):
        self.assertEqual(len(cataleg()),11)
    def test_duplicat(self):
        f=cataleg()[0]
        with self.assertRaises(ValueError): valida_cataleg([f,f])
    def test_origen_no_admes(self):
        f=dict(cataleg()[0],url="https://www.idescat.cat.example.org/")
        with self.assertRaises(ValueError): valida_cataleg([f])
    def test_ingestio_no_autoritzada(self):
        f=dict(cataleg()[0],ingestat=True)
        with self.assertRaises(ValueError): valida_cataleg([f])
    def test_metadades_incompletes(self):
        f=cataleg()[0];del f["condicions"]
        with self.assertRaises(ValueError): valida_cataleg([f])
