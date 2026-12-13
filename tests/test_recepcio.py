import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from copy import deepcopy
from pathlib import Path
from sobirania import recepcio as r,confianca as c,identitat as i,intercanvi,registre

class TestRecepcio(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        t=tempfile.TemporaryDirectory();cls.addClassCleanup(t.cleanup)
        cls.a=Path(t.name)/"a";cls.id=i.genera(cls.a)
        cls.pub=(cls.a/"publica.der").read_bytes()
        cls.x=intercanvi.crea()
        cls.s=i.signa(cls.x,cls.a/"privada.pem")
    def setUp(self):
        t=tempfile.TemporaryDirectory();self.addCleanup(t.cleanup)
        self.d=Path(t.name)/"r";c.inicia(self.d);c.autoritza(self.d,self.pub,self.id)
    def crea(self,delta=0,conflicte=False,versio=None):
        x=deepcopy(self.x)
        if conflicte:
            f=x["fitxes"][0];f["titol"]+=" — revisió sintètica"
            for p in x["preguntes"]:
                if p["fitxa"]==f["id"]:p["sha256"]=registre.digest(f)
        x["manifest"]=registre.construeix(x["fitxes"],x["preguntes"],x["manifest"]["edicio"]+delta)
        if versio:x["versio_declarada"]=versio
        x["sha256_paquet"]=registre.digest({k:v for k,v in x.items() if k!="sha256_paquet"})
        return x,i.signa(x,self.a/"privada.pem")
    def registra(self,x=None,s=None):
        x=self.x if x is None else x;s=self.s if s is None else s
        return r.recepcio(self.d,x,s,confirma=x["sha256_paquet"])
    def test_inspeccio_no_persisteix(self):
        a=r.recepcio(self.d,self.x,self.s)
        self.assertEqual(a["estat_recepcio"],"primera_observacio")
        self.assertFalse(a["observacio_registrada"])
        self.assertFalse((self.d/(self.id+r.SUFIX)).exists())
    def test_repeticio(self):
        self.assertTrue(self.registra()["observacio_registrada"])
        a=self.registra()
        self.assertEqual(a["estat_recepcio"],"repeticio")
        self.assertFalse(a["observacio_registrada"])
    def test_reembalatge(self):
        self.registra();x,s=self.crea(versio="0.9.9-dev.9")
        self.assertEqual(self.registra(x,s)["estat_recepcio"],"repeticio")
    def test_conflicte(self):
        self.registra();x,s=self.crea(conflicte=True)
        a=self.registra(x,s)
        self.assertEqual(a["estat_recepcio"],"conflicte")
        self.assertFalse(a["elegible_registre"])
    def test_superior_i_regressio(self):
        self.registra();x,s=self.crea(delta=1)
        self.assertTrue(self.registra(x,s)["observacio_registrada"])
        a=self.registra()
        self.assertEqual(a["estat_recepcio"],"regressio")
        self.assertFalse(a["observacio_registrada"])
        self.assertEqual(a["edicio_anterior"],x["manifest"]["edicio"])
    def test_confirmacio_erronia(self):
        with self.assertRaises(ValueError):r.recepcio(self.d,self.x,self.s,confirma="0"*64)
        self.assertFalse((self.d/(self.id+r.SUFIX)).exists())
    def test_signatura_falsa(self):
        with self.assertRaises(ValueError):self.registra(self.x,dict(self.s,signatura="00"*64))
        self.assertFalse((self.d/(self.id+r.SUFIX)).exists())
    def test_revocada(self):
        self.registra();c.revoca(self.d,self.id)
        with self.assertRaises(c.ErrorConfianca):self.registra()
    def test_estat_malmes(self):
        self.registra();p=self.d/(self.id+r.SUFIX);p.write_text("{}")
        with self.assertRaises(ValueError):self.registra()
    def test_concurrencia(self):
        with ThreadPoolExecutor(max_workers=2) as e:
            a=list(e.map(lambda _:self.registra(),range(2)))
        self.assertEqual(sum(x["observacio_registrada"] for x in a),1)
        self.assertEqual({x["estat_recepcio"] for x in a},{"primera_observacio","repeticio"})
    def test_no_importa(self):
        abans=registre.estat()
        x,s=self.crea(delta=1,conflicte=True)
        a=self.registra(x,s)
        self.assertFalse(a["importat"]);self.assertFalse(a["publicat"])
        self.assertTrue(a["revisio_editorial_requerida"])
        self.assertEqual(registre.estat(),abans)
