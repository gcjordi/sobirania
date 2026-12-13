import json
import unittest
from copy import deepcopy
from pathlib import Path
from lab.compara_risc import compara

class TestRisc(unittest.TestCase):
    def setUp(self):
        self.base=json.loads((Path(__file__).resolve().parents[1]/"lab/risc_residual.json").read_text(encoding="utf-8"))
        self.ara=deepcopy(self.base)
    def test_baseline(self):
        r=compara(self.base,self.ara)
        self.assertEqual(r["total_actual"],43)
        self.assertEqual(r["cve_uniques_actuals"],11)
        self.assertFalse(r["porta_altes_critiques"])
        self.assertFalse(r["risc_acceptat"])
        self.assertEqual(r["afegides"],[])
    def test_canvi(self):
        self.ara["altes_i_critiques"][0]["corregida"]="versio-sintetica"
        r=compara(self.base,self.ara)
        self.assertEqual(len(r["canvis"]),1)
        self.assertEqual(len(r["correccio_indicada_actual"]),1)
    def test_absent(self):
        self.ara["altes_i_critiques"].pop()
        self.ara["troballes_per_severitat"]["HIGH"]-=1
        self.assertEqual(len(compara(self.base,self.ara)["no_observades_com_altes_critiques"]),1)
    def test_nova(self):
        x=deepcopy(self.ara["altes_i_critiques"][0])
        x["id"]="CVE-SINTETICA"
        x["severitat"]="CRITICAL"
        self.ara["altes_i_critiques"].append(x)
        self.ara["troballes_per_severitat"]["CRITICAL"]+=1
        self.assertEqual(len(compara(self.base,self.ara)["afegides"]),1)
    def test_manca_cobertura_recompte(self):
        self.ara["altes_i_critiques"]=[]
        with self.assertRaises(ValueError):compara(self.base,self.ara)
    def test_no_acceptacio_automatica(self):
        self.ara["altes_i_critiques"]=[]
        self.ara["troballes_per_severitat"]["HIGH"]=0
        r=compara(self.base,self.ara)
        self.assertTrue(r["porta_altes_critiques"])
        self.assertFalse(r["risc_acceptat"])
