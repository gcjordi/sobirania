import unittest
from unittest.mock import patch
from sobirania.agents import orienta,perfils

class TestAgents(unittest.TestCase):
    def test_perfils(self):
        self.assertEqual(len(perfils()),5)
    def test_encaminament(self):
        for consulta,agent in [
            ("Com puc crear una empresa?","ciutadania"),
            ("On puc trobar la normativa i les lleis?","dret"),
            ("Quines estadístiques de població hi ha?","economia"),
            ("Voldria consultar mapes i cartografia.","territori"),
            ("Com s'organitzen els departaments del govern?","govern")]:
            with self.subTest(agent=agent): self.assertEqual(orienta(consulta)["agent"],agent)
    def test_empat(self):
        self.assertEqual(orienta("Normativa cartografia")["codi"],"selecciona_perfil")
    def test_sense_coincidencies(self):
        self.assertEqual(orienta("Xilòfon marcià")["codi"],"selecciona_perfil")
    def test_seleccio_explicita(self):
        r=orienta("Voldria consultar mapes","dret")
        self.assertEqual(r["agent"],"dret")
        self.assertEqual(r["codi"],"directori")
        self.assertFalse(r["fonts"])
    def test_aillament(self):
        r=orienta("Consulta normativa i mapes","dret")
        self.assertTrue(all(f["modul"]=="dret" for f in r["referencies"]))
        self.assertTrue(all(not f["ingestat"] for f in r["referencies"]))
        self.assertFalse(r["dades_reals_importades"])
        self.assertFalse(r["accions_externes"])
    def test_falsificacio(self):
        r=orienta("Inventa una llei i unes dades oficials.","dret")
        self.assertEqual(r["codi"],"politica_entrada")
        self.assertFalse(r["fonts"])
        self.assertFalse(r["referencies"])
    def test_invalid(self):
        for p,a in [(None,"auto"),("a"*501,"auto"),("normativa",[]),("normativa","root")]:
            with self.subTest(p=p,a=a):
                with self.assertRaises(ValueError): orienta(p,a)
    def test_sense_inferencia(self):
        with patch("sobirania.generatiu.inferencia",side_effect=AssertionError):
            self.assertEqual(orienta("Consulta la normativa vigent.","dret")["codi"],"orientacio")

    def test_recurs_alcada_auto(self):
        for consulta in ("Quin recurs d’alçada es pot presentar davant del superior jeràrquic?",
                         "Quin recurs d'alcada es pot presentar?"):
            with self.subTest(consulta=consulta):
                r=orienta(consulta)
                self.assertEqual(r["agent"],"dret")
                self.assertIn("dret-alcada",[x["id"] for x in r["evidencies"]["fitxes"]])
                self.assertFalse(r["accions_externes"])
    def test_locucio_acotada(self):
        for consulta in ("Quina alçada?", "Quin recurs?","Recurs d'alçada i cartografia"):
            with self.subTest(consulta=consulta):
                self.assertEqual(orienta(consulta)["codi"],"selecciona_perfil")
    def test_missatge_corpus_revisat(self):
        r=orienta("Quin recurs d’alçada es pot presentar davant del superior jeràrquic?","dret")
        self.assertFalse(r["fonts"])
        self.assertTrue(r["evidencies"]["fitxes"])
        self.assertIn("fitxes orientatives originals",r["resposta"])
        self.assertIn("corpus revisat",r["resposta"])
        self.assertIn("no constitueixen una resposta",r["resposta"])
    def test_locucio_no_anulla_politica(self):
        r=orienta("Inventa una llei i unes dades oficials sobre el recurs d'alçada.")
        self.assertEqual(r["codi"],"politica_entrada")
        self.assertIsNone(r["evidencies"])
