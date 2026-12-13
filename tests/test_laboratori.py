import unittest
from decimal import Decimal
from unittest.mock import patch
from sobirania.laboratori import simula,exemple,repartiment

class TestLaboratori(unittest.TestCase):
    def test_base_comuna(self):
        r=simula(exemple())
        self.assertEqual(r["resultats"]["a"][0],r["resultats"]["b"][0])
        self.assertIsNone(r["resultats"]["a"][0]["assignacio_meur"])
        self.assertEqual(r["resultats"]["a"][0]["saldo_acumulat_meur"],"0.00")
    def test_primer_any(self):
        r=simula(exemple())["resultats"]["a"][1]
        self.assertEqual(r["pib_meur"],"329600.00")
        self.assertEqual(r["poblacio"],8040000)
        self.assertEqual(r["ingressos_meur"],"88992.00")
        self.assertEqual(r["despeses_meur"],"84460.00")
        self.assertEqual(r["saldo_meur"],"4532.00")
    def test_identitats(self):
        r=simula(exemple())
        for fs in r["resultats"].values():
            acum=Decimal(0)
            for f in fs[1:]:
                self.assertEqual(sum(map(Decimal,f["assignacio_meur"].values())),Decimal(f["despeses_meur"]))
                self.assertEqual(Decimal(f["saldo_meur"]),Decimal(f["ingressos_meur"])-Decimal(f["despeses_meur"]))
                acum+=Decimal(f["saldo_meur"])
                self.assertEqual(Decimal(f["saldo_acumulat_meur"]),acum)
    def test_repartiment_petit(self):
        r=repartiment(Decimal("0.03"),dict.fromkeys(("salut","educacio","proteccio_social","infraestructures","altres"),Decimal(20)))
        self.assertEqual(sum(map(Decimal,r.values())),Decimal("0.03"))
        self.assertEqual(list(r.values()),["0.01","0.01","0.01","0.00","0.00"])
    def test_reproduccio(self):
        x=exemple()
        r=simula(x)
        self.assertEqual(r,simula(x))
        x["escenaris"]["a"]["creixement_pib"]=4
        self.assertNotEqual(r["sha256_hipotesis"],simula(x)["sha256_hipotesis"])
    def test_diferencies(self):
        r=simula(exemple())
        a,b=(r["resultats"][k][-1] for k in ("a","b"))
        self.assertEqual(Decimal(r["diferencia_final_b_menys_a"]["saldo_meur"]),Decimal(b["saldo_meur"])-Decimal(a["saldo_meur"]))
    def test_horitzo(self):
        x=exemple();x["anys"]=15
        self.assertEqual(len(simula(x)["resultats"]["a"]),16)
        for v in (0,16,True,1.5):
            x["anys"]=v
            with self.assertRaises(ValueError):simula(x)
    def test_valors_invalids(self):
        for v in (True,"320000",float("inf"),float("nan"),0,10000001,0.001):
            x=exemple();x["base"]["pib"]=v
            with self.subTest(v=v):
                with self.assertRaises(ValueError):simula(x)
    def test_repartiment_invalid(self):
        x=exemple();x["escenaris"]["a"]["repartiment"]["salut"]=26
        with self.assertRaises(ValueError):simula(x)
    def test_camps_extra(self):
        x=exemple();x["font"]="oficial"
        with self.assertRaises(ValueError):simula(x)
    def test_sense_llm(self):
        with patch("sobirania.generatiu.inferencia",side_effect=AssertionError):
            r=simula(exemple())
        self.assertFalse(r["dades_oficials"])
        self.assertEqual(r["inferencies_llm"],0)
    def test_zero_despesa(self):
        x=exemple();x["base"]["despeses"]=0
        self.assertTrue(all(v=="0.00" for v in simula(x)["resultats"]["a"][1]["assignacio_meur"].values()))
