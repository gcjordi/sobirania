import tempfile
import unittest
from copy import deepcopy
from pathlib import Path
from sobirania import identitat as i,intercanvi,registre

class TestIdentitat(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp=tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.tmp.cleanup)
        cls.a=Path(cls.tmp.name)/"a";cls.b=Path(cls.tmp.name)/"b"
        cls.id_a=i.genera(cls.a);i.genera(cls.b)
        cls.pub=(cls.a/"publica.der").read_bytes()
        cls.x=intercanvi.crea()
        cls.s=i.signa(cls.x,cls.a/"privada.pem")
    def test_signatura_real(self):
        r=i.verifica(self.x,self.s,self.pub)
        self.assertTrue(r["signatura_valida"])
        self.assertEqual(r["id_clau"],self.id_a)
        for k in ("clau_confiada_per_operador","identitat_institucional_acreditada","importat","publicat"):
            self.assertFalse(r[k])
    def test_clau_aliena(self):
        with self.assertRaises(ValueError):i.verifica(self.x,self.s,(self.b/"publica.der").read_bytes())
    def test_signatura_alterada(self):
        s=dict(self.s,signatura="00"*64)
        with self.assertRaises(ValueError):i.verifica(self.x,s,self.pub)
    def test_paquet_recalculat(self):
        x=deepcopy(self.x);x["manifest"]["edicio"]+=1
        x["sha256_paquet"]=registre.digest({k:v for k,v in x.items() if k!="sha256_paquet"})
        with self.assertRaises(ValueError):i.verifica(x,self.s,self.pub)
    def test_metadades(self):
        for s in (dict(self.s,algorisme="RSA"),dict(self.s,confiada=True)):
            with self.assertRaises(ValueError):i.verifica(self.x,s,self.pub)
    def test_permisos(self):
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)/"k.pem";p.write_bytes((self.a/"privada.pem").read_bytes());p.chmod(0o644)
            with self.assertRaises(ValueError):i.signa(self.x,p)
    def test_no_sobreescriu(self):
        with self.assertRaises(FileExistsError):i.genera(self.a)
        self.assertEqual(i.id_clau((self.a/"publica.der").read_bytes()),self.id_a)
    def test_clau_malformada(self):
        with self.assertRaises(ValueError):i.verifica(self.x,self.s,b"x"*44)
