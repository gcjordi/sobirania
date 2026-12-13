import tempfile
import unittest
from pathlib import Path
from sobirania import confianca as c,identitat as i,intercanvi

class TestConfianca(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp=tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.tmp.cleanup)
        cls.a=Path(cls.tmp.name)/"a";cls.id=i.genera(cls.a)
        cls.pub=(cls.a/"publica.der").read_bytes()
        cls.x=intercanvi.crea()
        cls.s=i.signa(cls.x,cls.a/"privada.pem")
    def setUp(self):
        t=tempfile.TemporaryDirectory();self.addCleanup(t.cleanup)
        self.r=Path(t.name)/"registre";c.inicia(self.r)
    def autoritza(self):
        return c.autoritza(self.r,self.pub,self.id)
    def test_desconeguda(self):
        self.assertEqual(c.consulta(self.r,self.id)["estat"],"desconeguda")
        with self.assertRaises(c.ErrorConfianca):c.verifica(self.r,self.x,self.s)
    def test_confirmacio(self):
        with self.assertRaises(c.ErrorConfianca):c.autoritza(self.r,self.pub,"0"*64)
        self.assertEqual(c.consulta(self.r,self.id)["estat"],"desconeguda")
    def test_autoritzada(self):
        self.autoritza()
        r=c.verifica(self.r,self.x,self.s)
        self.assertTrue(r["signatura_valida"])
        self.assertTrue(r["clau_confiada_per_operador"])
        self.assertTrue(r["revisio_editorial_requerida"])
        for k in ("importat","publicat","identitat_institucional_acreditada"):
            self.assertFalse(r[k])
    def test_revocada(self):
        self.autoritza();c.revoca(self.r,self.id)
        self.assertEqual(c.consulta(self.r,self.id)["estat"],"revocada")
        with self.assertRaises(c.ErrorConfianca):c.verifica(self.r,self.x,self.s)
        with self.assertRaises(c.ErrorConfianca):self.autoritza()
    def test_duplicada(self):
        self.autoritza()
        with self.assertRaises(c.ErrorConfianca):self.autoritza()
    def test_signatura_falsa(self):
        self.autoritza()
        with self.assertRaises(ValueError):c.verifica(self.r,self.x,dict(self.s,signatura="00"*64))
    def test_registre_malmes(self):
        self.autoritza()
        (self.r/(self.id+".der")).write_bytes(b"x"*44)
        with self.assertRaises(ValueError):c.verifica(self.r,self.x,self.s)
    def test_revocacio_malmesa(self):
        self.autoritza();c.revoca(self.r,self.id)
        (self.r/(self.id+".revocada")).write_bytes(b"x")
        with self.assertRaises(c.ErrorConfianca):c.verifica(self.r,self.x,self.s)
    def test_permisos(self):
        self.r.chmod(0o755)
        with self.assertRaises(c.ErrorConfianca):self.autoritza()
    def test_symlink(self):
        (self.r/(self.id+".der")).symlink_to(self.a/"publica.der")
        with self.assertRaises(OSError):c.verifica(self.r,self.x,self.s)
    def test_id_no_ruta(self):
        with self.assertRaises(c.ErrorConfianca):c.consulta(self.r,"../altra")
