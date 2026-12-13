import hashlib
import json
import threading
import unittest
import urllib.request
import urllib.error
from pathlib import Path
from unittest.mock import patch
from http.server import ThreadingHTTPServer
from sobirania.contracte import contracte,RUTES_GET,RUTES_POST
from sobirania.guardian import DOCUMENTALS
from sobirania.server import Handler

class TestContracte(unittest.TestCase):
    def test_cataleg(self):
        x=contracte()
        self.assertEqual(len(RUTES_GET),14)
        self.assertEqual(len(RUTES_POST),14)
        self.assertEqual(len(x["contracte"]["operacions"]),28)
        self.assertEqual(x["sha256_contracte"],hashlib.sha256((Path(__file__).resolve().parents[1]/"sobirania/contracte.json").read_bytes()).hexdigest())
        self.assertEqual(x["limits"]["cos_maxim_bytes"],8192)
        for o in x["contracte"]["operacions"]:
            if o["ruta"] in DOCUMENTALS:
                a,b=DOCUMENTALS[o["ruta"]]
                self.assertEqual(set(o["obligatoris"]),a)
                self.assertEqual(set(o["opcionals"]),b)
    def test_copia_i_perfil(self):
        x=contracte()
        x["contracte"]["operacions"].clear()
        with patch.dict("os.environ",{"SOBIRANIA_GENERATIU":"0","SOBIRANIA_CATALA_ESTRICTE":"1"}):
            y=contracte()
            self.assertEqual(len(y["contracte"]["operacions"]),28)
            self.assertFalse(y["perfil"]["generatiu_configurat"])
            self.assertTrue(y["perfil"]["catala_estricte"])
            self.assertFalse(y["perfil"]["accions_externes"])
    def test_rutes_reals(self):
        s=ThreadingHTTPServer(("127.0.0.1",0),Handler)
        t=threading.Thread(target=s.serve_forever,daemon=True);t.start()
        url="http://127.0.0.1:"+str(s.server_port)
        def get(p):
            with urllib.request.urlopen(url+p,timeout=3) as r:
                self.assertEqual(r.headers.get_content_type(),"application/json")
                return json.load(r)
        try:
            with patch.dict("os.environ",{"SOBIRANIA_GENERATIU":"0","SOBIRANIA_MAGATZEM":"","SOBIRANIA_CATALA_ESTRICTE":"0"}):
                for ruta in RUTES_GET:
                    with self.subTest(ruta=ruta):get(ruta)
                for o in contracte()["contracte"]["operacions"]:
                    if o.get("exemple"):
                        p=get(o["exemple"])
                        self.assertEqual(set(p),set(o["obligatoris"]))
                        req=urllib.request.Request(url+o["ruta"],data=json.dumps(p).encode(),headers={"Content-Type":"application/json"})
                        with urllib.request.urlopen(req,timeout=5) as r:
                            self.assertFalse(json.load(r)["dades_oficials"])
                req=urllib.request.Request(url+"/api/contracte",data=b"{}",headers={"Content-Type":"application/json"})
                with self.assertRaises(urllib.error.HTTPError) as e:urllib.request.urlopen(req,timeout=3)
                self.assertEqual(e.exception.code,404)
        finally:s.shutdown();s.server_close();t.join()
