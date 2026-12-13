import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from sobirania import fiscal
from sobirania.registre import digest

class TestVerificaEstudi(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.d=Path(self.tmp.name)
        self.entrada=self.d/"hipotesis.json"
        self.exp=self.d/"expedient.json"
        self.entrada.write_text(json.dumps({"models":[{"id":"fiscal","peticio":fiscal.exemple_fiscal()}],
                                           "preguntes":["acces-edat"]}),encoding="utf-8")
    def cli(self,*args):
        return subprocess.run([sys.executable,"-m","sobirania.verifica_estudi",*map(str,args)],
                              capture_output=True,text=True,timeout=20)
    def crea(self):
        r=self.cli("crea",self.entrada,self.exp)
        self.assertEqual(r.returncode,0,r.stderr)
        return json.loads(self.exp.read_bytes())
    def test_flux(self):
        x=self.crea()
        inf=self.d/"informe.json";res=self.d/"resultats.json"
        r=self.cli("verifica",self.exp,"--informe",inf,"--resultats",res)
        self.assertEqual(r.returncode,0,r.stderr)
        y=json.loads(inf.read_bytes());z=json.loads(res.read_bytes())
        self.assertEqual(y["estat"],"coincident")
        self.assertEqual(y["sha256_expedient"],x["sha256_expedient"])
        self.assertEqual(y,z["informe"])
        self.assertEqual(y["sha256_resultats_recalculats"],digest(z["resultats_recalculats"]))
    def test_discrepancia(self):
        x=self.crea();x["models"][0]["sha256_resultat"]="0"*64
        x["sha256_expedient"]=digest({k:v for k,v in x.items() if k!="sha256_expedient"})
        self.exp.write_text(json.dumps(x),encoding="utf-8")
        r=self.cli("verifica",self.exp)
        self.assertEqual(r.returncode,2,r.stderr)
        self.assertFalse(json.loads(r.stdout)["resultats_reproduits"])
    def test_invalid(self):
        self.crea();self.exp.write_bytes(b'{"x":1,"x":2}')
        r=self.cli("verifica",self.exp)
        self.assertEqual(r.returncode,1)
        self.assertEqual(r.stdout,"")
    def test_no_sobre_escriure(self):
        self.crea();abans=self.exp.read_bytes()
        self.assertEqual(self.cli("crea",self.entrada,self.exp).returncode,1)
        self.assertEqual(self.cli("verifica",self.exp,"--informe",self.exp).returncode,1)
        self.assertEqual(self.exp.read_bytes(),abans)
    def test_mida(self):
        self.exp.write_bytes(b"x"*8193)
        self.assertEqual(self.cli("verifica",self.exp).returncode,1)
    def test_sortides_iguals(self):
        self.crea();p=self.d/"mateix.json"
        self.assertEqual(self.cli("verifica",self.exp,"--informe",p,"--resultats",p).returncode,1)
        self.assertFalse(p.exists())
