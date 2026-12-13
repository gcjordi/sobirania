import unittest, threading, json, urllib.request, urllib.error
from http.server import ThreadingHTTPServer
from sobirania.server import Handler
class TestHTTP(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.s=ThreadingHTTPServer(('127.0.0.1',0),Handler)
        cls.url='http://127.0.0.1:'+str(cls.s.server_port)
        cls.t=threading.Thread(target=cls.s.serve_forever,daemon=True);cls.t.start()
    @classmethod
    def tearDownClass(cls): cls.s.shutdown();cls.s.server_close();cls.t.join()
    def get(self,path): return urllib.request.urlopen(self.url+path,timeout=3)
    def post(self,path,data): return urllib.request.urlopen(urllib.request.Request(self.url+path,data=json.dumps(data).encode(),headers={'Content-Type':'application/json'}),timeout=3)
    def test_estat(self):
        with self.get('/api/estat') as r: self.assertFalse(json.load(r)['llm'])
    def test_web(self):
        with self.get('/') as r:
            self.assertIn(b'lang="ca"',r.read());self.assertIn("default-src 'self'",r.headers['Content-Security-Policy'])
    def test_consulta(self):
        with self.post('/api/consulta',{'modul':'dret','pregunta':'normativa'}) as r: self.assertTrue(json.load(r)['fonts'])
    def test_pressupost(self):
        with self.post('/api/pressupost',{'pib':100,'ingressos':20,'despeses':25}) as r: self.assertEqual(json.load(r)['saldo'],-5)
    def test_genera_desactivat(self):
        from unittest.mock import patch
        with patch.dict('os.environ',{'SOBIRANIA_GENERATIU':'0'}):
            with self.post('/api/genera',{'modul':'dret','pregunta':'Consulta sobre normativa catalana'}) as r: self.assertEqual(json.load(r)['tipus'],'abstenció')
    def test_400(self):
        with self.assertRaises(urllib.error.HTTPError) as e: self.post('/api/pressupost',{'pib':0,'ingressos':1,'despeses':2})
        self.assertEqual(e.exception.code,400)
    def test_404(self):
        with self.assertRaises(urllib.error.HTTPError) as e: self.get('/LICENSE')
        self.assertEqual(e.exception.code,404)
    def test_413(self):
        with self.assertRaises(urllib.error.HTTPError) as e: self.post('/api/consulta',{'pregunta':'a'*9000})
        self.assertEqual(e.exception.code,413)

    def test_corpus(self):
        with self.get('/api/corpus') as r:
            data=json.load(r)
            self.assertEqual(len(data['recursos']),11)
            self.assertTrue(all(x['ingestat'] is False for x in data['recursos']))

    def test_corpus_estat(self):
        from unittest.mock import patch
        with patch.dict("os.environ",{"SOBIRANIA_MAGATZEM":""}):
            with self.get('/api/corpus/estat') as r:
                x=json.load(r)
                self.assertEqual(x['estat'],'no_configurat')
                self.assertFalse(x['publicacio'])
                self.assertIsNone(x['darrera'])

    def test_agents(self):
        with self.get('/api/agents') as r:
            x=json.load(r)
            self.assertEqual(len(x),5)
            self.assertTrue(all(not a['accions_externes'] for a in x))
    def test_agent_consulta(self):
        with self.post('/api/agents/consulta',{'pregunta':'On puc consultar la normativa vigent?','agent':'auto'}) as r:
            x=json.load(r)
            self.assertEqual(x['agent'],'dret')
            self.assertTrue(all(f['modul']=='dret' for f in x['referencies']))
    def test_agent_invalid(self):
        with self.assertRaises(urllib.error.HTTPError) as e:
            self.post('/api/agents/consulta',{'pregunta':'Consulta','agent':'administrador'})
        self.assertEqual(e.exception.code,400)

    def test_coordinador_pla(self):
        with self.post('/api/coordinador/pla',{'pregunta':'Normativa i cartografia'}) as r:
            x=json.load(r)
            self.assertEqual(x['resum']['previstos'],2)
            self.assertFalse(x['resultats'])
    def test_coordinador_consulta(self):
        with self.post('/api/coordinador/consulta',{'pregunta':'Normativa i cartografia'}) as r:
            x=json.load(r)
            self.assertEqual(len(x['resultats']),2)
            self.assertFalse(x['accions_externes'])
    def test_coordinador_invalid(self):
        with self.assertRaises(urllib.error.HTTPError) as e:
            self.post('/api/coordinador/consulta',{'pregunta':'Normativa','agents':['root']})
        self.assertEqual(e.exception.code,400)

    def test_laboratori_exemple_i_simulacio(self):
        with self.get('/api/laboratori/exemple') as r: x=json.load(r)
        with self.post('/api/laboratori/simula',x) as r:
            y=json.load(r)
            self.assertEqual(len(y['resultats']['a']),6)
            self.assertFalse(y['dades_oficials'])
    def test_laboratori_invalid(self):
        with self.assertRaises(urllib.error.HTTPError) as e:
            self.post('/api/laboratori/simula',{'anys':100})
        self.assertEqual(e.exception.code,400)

    def test_fiscal_api(self):
        with self.get('/api/laboratori/fiscal/exemple') as r: x=json.load(r)
        with self.post('/api/laboratori/fiscal/simula',x) as r:
            y=json.load(r)
            self.assertEqual(len(y['resultats']['a']),6)
            self.assertEqual(len(y['sensibilitat']['a']),10)
            self.assertFalse(y['dades_oficials'])
    def test_fiscal_invalid(self):
        with self.assertRaises(urllib.error.HTTPError) as e:
            self.post('/api/laboratori/fiscal/simula',{'anys':16})
        self.assertEqual(e.exception.code,400)

    def test_demografia_api(self):
        with self.get('/api/laboratori/demografia/exemple') as r: x=json.load(r)
        with self.post('/api/laboratori/demografia/simula',x) as r:
            y=json.load(r)
            self.assertEqual(len(y['resultats']['a']),11)
            self.assertFalse(y['dades_oficials'])
    def test_demografia_invalid(self):
        with self.assertRaises(urllib.error.HTTPError) as e:
            self.post('/api/laboratori/demografia/simula',{'anys':31})
        self.assertEqual(e.exception.code,400)

    def test_integrat_api(self):
        with self.get('/api/laboratori/integrat/exemple') as r: x=json.load(r)
        with self.post('/api/laboratori/integrat/simula',x) as r:
            y=json.load(r)
            self.assertEqual(len(y['resultats']['a']),6)
            self.assertFalse(y['dades_oficials'])
    def test_integrat_invalid(self):
        with self.assertRaises(urllib.error.HTTPError) as e:
            self.post('/api/laboratori/integrat/simula',{'anys':16})
        self.assertEqual(e.exception.code,400)

    def test_guardian_estat(self):
        with self.get('/api/guardian/estat') as r:
            self.assertEqual(json.load(r)['cos_maxim_bytes'],8192)
    def test_guardian_duplicats(self):
        q=urllib.request.Request(self.url+'/api/consulta',data=b'{"modul":"dret","modul":"govern","pregunta":"normativa"}',headers={'Content-Type':'application/json'})
        with self.assertRaises(urllib.error.HTTPError) as e:urllib.request.urlopen(q,timeout=3)
        self.assertEqual(e.exception.code,400)
    def test_guardian_llengua_abstencio(self):
        from unittest.mock import patch
        with patch.dict('os.environ',{'SOBIRANIA_CATALA_ESTRICTE':'1'}),patch('sobirania.guardian.catala',return_value=False),patch('sobirania.server.consulta',side_effect=AssertionError):
            with self.assertRaises(urllib.error.HTTPError) as e:
                self.post('/api/consulta',{'modul':'dret','pregunta':'Consulta no admesa'})
            self.assertEqual(e.exception.code,422)

    def test_visor_amb_parametres(self):
        for path in ('/?__theme=dark','/?__theme=light&embed=true','/?__theme=dark&__sign=valor-fictici'):
            with self.subTest(path=path),self.get(path) as r:
                self.assertEqual(r.headers.get_content_type(),'text/html')
                html=r.read()
                self.assertIn(b'lang="ca"',html)
                self.assertNotIn(b'valor-fictici',html)
    def test_recursos_amb_parametres(self):
        for path,mime in (('/app.js?v=1','text/javascript'),('/style.css?v=1','text/css'),('/api/estat?prova=1','application/json')):
            with self.subTest(path=path),self.get(path) as r:
                self.assertEqual(r.headers.get_content_type(),mime)
    def test_parametres_no_amplien_rutes(self):
        for path in ('/LICENSE?embed=true','/sobirania/server.py?x=1','/%2e%2e/LICENSE?x=1','/desconegut?x=/'):
            with self.subTest(path=path),self.assertRaises(urllib.error.HTTPError) as e:
                self.get(path)
            self.assertEqual(e.exception.code,404)
    def test_head(self):
        req=urllib.request.Request(self.url+'/?__theme=dark',method='HEAD')
        with urllib.request.urlopen(req,timeout=3) as r:
            self.assertEqual(r.status,200)
            self.assertEqual(r.headers.get_content_type(),'text/html')
            self.assertGreater(int(r.headers['Content-Length']),0)
            self.assertEqual(r.read(),b'')

    def test_coneixement(self):
        with self.get('/api/coneixement/estat') as r: self.assertEqual(json.load(r)['fitxes_revisades'],16)
        with self.post('/api/coneixement/cerca',{'pregunta':'Com puc exercir el dret d’accés a informació pública?','modul':'govern'}) as r:
            x=json.load(r)
            self.assertTrue(x['fitxes'])
            self.assertEqual(x['inferencies_llm'],0)
    def test_coneixement_llengua(self):
        from unittest.mock import patch
        with patch.dict('os.environ',{'SOBIRANIA_CATALA_ESTRICTE':'1'}),patch('sobirania.guardian.catala',return_value=False):
            with self.assertRaises(urllib.error.HTTPError) as e:
                self.post('/api/coneixement/cerca',{'pregunta':'Where can I find public information?'})
            self.assertEqual(e.exception.code,422)

    def test_guia_cobertura(self):
        with self.get('/api/coneixement/guia') as r:
            x=json.load(r);self.assertEqual(len(x['preguntes']),19)
        with self.post('/api/coneixement/guia/respon',{'id':'acces-edat'}) as r:
            x=json.load(r);self.assertEqual(x['codi'],'fragment_revisat')
            self.assertIn('setze anys',x['resposta'])
        with self.post('/api/coneixement/guia/respon',{'id':'termini-resposta'}) as r:
            x=json.load(r);self.assertEqual(x['codi'],'sense_cobertura');self.assertIsNone(x['resposta'])
    def test_guia_no_text_lliure(self):
        with self.assertRaises(urllib.error.HTTPError) as e:
            self.post('/api/coneixement/guia/respon',{'id':'acces-edat','pregunta':'Consulta diferent'})
        self.assertEqual(e.exception.code,400)

    def test_manifest_corpus(self):
        with self.get('/api/coneixement/manifest') as r:
            x=json.load(r)
            self.assertEqual(x['integritat'],'verificada')
            self.assertEqual(x['edicio'],2)
            self.assertEqual((x['fitxes'],x['preguntes']),(16,19))
    def test_manifest_error_tancat(self):
        from unittest.mock import patch
        from sobirania.registre import IntegritatError
        with patch('sobirania.server.estat_edicio',side_effect=IntegritatError):
            with self.assertRaises(urllib.error.HTTPError) as e:self.get('/api/coneixement/manifest')
            self.assertEqual(e.exception.code,503)
        with patch('sobirania.server.respon_guia',side_effect=IntegritatError):
            with self.assertRaises(urllib.error.HTTPError) as e:self.post('/api/coneixement/guia/respon',{'id':'acces-edat'})
            self.assertEqual(e.exception.code,503)

    def test_agent_corpus_revisat(self):
        with self.post('/api/agents/consulta',{'agent':'govern','pregunta':'Com puc exercir el dret d’accés a informació pública?'}) as r:
            x=json.load(r)
            self.assertTrue(x['evidencies']['fitxes'])
            self.assertEqual(x['evidencies']['edicio'],2)
            self.assertTrue(all(f['modul']=='govern' for f in x['evidencies']['fitxes']))

    def test_expedient_reproduible(self):
        from sobirania.fiscal import exemple_fiscal
        with self.post('/api/expedients/crea',{'models':[{'id':'fiscal','peticio':exemple_fiscal()}],'preguntes':['acces-edat']}) as r:
            x=json.load(r)
        with self.post('/api/expedients/verifica',x['expedient']) as r:
            v=json.load(r)
            self.assertTrue(v['resultats_reproduits'])
            self.assertEqual(v['documentacio'],'coincident')
        x['expedient']['sha256_expedient']='0'*64
        with self.assertRaises(urllib.error.HTTPError) as e:
            self.post('/api/expedients/verifica',x['expedient'])
        self.assertEqual(e.exception.code,400)

    def test_capcaleres_visor_dos_entorns(self):
        from unittest.mock import patch
        for space in ("gcjordi/SobiranIA-PILOT","gcjordi/SobiranIA"):
            with self.subTest(space=space),patch.dict("os.environ",{"SPACE_ID":space}):
                with self.get('/?__theme=dark') as r:
                    self.assertIsNone(r.headers.get("X-Frame-Options"))
                    self.assertEqual(r.headers["Content-Security-Policy"],"default-src 'self'; frame-ancestors https://huggingface.co; base-uri 'none'; form-action 'self'")
                    self.assertEqual(r.headers["X-Content-Type-Options"],"nosniff")
                    self.assertEqual(r.headers["Cache-Control"],"no-store")
                    self.assertEqual(r.headers["Referrer-Policy"],"no-referrer")
                    self.assertIn(b'lang="ca"',r.read())
    def test_capcaleres_visor_no_autoritzat(self):
        from unittest.mock import patch
        for space in (None,"altre/SobiranIA","gcjordi/SobiranIA-malicios"):
            with self.subTest(space=space),patch.dict("os.environ",{} if space is None else {"SPACE_ID":space},clear=True):
                req=urllib.request.Request(self.url+'/?SPACE_ID=gcjordi/SobiranIA',headers={"Host":"huggingface.co","Referer":"https://huggingface.co/","Origin":"https://huggingface.co","SPACE_ID":"gcjordi/SobiranIA"})
                with urllib.request.urlopen(req,timeout=3) as r:
                    self.assertEqual(r.headers["X-Frame-Options"],"DENY")
                    self.assertEqual(r.headers["Content-Security-Policy"],"default-src 'self'; frame-ancestors 'none'; base-uri 'none'; form-action 'self'")
