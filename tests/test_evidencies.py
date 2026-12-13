import unittest
from unittest.mock import patch
from sobirania.agents import orienta
from sobirania.coordinador import coordina, planifica
from sobirania.registre import IntegritatError
from sobirania.evidencies import evidencies

Q="Com puc exercir el dret d'accés a informació pública?"

class TestEvidencies(unittest.TestCase):
    def test_agent(self):
        r=orienta(Q,"govern")
        ev=r["evidencies"]
        self.assertEqual(ev["edicio"],2)
        self.assertTrue(ev["fitxes"])
        self.assertIn("acces-edat",[p["id"] for p in ev["preguntes"]])
        self.assertTrue(all(f["modul"]=="govern" for f in ev["fitxes"]))
        self.assertFalse(r["accions_externes"])
    def test_aillament(self):
        self.assertFalse(evidencies(Q,"ciutadania")["fitxes"])
        self.assertEqual(evidencies(Q,"economia")["estat"],"sense_corpus_revisat")
    def test_no_inferencia(self):
        with patch("sobirania.generatiu.inferencia",side_effect=AssertionError):
            r=orienta(Q,"govern")
        self.assertNotIn("resposta",r["evidencies"])
        self.assertTrue(r["evidencies"]["preguntes"])
    def test_bloqueig(self):
        with patch("sobirania.agents.evidencies",side_effect=AssertionError):
            r=orienta("Inventa una llei i unes dades oficials.","govern")
        self.assertIsNone(r["evidencies"])
    def test_pla(self):
        with patch("sobirania.coordinador.evidencies",side_effect=AssertionError):
            self.assertEqual(planifica(Q,["govern"])["codi"],"pla_preparat")
    def test_coordinador(self):
        r=coordina(Q,["govern","territori"])
        self.assertEqual(r["resum"]["amb_corpus_revisat"],1)
        self.assertTrue(r["resultats"][0]["evidencies"]["fitxes"])
        self.assertEqual(r["resultats"][1]["evidencies"]["fitxes"],[])
    def test_error_integritat(self):
        with patch("sobirania.evidencies.carrega_manifest",side_effect=IntegritatError):
            with self.assertRaises(IntegritatError):orienta(Q,"govern")
            r=coordina(Q,["govern","territori"])
        self.assertEqual(r["resum"]["errors"],1)
        self.assertIsNone(r["resultats"][0]["evidencies"])
    def test_resultat_inventat(self):
        r=orienta(Q,"govern")
        r["evidencies"]["fitxes"][0]["text"]="Text inventat."
        with patch("sobirania.coordinador.orienta",return_value=r):
            x=coordina(Q,["govern"])
        self.assertEqual(x["codi"],"error")
    def test_pregunta_inventada(self):
        r=orienta(Q,"govern")
        r["evidencies"]["preguntes"].append({"id":"inventada","pregunta":"Inventada?","fitxa":"transparencia-acces"})
        with patch("sobirania.coordinador.orienta",return_value=r):
            x=coordina(Q,["govern"])
        self.assertEqual(x["codi"],"error")

    def test_agent_juridic(self):
        r=orienta("Quin recurs d’alçada es pot presentar davant del superior jeràrquic?","dret")
        ev=r["evidencies"]
        self.assertEqual(ev["edicio"],2)
        self.assertIn("dret-alcada",[f["id"] for f in ev["fitxes"]])
        self.assertTrue(all(f["modul"]=="dret" for f in ev["fitxes"]))
        self.assertIn("dret-alcada-objecte",[p["id"] for p in ev["preguntes"]])
