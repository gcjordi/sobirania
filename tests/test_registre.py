import json
import tempfile
import unittest
from copy import deepcopy
from pathlib import Path
from unittest.mock import patch
from sobirania import registre, coneixement, cobertura

class TestRegistre(unittest.TestCase):
    def setUp(self):
        self.fs,self.ps=registre.dades_candidatures()
        self.m=registre.carrega_manifest()
    def test_edicio(self):
        self.assertEqual(registre.construeix(self.fs,self.ps,1),self.m)
        r=registre.estat()
        self.assertEqual((r["edicio"],r["fitxes"],r["preguntes"]),(1,12,15))
        self.assertEqual(r["integritat"],"verificada")
    def test_ordres(self):
        self.assertEqual(registre.entrades(self.fs[::-1]),self.m["fitxes"])
    def test_canvi(self):
        x=deepcopy(self.fs);x[0]["text"]+=" Canvi."
        with self.assertRaises(registre.IntegritatError):registre.verifica("fitxes",x,self.m)
        with self.assertRaises(registre.IntegritatError):registre.verifica("fitxes",self.fs[1:],self.m)
        y=deepcopy(self.ps);y[0]["pregunta"]="Pregunta modificada?"
        with self.assertRaises(registre.IntegritatError):registre.verifica("preguntes",y,self.m)
    def test_manifest_incorrecte(self):
        for k,v in (("edicio",True),("esquema",True),("fitxes",self.m["fitxes"]*2),("preguntes",[])):
            x=dict(self.m,**{k:v})
            with self.assertRaises(ValueError):registre.valida_manifest(x)
    def test_error_runtime(self):
        with patch("sobirania.coneixement.verifica",side_effect=registre.IntegritatError):
            with self.assertRaises(registre.IntegritatError):coneixement.cerca("Com puc consultar informació pública?")
        with patch("sobirania.cobertura.verifica",side_effect=registre.IntegritatError):
            with self.assertRaises(registre.IntegritatError):cobertura.respon("acces-edat")
    def test_diff(self):
        fs=deepcopy(self.fs);fs[0]["text"]+=" Canvi."
        ps=deepcopy(self.ps);ps.pop()
        nou=registre.construeix(fs,ps,2)
        r=registre.canvis(self.m,nou)
        self.assertEqual(r["fitxes"]["modificacions"],[fs[0]["id"]])
        self.assertEqual(r["preguntes"]["baixes"],[self.ps[-1]["id"]])
    def test_proposta_no_publicada(self):
        ps=deepcopy(self.ps);ps[0]["pregunta"]="Qui té aquest dret d'accés?"
        with tempfile.TemporaryDirectory() as d,patch("sobirania.registre.dades_candidatures",return_value=(self.fs,ps)):
            p=Path(d)/"proposta.json"
            r=registre.proposa(p)
            self.assertFalse(r["publicada"])
            self.assertEqual(json.loads(p.read_bytes())["edicio"],2)
            self.assertEqual(registre.carrega_manifest(),self.m)
            with self.assertRaises(FileExistsError):registre.proposa(p)
    def test_sense_canvis(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"proposta.json"
            with self.assertRaises(ValueError):registre.proposa(p)
            self.assertFalse(p.exists())
