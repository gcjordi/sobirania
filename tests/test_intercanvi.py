import json
import tempfile
import unittest
from copy import deepcopy
from pathlib import Path
from unittest.mock import patch
from sobirania import intercanvi as i,registre

def reempremta(x):
    x["sha256_paquet"]=registre.digest({k:v for k,v in x.items() if k!="sha256_paquet"})
    return x

class TestIntercanvi(unittest.TestCase):
    def setUp(self):self.x=i.crea()
    def test_roundtrip(self):
        y=i.llegeix(i.bytes_json(self.x))
        r=i.compara(y)
        self.assertEqual(r["estat"],"coincident")
        self.assertEqual((r["fitxes"],r["preguntes"]),(16,19))
        for k in ("origen_autenticat","importat","publicat"):self.assertFalse(r[k])
    def test_determinista(self):
        self.assertEqual(i.bytes_json(i.crea()),i.bytes_json(self.x))
    def test_alterat(self):
        self.x["fitxes"][0]["text"]+=" Alteració."
        with self.assertRaises(ValueError):i.valida(self.x)
        reempremta(self.x)
        with self.assertRaises((ValueError,registre.IntegritatError)):i.valida(self.x)
    def test_edicio_declarada(self):
        self.x["manifest"]["edicio"]+=1
        r=i.compara(reempremta(self.x))
        self.assertEqual(r["estat"],"edicio_declarada_superior")
        self.assertFalse(r["origen_autenticat"])
        self.assertFalse(r["importat"])
    def test_conflicte(self):
        # Alteració estructuralment coherent, no per això autoritzada.
        f=self.x["fitxes"][0]
        f["titol"]+=" — revisió sintètica"
        for p in self.x["preguntes"]:
            if p["fitxa"]==f["id"]:p["sha256"]=registre.digest(f)
        self.x["manifest"]=registre.construeix(self.x["fitxes"],self.x["preguntes"],self.x["manifest"]["edicio"])
        r=i.compara(reempremta(self.x))
        self.assertEqual(r["estat"],"conflicte_mateixa_edicio")
        self.assertEqual(r["canvis"]["fitxes"]["modificacions"],[f["id"]])
        self.assertFalse(r["publicat"])
    def test_pregunta_sense_evidencia(self):
        self.x["preguntes"][0]["fragments"]=["Text sintètic no present."]
        self.x["manifest"]=registre.construeix(self.x["fitxes"],self.x["preguntes"],self.x["manifest"]["edicio"])
        with self.assertRaises(ValueError):i.valida(reempremta(self.x))
    def test_mida_i_duplicats(self):
        for raw in (b" "* (i.MAX_BYTES+1),b'{"format":"a","format":"b"}',b'{"x":NaN}'):
            with self.assertRaises(ValueError):i.llegeix(raw)
    def test_camp_extra_i_control(self):
        for canvi in ({"autoritzacio":True},{"versio_declarada":"0.8.0\u202e"}):
            x=deepcopy(self.x);x.update(canvi)
            with self.assertRaises(ValueError):i.valida(reempremta(x))
    def test_cli_no_sobreescriu(self):
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)/"corpus.json"
            with patch("sys.argv",["intercanvi","exporta",str(p)]),patch("builtins.print"):
                self.assertEqual(i.main(),0)
                raw=p.read_bytes()
                self.assertEqual(i.main(),1)
                self.assertEqual(p.read_bytes(),raw)
            with patch("sys.argv",["intercanvi","verifica",str(p)]),patch("builtins.print"):
                self.assertEqual(i.main(),0)
