import unittest
from unittest.mock import patch
from sobirania.demografia import simula_demografia,exemple_demografia,GRUPS

class TestDemografia(unittest.TestCase):
    def test_base(self):
        r=simula_demografia(exemple_demografia())
        a,b=(r["resultats"][k][0] for k in ("a","b"))
        self.assertEqual(a,b)
        self.assertEqual(a["poblacio_total"],8000000)
        self.assertIsNone(a["nascuts"])
    def test_primer_any(self):
        f=simula_demografia(exemple_demografia())["resultats"]["a"][1]
        self.assertEqual(f["nascuts"],64000)
        self.assertEqual(f["defuncions"],75800)
        self.assertEqual(f["migracio_neta"],45000)
        self.assertEqual(f["poblacio_total"],8033200)
    def test_identitats(self):
        for fs in simula_demografia(exemple_demografia())["resultats"].values():
            for a,b in zip(fs,fs[1:]):
                self.assertEqual(sum(b["grups"].values()),b["poblacio_total"])
                self.assertEqual(b["poblacio_total"]-a["poblacio_total"],b["nascuts"]-b["defuncions"]+b["migracio_neta"])
                self.assertTrue(all(v>=0 for v in b["grups"].values()))
    def test_envelliment_simultani(self):
        x=exemple_demografia();x["base"]={"0_14":150,"15_64":0,"65_79":0,"80_mes":0};x["anys"]=1
        for h in x["escenaris"].values():
            h.update(natalitat_mil=0,mortalitat_mil=dict.fromkeys(GRUPS,0),migracio_neta=dict.fromkeys(GRUPS,0))
        f=simula_demografia(x)["resultats"]["a"][1]
        self.assertEqual(f["grups"],{"0_14":140,"15_64":10,"65_79":0,"80_mes":0})
    def test_ratio_sense_denominador(self):
        x=exemple_demografia();x["base"]={"0_14":0,"15_64":0,"65_79":0,"80_mes":100};x["anys"]=1
        self.assertIsNone(simula_demografia(x)["resultats"]["a"][0]["dependencia_total"])
    def test_extincio(self):
        x=exemple_demografia();x["anys"]=1
        for h in x["escenaris"].values():
            h.update(natalitat_mil=0,mortalitat_mil=dict.fromkeys(GRUPS,1000),migracio_neta=dict.fromkeys(GRUPS,0))
        f=simula_demografia(x)["resultats"]["a"][1]
        self.assertEqual(f["poblacio_total"],0)
        self.assertIsNone(f["percentatge_65_mes"])
    def test_emigracio_impossible(self):
        x=exemple_demografia();x["base"]["80_mes"]=0
        x["escenaris"]["a"]["migracio_neta"]["80_mes"]=-1000000
        with self.assertRaises(ValueError):simula_demografia(x)
    def test_reproduccio(self):
        r=simula_demografia(exemple_demografia())
        self.assertEqual(r,simula_demografia(r["peticio_reproduible"]))
    def test_diferencies(self):
        r=simula_demografia(exemple_demografia())
        a,b=(r["resultats"][k][-1] for k in ("a","b"))
        self.assertEqual(r["diferencia_final_b_menys_a"]["poblacio_total"],b["poblacio_total"]-a["poblacio_total"])
    def test_horitzo(self):
        x=exemple_demografia();x["anys"]=30
        self.assertEqual(len(simula_demografia(x)["resultats"]["a"]),31)
        for v in (0,31,True,2.5):
            x["anys"]=v
            with self.assertRaises(ValueError):simula_demografia(x)
    def test_valors_invalids(self):
        for v in (-1,1001,True,"2",float("nan"),float("inf")):
            x=exemple_demografia();x["escenaris"]["a"]["mortalitat_mil"]["0_14"]=v
            with self.subTest(v=v):
                with self.assertRaises(ValueError):simula_demografia(x)
    def test_camps_extra(self):
        x=exemple_demografia();x["font"]="oficial"
        with self.assertRaises(ValueError):simula_demografia(x)
    def test_sense_llm(self):
        with patch("sobirania.generatiu.inferencia",side_effect=AssertionError):
            r=simula_demografia(exemple_demografia())
        self.assertFalse(r["dades_oficials"])
        self.assertEqual(r["inferencies_llm"],0)
