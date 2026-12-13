import unittest
from decimal import Decimal
from unittest.mock import patch
from sobirania.integrat import simula_integrat,exemple_integrat
from sobirania.demografia import simula_demografia
from sobirania.fiscal import simula_fiscal

class TestIntegrat(unittest.TestCase):
    def test_base_i_residual(self):
        r=simula_integrat(exemple_integrat())
        a,b=(r["resultats"][k][0] for k in ("a","b"))
        self.assertEqual(a,b)
        self.assertEqual(a["serveis"]["costos_serveis_reals_meur"],{"salut":"15300.00","educacio":"6000.00","proteccio_social":"12800.00"})
        self.assertEqual(r["altres_despeses_inicials_meur"],"45900.00")
        self.assertEqual(a["fiscal"]["despesa_primaria_real_meur"],"80000.00")
    def test_identitats(self):
        for fs in simula_integrat(exemple_integrat())["resultats"].values():
            for a,b in zip(fs,fs[1:]):
                c,f,p=b["serveis"],b["fiscal"],a["fiscal"]
                self.assertEqual(sum(map(Decimal,c["costos_serveis_reals_meur"].values()))+Decimal(c["altres_despeses_reals_meur"]),Decimal(f["despesa_primaria_real_meur"]))
                self.assertEqual(Decimal(f["deute_meur"])-Decimal(f["reserves_meur"]),Decimal(p["deute_meur"])-Decimal(p["reserves_meur"])-Decimal(f["saldo_meur"]))
    def test_demografia_igual(self):
        x=exemple_integrat();r=simula_integrat(x);d=simula_demografia(x["demografia"])
        for k in ("a","b"):
            self.assertEqual([f["demografia"] for f in r["resultats"][k]],d["resultats"][k])
    def test_zero_serveis_recupera_fiscal(self):
        x=exemple_integrat();x["serveis"]={"salut_eur_per_grup":dict.fromkeys(("0_14","15_64","65_79","80_mes"),0),"educacio_eur_per_jove":0,"proteccio_eur_per_gran":0}
        r=simula_integrat(x);f=simula_fiscal(x["fiscal"])
        for k in ("a","b"):
            self.assertEqual([v["fiscal"] for v in r["resultats"][k]],f["resultats"][k])
    def test_horitzo(self):
        x=exemple_integrat();x["demografia"]["anys"]=6
        with self.assertRaises(ValueError):simula_integrat(x)
    def test_no_doble_comptabilitat(self):
        x=exemple_integrat();x["fiscal"]["base"]["despesa_primaria"]=100
        with self.assertRaises(ValueError):simula_integrat(x)
    def test_cost_invalid(self):
        for v in (-1,True,float("nan"),100001,"2"):
            x=exemple_integrat();x["serveis"]["educacio_eur_per_jove"]=v
            with self.assertRaises(ValueError):simula_integrat(x)
    def test_reproduccio(self):
        r=simula_integrat(exemple_integrat())
        self.assertEqual(r,simula_integrat(r["peticio_reproduible"]))
    def test_migracio_modifica_serveis(self):
        x=exemple_integrat();x["demografia"]["escenaris"]["a"]["migracio_neta"]["0_14"]=0
        a=simula_integrat(x)["resultats"]["a"][1]
        x["demografia"]["escenaris"]["a"]["migracio_neta"]["0_14"]=10000
        b=simula_integrat(x)["resultats"]["a"][1]
        self.assertEqual(Decimal(b["serveis"]["costos_serveis_reals_meur"]["educacio"])-Decimal(a["serveis"]["costos_serveis_reals_meur"]["educacio"]),Decimal("50"))
        self.assertEqual(a["fiscal"]["pib_real_meur"],b["fiscal"]["pib_real_meur"])
    def test_sense_llm(self):
        with patch("sobirania.generatiu.inferencia",side_effect=AssertionError):
            r=simula_integrat(exemple_integrat())
        self.assertFalse(r["dades_oficials"])
        self.assertEqual(r["inferencies_llm"],0)
