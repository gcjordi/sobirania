import unittest
from decimal import Decimal
from unittest.mock import patch
from sobirania.fiscal import simula_fiscal,exemple_fiscal

class TestFiscal(unittest.TestCase):
    def test_any_zero(self):
        r=simula_fiscal(exemple_fiscal())
        self.assertEqual(r["resultats"]["a"][0],r["resultats"]["b"][0])
        self.assertIsNone(r["resultats"]["a"][0]["saldo_meur"])
    def test_primer_any(self):
        f=simula_fiscal(exemple_fiscal())["resultats"]["a"][1]
        self.assertEqual(f["pib_real_meur"],"326400.00")
        self.assertEqual(f["pib_nominal_meur"],"332928.00")
        self.assertEqual(f["interessos_meur"],"3000.00")
        self.assertEqual(f["ingressos_meur"],"89890.56")
        self.assertEqual(f["despesa_primaria_meur"],"83232.00")
        self.assertEqual(f["saldo_meur"],"3658.56")
        self.assertEqual(f["deute_meur"],"96341.44")
    def test_identitats(self):
        for files in simula_fiscal(exemple_fiscal())["resultats"].values():
            for a,b in zip(files,files[1:]):
                d=lambda k:Decimal(b[k])
                self.assertEqual(d("saldo_meur"),d("ingressos_meur")-d("despesa_primaria_meur")-d("interessos_meur"))
                self.assertEqual(d("deute_meur"),Decimal(a["deute_meur"])+d("nou_deute_meur")-d("amortitzacio_meur"))
                self.assertEqual(d("reserves_meur"),Decimal(a["reserves_meur"])+d("aportacio_reserves_meur")-d("us_reserves_meur"))
                self.assertEqual(d("deute_meur")-d("reserves_meur"),Decimal(a["deute_meur"])-Decimal(a["reserves_meur"])-d("saldo_meur"))
    def test_reserves_abans_deute(self):
        x=exemple_fiscal();x["escenaris"]["a"]["ingressos_pib"]=0
        f=simula_fiscal(x)["resultats"]["a"][1]
        self.assertEqual(f["us_reserves_meur"],"5000.00")
        self.assertEqual(f["nou_deute_meur"],"81232.00")
        self.assertEqual(f["reserves_meur"],"0.00")
    def test_superavit_sense_deute(self):
        x=exemple_fiscal();x["base"]["deute"]=1
        f=simula_fiscal(x)["resultats"]["a"][1]
        self.assertEqual(f["amortitzacio_meur"],"1.00")
        self.assertEqual(f["deute_meur"],"0.00")
        self.assertGreater(Decimal(f["aportacio_reserves_meur"]),0)
    def test_inflacio_zero(self):
        x=exemple_fiscal();x["escenaris"]["a"]["inflacio"]=0
        for f in simula_fiscal(x)["resultats"]["a"]:
            self.assertEqual(f["pib_real_meur"],f["pib_nominal_meur"])
    def test_sensibilitat(self):
        x=exemple_fiscal();r=simula_fiscal(x)
        alt=next(t for t in r["sensibilitat"]["a"] if t["parametre"]=="interes" and t["canvi_pp"]==1)
        x["escenaris"]["a"]["interes"]+=1
        a=r["resultats"]["a"][-1];b=simula_fiscal(x)["resultats"]["a"][-1]
        self.assertEqual(Decimal(alt["diferencies"]["deute_meur"]),Decimal(b["deute_meur"])-Decimal(a["deute_meur"]))
    def test_sensibilitat_limit(self):
        x=exemple_fiscal();x["escenaris"]["a"]["interes"]=0
        r=simula_fiscal(x)
        t=next(t for t in r["sensibilitat"]["a"] if t["parametre"]=="interes" and t["canvi_pp"]==-1)
        self.assertEqual(t["estat"],"fora_de_rang")
        self.assertIsNone(t["diferencies"])
    def test_reproduccio(self):
        r=simula_fiscal(exemple_fiscal())
        self.assertEqual(r,simula_fiscal(r["peticio_reproduible"]))
    def test_limits(self):
        for v in (True,0,16,2.5):
            x=exemple_fiscal();x["anys"]=v
            with self.assertRaises(ValueError):simula_fiscal(x)
        for v in (float("nan"),float("inf"),-1,26,"3"):
            x=exemple_fiscal();x["escenaris"]["a"]["interes"]=v
            with self.assertRaises(ValueError):simula_fiscal(x)
    def test_camps_extra(self):
        x=exemple_fiscal();x["font"]="oficial"
        with self.assertRaises(ValueError):simula_fiscal(x)
    def test_sense_llm(self):
        with patch("sobirania.generatiu.inferencia",side_effect=AssertionError):
            r=simula_fiscal(exemple_fiscal())
        self.assertFalse(r["dades_oficials"])
        self.assertEqual(r["inferencies_llm"],0)
