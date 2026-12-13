import json
import threading
import unittest
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from unittest.mock import patch
from sobirania.client import Client,ErrorClient,MAX_RESPOSTA
from sobirania.contracte import contracte
from sobirania.server import Handler

class TestClient(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.s=ThreadingHTTPServer(("127.0.0.1",0),Handler)
        cls.t=threading.Thread(target=cls.s.serve_forever,daemon=True);cls.t.start()
    @classmethod
    def tearDownClass(cls):
        cls.s.shutdown();cls.s.server_close();cls.t.join()
    def setUp(self):
        p=patch.dict("os.environ",{"SOBIRANIA_CATALA_ESTRICTE":"1","SOBIRANIA_GENERATIU":"0"})
        p.start();self.addCleanup(p.stop)
        self.c=Client(self.s.server_port)
    def test_descoberta_i_guia(self):
        x=self.c.descobreix()
        self.assertEqual(x["contracte"]["versio_contracte"],"1.0")
        r=self.c.executa("POST","/api/coneixement/guia/respon",{"id":"acces-edat"})
        self.assertEqual(r["codi"],"fragment_revisat")
    def test_expedient(self):
        self.c.descobreix()
        p=self.c.executa("GET","/api/laboratori/fiscal/exemple")
        r=self.c.executa("POST","/api/expedients/crea",{"models":[{"id":"fiscal","peticio":p}],"preguntes":["acces-edat"]})
        v=self.c.executa("POST","/api/expedients/verifica",r["expedient"])
        self.assertTrue(v["resultats_reproduits"])
        self.assertEqual(v["documentacio"],"coincident")
    def test_requereix_descoberta(self):
        with self.assertRaises(ErrorClient):self.c.executa("GET","/api/estat")
    def test_operacions_no_admeses(self):
        self.c.descobreix()
        for m,r in (("GET","http://example.invalid"),("GET","/api/estat?x=1"),("POST","/api/genera"),("POST","/api/ingestio"),("GET","/api/../estat")):
            with self.subTest(ruta=r),self.assertRaises(ValueError):self.c.executa(m,r,{})
    def test_camps_i_mida(self):
        self.c.descobreix()
        for d in ({"id":"acces-edat","extra":True},{"id":"a"*9000}):
            with self.assertRaises(ValueError):self.c.executa("POST","/api/coneixement/guia/respon",d)
    def test_perfil_incompatible(self):
        with patch.dict("os.environ",{"SOBIRANIA_GENERATIU":"1"}):
            with self.assertRaises(ErrorClient):self.c.descobreix()
        with self.assertRaises(ErrorClient):self.c.executa("GET","/api/estat")
    def test_abstencio_llengua(self):
        self.c.descobreix()
        with patch("sobirania.guardian.catala",return_value=False):
            with self.assertRaises(ErrorClient) as e:self.c.executa("POST","/api/consulta",{"modul":"dret","pregunta":"Where are the legal regulations?"})
        self.assertEqual(e.exception.estat,422)
        with self.assertRaises(ErrorClient):self.c.executa("GET","/api/estat")
    def test_port(self):
        for p in (0,65536,True,"https://example.invalid"):
            with self.assertRaises(ValueError):Client(p)

class TestResposta(unittest.TestCase):
    def prova(self,status,raw,mime="application/json"):
        class Simulat(BaseHTTPRequestHandler):
            def log_message(self,*a):pass
            def do_GET(self):
                self.send_response(status)
                self.send_header("Content-Type",mime)
                self.send_header("Content-Length",str(len(raw)))
                if status==302:self.send_header("Location","http://example.invalid/")
                self.end_headers()
                try:self.wfile.write(raw)
                except OSError:pass
        s=ThreadingHTTPServer(("127.0.0.1",0),Simulat)
        t=threading.Thread(target=s.serve_forever,daemon=True);t.start()
        try:
            with self.assertRaises(ErrorClient):Client(s.server_port).descobreix()
        finally:s.shutdown();s.server_close();t.join()
    def test_redireccio(self):self.prova(302,b"{}")
    def test_mime(self):self.prova(200,b"{}","text/html")
    def test_duplicats(self):self.prova(200,b'{"a":1,"a":2}')
    def test_mida(self):self.prova(200,b" "* (MAX_RESPOSTA+1))
    def test_contracte_alterat(self):
        with patch.dict("os.environ",{"SOBIRANIA_GENERATIU":"0","SOBIRANIA_CATALA_ESTRICTE":"1"}):
            x=contracte()
        x["contracte"]["versio_contracte"]="2.0"
        self.prova(200,json.dumps(x).encode())
