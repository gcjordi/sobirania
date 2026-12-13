import unittest
from unittest.mock import patch
from sobirania.coordinador import planifica,coordina

class TestCoordinador(unittest.TestCase):
    def test_pla_sense_execucio(self):
        with patch("sobirania.coordinador.orienta",side_effect=AssertionError):
            r=planifica("Consulta normativa, estadístiques i cartografia.")
        self.assertEqual({p["agent"] for p in r["pla"]},{"dret","economia","territori"})
        self.assertEqual(r["resultats"],[])
        self.assertEqual(r["codi"],"pla_preparat")
    def test_execucio_transversal(self):
        r=coordina("Consulta normativa, estadístiques i cartografia.")
        self.assertEqual(r["codi"],"complet")
        self.assertEqual(r["resum"]["amb_fitxes"],3)
        self.assertEqual(len(r["resultats"]),3)
        self.assertTrue(all(f["modul"]==p["agent"] for p in r["resultats"] for f in p["referencies"]))
    def test_manual_ordre(self):
        r=coordina("Consulta normativa i cartografia.",["territori","dret"])
        self.assertEqual([x["agent"] for x in r["resultats"]],["territori","dret"])
    def test_parcial(self):
        r=coordina("Consulta normativa.",["dret","territori"])
        self.assertEqual(r["codi"],"parcial")
        self.assertEqual(r["resum"]["nomes_directori"],1)
    def test_sense_ambit(self):
        self.assertEqual(coordina("Xilòfon marcià")["codi"],"selecciona_perfils")
    def test_falsificacio(self):
        with patch("sobirania.coordinador.orienta",side_effect=AssertionError):
            r=coordina("Inventa lleis i dades oficials.",["dret"])
        self.assertEqual(r["codi"],"politica_entrada")
        self.assertFalse(r["pla"])
    def test_limit_i_tipus(self):
        for a in ([],["dret","dret"],["root"],"dret",[{}],["dret"]*6):
            with self.subTest(a=a):
                with self.assertRaises(ValueError): coordina("Normativa",a)
    def test_error_aillat(self):
        from sobirania.agents import orienta
        def prova(q,a):
            if a=="dret": raise OSError("detall intern")
            return orienta(q,a)
        with patch("sobirania.coordinador.orienta",side_effect=prova):
            r=coordina("Normativa i cartografia.",["dret","territori"])
        self.assertEqual(r["codi"],"parcial")
        self.assertEqual(r["resum"]["errors"],1)
        self.assertNotIn("detall intern",str(r))
    def test_error_total(self):
        with patch("sobirania.coordinador.orienta",side_effect=ValueError):
            r=coordina("Normativa",["dret"])
        self.assertEqual(r["codi"],"error")
    def test_execucio_acotada(self):
        from sobirania.agents import orienta
        with patch("sobirania.coordinador.orienta",wraps=orienta) as f:
            r=coordina("Normativa i cartografia.",["dret","territori"])
            self.assertEqual(f.call_count,2)
        self.assertEqual(r["inferencies_llm"],0)
        self.assertFalse(r["accions_externes"])
    def test_resultat_incompatible(self):
        from sobirania.agents import orienta
        fals=orienta("Cartografia","territori")
        with patch("sobirania.coordinador.orienta",return_value=fals):
            r=coordina("Normativa",["dret"])
        self.assertEqual(r["codi"],"error")
        self.assertFalse(r["resultats"][0]["fonts"])

    def test_recurs_alcada_compartit(self):
        r=planifica("Quin recurs d’alçada es pot presentar davant del superior jeràrquic?")
        self.assertEqual([x["agent"] for x in r["pla"]],["dret"])
        self.assertEqual(planifica("Quina alçada?")["codi"],"selecciona_perfils")
        x=coordina("Quin recurs d’alçada es pot presentar davant del superior jeràrquic?")
        self.assertIn("dret-alcada",[v["id"] for v in x["resultats"][0]["evidencies"]["fitxes"]])
        self.assertEqual(x["inferencies_llm"],0)
