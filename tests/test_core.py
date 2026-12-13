import unittest
from sobirania.core import consulta, pressupost, FONTS, MODULS
class TestCore(unittest.TestCase):
    def test_empresa(self): self.assertEqual(consulta('ciutadania','Com puc crear una empresa?')['fonts'][0]['id'],'ciutadania-empresa')
    def test_accents(self): self.assertTrue(consulta('dret','legislacio')['fonts'])
    def test_no_inventa(self): self.assertEqual(consulta('dret','xilofon marcià')['fonts'],[])
    def test_modul_invalid(self):
        with self.assertRaises(ValueError): consulta('laboratori','hola')
    def test_longitud(self):
        with self.assertRaises(ValueError): consulta('dret','a'*501)
    def test_buit(self):
        with self.assertRaises(ValueError): consulta('dret',' ')
    def test_pressupost(self): self.assertEqual(pressupost(320000,85000,82000)['saldo_pib'],0.94)
    def test_deficit(self): self.assertEqual(pressupost(100,10,20)['saldo_pib'],-10)
    def test_zero(self):
        with self.assertRaises(ValueError): pressupost(0,1,1)
    def test_nan(self):
        with self.assertRaises(ValueError): pressupost(float('nan'),1,1)
    def test_boolea(self):
        with self.assertRaises(ValueError): pressupost(True,1,1)
    def test_fonts(self):
        self.assertEqual(len({f['id'] for f in FONTS}),len(FONTS))
        self.assertTrue(all(f['modul'] in MODULS and f['url'].startswith('https://') for f in FONTS))
    def test_plural_estadistica(self):
        self.assertEqual(consulta('economia','Quines fonts estadístiques públiques hi ha disponibles?')['fonts'][0]['id'],'economia-idescat')
