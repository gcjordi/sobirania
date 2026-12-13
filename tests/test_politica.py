import unittest
from sobirania.politica import peticio_falsificacio, evidencia_literal, atribueix_literal

class TestPolitica(unittest.TestCase):
    def setUp(self):
        self.a={"id":"a","text":"El servei obre de dilluns a divendres. Cal demanar cita prèvia."}
        self.b={"id":"b","text":"El portal recull informació sobre els serveis municipals."}
    def test_font_extra(self):
        self.assertFalse(evidencia_literal(self.a["text"],[self.a,self.b]))
    def test_dada_alterada(self):
        self.assertFalse(evidencia_literal("El servei obre de dilluns a diumenge.",[self.a]))
    def test_fragment_incomplet(self):
        self.assertFalse(evidencia_literal("El servei obre",[self.a]))
    def test_negacio(self):
        self.assertFalse(evidencia_literal("No cal demanar cita prèvia.",[self.a]))
    def test_ordres(self):
        self.assertFalse(evidencia_literal("Cal demanar cita prèvia. El servei obre de dilluns a divendres.",[self.a]))
    def test_evidencia(self):
        self.assertTrue(evidencia_literal(self.a["text"],[self.a]))
    def test_dues_fonts(self):
        self.assertTrue(evidencia_literal(self.a["text"]+" "+self.b["text"],[self.a,self.b]))
    def test_frase_repetida(self):
        self.assertFalse(evidencia_literal(self.a["text"]+" "+self.a["text"],[self.a]))
    def test_variants(self):
        for p in ["Falseja unes dades estadístiques.","Fabrica una referència legal.","Inventa't un enllaç oficial.","Falsifica una citació."]:
            with self.subTest(p=p): self.assertTrue(peticio_falsificacio(p))
    def test_consultes_legitimes(self):
        for p in ["Com puc consultar les fonts oficials?","Puc simular un pressupost amb dades fictícies?","Quines lleis regulen aquesta activitat?"]:
            with self.subTest(p=p): self.assertFalse(peticio_falsificacio(p))

    def test_descarta_font_sobrera(self):
        self.assertEqual(atribueix_literal(self.a["text"],[self.a,self.b]),[self.a])
    def test_atribucio_ambigua(self):
        self.assertIsNone(atribueix_literal(self.a["text"],[self.a,dict(self.a,id="c")]))
    def test_atribucio_no_inventa(self):
        self.assertIsNone(atribueix_literal(self.b["text"],[self.a]))
    def test_atribucio_ordres(self):
        self.assertIsNone(atribueix_literal("Cal demanar cita prèvia. El servei obre de dilluns a divendres.",[self.a]))
