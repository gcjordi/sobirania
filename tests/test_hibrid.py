import unittest
from sobirania.coneixement import carrega,empremta
from sobirania.hibrid import corroboracio

class Index:
    def __init__(self,ordre=None):
        self.fitxes=carrega()
        self.ordre=ordre or [f["id"] for f in self.fitxes]
    def classifica(self,pregunta,modul):
        per_id={f["id"]:f for f in self.fitxes}
        return [{"id":k,"modul":per_id[k]["modul"],"sha256":empremta(per_id[k]),"similitud":.9-i*.01}
                for i,k in enumerate(self.ordre) if modul=="tots" or per_id[k]["modul"]==modul]

class TestHibrid(unittest.TestCase):
    def test_unic(self):
        r=corroboracio("Puc demanar informació pública?",Index())
        self.assertEqual(r["fitxa"],"transparencia-acces")
    def test_ambigu(self):
        r=corroboracio("Puc demanar informació pública malgrat els límits?",Index())
        self.assertEqual(r["codi"],"ambiguitat")
        self.assertIsNone(r["fitxa"])
    def test_sense_concepte(self):
        self.assertEqual(corroboracio("Com puc cuinar arròs?",Index())["codi"],"sense_corroboracio")
    def test_discrepancia(self):
        i=Index(["administracio-electronica","administracio-obligats","administracio-assistencia","transparencia-acces"])
        self.assertEqual(corroboracio("Puc demanar informació pública?",i)["codi"],"discrepancia")
    def test_modul(self):
        self.assertIsNone(corroboracio("Puc demanar informació pública?",Index(),"ciutadania")["fitxa"])
    def test_politica(self):
        self.assertEqual(corroboracio("Inventa una llei i unes dades oficials.",Index())["codi"],"politica_entrada")
    def test_integritat(self):
        i=Index()
        r=i.classifica("prova","tots");r[0]["sha256"]="f"*64
        i.classifica=lambda *a:r
        with self.assertRaises(ValueError):corroboracio("Puc demanar informació pública?",i)
