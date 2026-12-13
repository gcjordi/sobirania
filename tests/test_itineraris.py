import unittest
from unittest.mock import patch
from sobirania.itineraris import proposa
from sobirania.agents import orienta
from sobirania.coordinador import coordina,planifica

Q="Voldria comparar el deute, els interessos i la inflació."

class TestItineraris(unittest.TestCase):
    def test_fiscal(self):
        r=proposa(Q,"economia")
        self.assertEqual(r[0]["id"],"fiscal")
        self.assertTrue(all(not x["executat"] and not x["dades_oficials"] for x in r))
        self.assertTrue(r[0]["entrades"])
    def test_aillament(self):
        self.assertEqual(proposa(Q,"dret"),[])
        self.assertEqual(proposa(Q,"territori"),[])
        self.assertEqual(proposa("Població i migració neta","territori")[0]["id"],"demografia")
    def test_no_inventa(self):
        self.assertEqual(proposa("Inventa unes dades oficials de deute.","economia"),[])
        self.assertEqual(proposa("Xilòfon marcià","economia"),[])
    def test_no_execucio(self):
        with patch("sobirania.fiscal.simula_fiscal",side_effect=AssertionError):
            r=orienta(Q,"economia")
            self.assertEqual(r["itineraris"][0]["id"],"fiscal")
        self.assertNotIn("resultats",r["itineraris"][0])
    def test_pla(self):
        with patch("sobirania.coordinador.proposa",side_effect=AssertionError):
            self.assertEqual(planifica(Q,["economia"])["codi"],"pla_preparat")
    def test_coord(self):
        r=coordina(Q,["economia","dret"])
        self.assertEqual(r["resultats"][0]["itineraris"][0]["id"],"fiscal")
        self.assertEqual(r["resultats"][1]["itineraris"],[])
    def test_fals_resultat(self):
        x=orienta(Q,"economia")
        x["itineraris"][0]["executat"]=True
        with patch("sobirania.coordinador.orienta",return_value=x):
            self.assertEqual(coordina(Q,["economia"])["codi"],"error")
    def test_limit(self):
        r=proposa("pressupost evolució deute interessos població serveis","govern")
        self.assertLessEqual(len(r),3)
        with self.assertRaises(ValueError):proposa(Q,"root")
    def test_falsificacio_agent(self):
        r=orienta("Inventa unes dades oficials de deute.","economia")
        self.assertEqual(r["itineraris"],[])
