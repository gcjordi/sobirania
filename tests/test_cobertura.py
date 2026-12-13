import json,unittest
from pathlib import Path
from copy import deepcopy
from sobirania import cobertura
from sobirania.coneixement import carrega

class TestCobertura(unittest.TestCase):
    def dades(self):
        return json.loads(Path(cobertura.__file__).with_name("cobertura.json").read_bytes())
    def test_guia(self):
        r=cobertura.guia()
        self.assertEqual(len(r["preguntes"]),19)
        self.assertEqual(r["inferencies_llm"],0)
        self.assertTrue(all(set(x)=={"id","pregunta","modul"} for x in r["preguntes"]))
    def test_respostes_literals(self):
        fs={f["id"]:f for f in carrega()}
        for p in cobertura.guia()["preguntes"]:
            r=cobertura.respon(p["id"])
            self.assertEqual(r["codi"],"fragment_revisat")
            self.assertEqual(r["pregunta"],p["pregunta"])
            self.assertEqual(r["inferencies_llm"],0)
            self.assertEqual(r["font"]["vigencia"],"no certificada")
            self.assertIn(r["font"]["id"],fs)
            self.assertEqual(r["resposta"]," ".join(next(x for x in self.dades() if x["id"]==p["id"])["fragments"]))
    def test_no_cobertura(self):
        for id in ("termini-resposta","sancio","telefon","llicencia-local"):
            r=cobertura.respon(id)
            self.assertEqual(r["codi"],"sense_cobertura")
            self.assertIsNone(r["resposta"])
    def test_no_text_lliure(self):
        with self.assertRaises(ValueError):cobertura.respon("Quin termini tinc?")
    def test_canvi_fitxa(self):
        fs=deepcopy(carrega());fs[0]["text"]+=" Canvi."
        with self.assertRaises(ValueError):cobertura.valida(self.dades(),fs)
    def test_fragment_inventat(self):
        r=self.dades();r[0]["fragments"]=["El termini és de 30 dies."]
        with self.assertRaises(ValueError):cobertura.valida(r,carrega())
    def test_fragment_parcial(self):
        r=self.dades();r[0]["fragments"]=[r[0]["fragments"][0][:-1]]
        with self.assertRaises(ValueError):cobertura.valida(r,carrega())
    def test_duplicats(self):
        r=self.dades()
        with self.assertRaises(ValueError):cobertura.valida(r+[r[0]],carrega())
    def test_reordenacio(self):
        r=self.dades();r[0]["fragments"].reverse()
        with self.assertRaises(ValueError):cobertura.valida(r,carrega())

    def test_ampliacio_documental(self):
        r=cobertura.respon("acces-termini-resolucio")
        self.assertIn("un mes",r["resposta"])
        self.assertIn("suspendre",r["resposta"])
        self.assertEqual(r["font"]["article"],"33")
        r=cobertura.respon("documents-existents")
        self.assertIn("oposició",r["resposta"])
        self.assertEqual(r["font"]["article"],"28.2")

    def test_recurs_alcada(self):
        r=cobertura.respon("dret-alcada-objecte")
        self.assertEqual(r["font"]["article"],"121")
        self.assertIn("no esgoten la via administrativa",r["resposta"])
    def test_recurs_reposicio(self):
        r=cobertura.respon("dret-reposicio-objecte")
        self.assertEqual(r["font"]["article"],"123")
        self.assertIn("mateix òrgan",r["resposta"])
