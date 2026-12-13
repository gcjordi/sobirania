import unittest
from datetime import datetime,timezone,timedelta
from sobirania import ingestio as i,revisio as r
from sobirania.registre import estat

ID="BOE-A-2015-470"
ARA=datetime(2026,12,15,12,tzinfo=timezone.utc)
def xml(data="20261214T100000Z",derogacio="N",estat="finalizado"):
    return f"<response><status><code>200</code></status><data><metadatos><identificador>{ID}</identificador><fecha_actualizacion>{data}</fecha_actualizacion><estado_consolidacion>{estat}</estado_consolidacion><estatus_derogacion>{derogacio}</estatus_derogacion><estatus_anulacion>N</estatus_anulacion><vigencia_agotada>N</vigencia_agotada></metadatos></data></response>".encode()

class TestRevisio(unittest.TestCase):
    def setUp(self):
        self.c=i.obre(":memory:")
        self.addCleanup(self.c.close)
    def govern(self,x):
        return [f for f in x["fitxes"] if f["norma"]=="19/2014"]
    def test_sense_captura(self):
        x=r.informe(ara=ARA)
        self.assertEqual(x["captures_verificades"],0)
        self.assertEqual(x["recompte"],{"alta":0,"mitjana":12,"ordinaria":0})
        self.assertEqual(sum(len(f["preguntes_afectades"]) for f in x["fitxes"]),15)
        self.assertTrue(all(f["motius"]==["sense_captura_verificada"] and f["captura"] is None for f in x["fitxes"]))
    def test_actualitzacio(self):
        i.incorpora(self.c,ID,xml(),ARA)
        x=r.informe(self.c,ara=ARA)
        self.assertEqual(x["recompte"]["alta"],6)
        self.assertTrue(all("actualitzacio_posterior_a_revisio" in f["motius"] for f in self.govern(x)))
    def test_senyals(self):
        i.incorpora(self.c,ID,xml("20261212T100000Z","S","desactualizado"),ARA)
        self.assertTrue(all({"senyal_juridic_font","consolidacio_desactualitzada"}<=set(f["motius"]) for f in self.govern(r.informe(self.c,ara=ARA))))
    def test_mateix_dia(self):
        i.incorpora(self.c,ID,xml("20261213T100000Z"),ARA)
        self.assertTrue(all("ordre_intradia_no_acreditable" in f["motius"] for f in self.govern(r.informe(self.c,ara=ARA))))
    def test_antiga(self):
        i.incorpora(self.c,ID,xml("20261212T100000Z"),ARA-timedelta(days=1))
        self.assertTrue(all("captura_antiga" in f["motius"] for f in self.govern(r.informe(self.c,ara=ARA))))
    def test_ambiguitat(self):
        i.incorpora(self.c,ID,xml(),ARA)
        i.incorpora(self.c,ID,xml(derogacio="S"),ARA)
        self.assertTrue(all(f["prioritat"]=="alta" and f["captura"] is None for f in self.govern(r.informe(self.c,ara=ARA))))
    def test_retroces(self):
        i.incorpora(self.c,ID,xml("20261214T100000Z"),ARA-timedelta(hours=12))
        i.incorpora(self.c,ID,xml("20261212T100000Z"),ARA)
        self.assertTrue(all("data_font_retrocedeix" in f["motius"] for f in self.govern(r.informe(self.c,ara=ARA))))
    def test_futur(self):
        i.incorpora(self.c,ID,xml(),ARA+timedelta(days=1))
        with self.assertRaises(ValueError):r.informe(self.c,ara=ARA)
    def test_data_font_futura(self):
        i.incorpora(self.c,ID,xml("20261216T100000Z"),ARA)
        with self.assertRaises(ValueError):r.informe(self.c,ara=ARA)
    def test_integritat(self):
        i.incorpora(self.c,ID,xml(),ARA)
        self.c.execute("UPDATE captures SET original=?",(b"alterat",))
        with self.assertRaises(ValueError):r.informe(self.c,ara=ARA)
    def test_no_modificacions(self):
        abans=estat()
        i.incorpora(self.c,ID,xml(),ARA)
        before=self.c.total_changes
        x=r.informe(self.c,ara=ARA)
        self.assertEqual(self.c.total_changes,before)
        self.assertEqual(estat(),abans)
        self.assertFalse(x["publicacio"])
        self.assertTrue(all(not f["publicada_nova_versio"] for f in x["fitxes"]))
