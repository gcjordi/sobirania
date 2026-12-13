"""Servidor local de demostració. No emmagatzema consultes."""
import argparse, json, threading, socket
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from . import __version__
from .core import MODULS, FONTS, consulta, pressupost
from .generatiu import genera, habilitat
from .corpus import cataleg
from .magatzem import estat_local
from .agents import perfils, orienta
from .coordinador import planifica, coordina
from .laboratori import simula, exemple
from .fiscal import simula_fiscal, exemple_fiscal
from .demografia import simula_demografia, exemple_demografia
from .integrat import simula_integrat, exemple_integrat
from .coneixement import cerca as cerca_revisada, estat as estat_revisat
from .cobertura import guia, respon as respon_guia
from .registre import estat as estat_edicio, IntegritatError
from .expedients import crea as crea_expedient, verifica_expedient
from .guardian import decodifica, mida_cos, valida_contracte, control_llengua, estat_guardian, MAX_COS, Limitador, emmarcat_pilot
WEB = Path(__file__).resolve().parent.parent/'web'

class ServidorAcotat(ThreadingHTTPServer):
    """Límit global de connexions actives; no és un rate limiter per usuari."""
    request_queue_size=32
    daemon_threads=True
    def __init__(self,address,handler,*,max_connexions=16):
        self._places=threading.BoundedSemaphore(max_connexions)
        self.limitador=Limitador()
        super().__init__(address,handler)
    def process_request(self,request,client_address):
        if not self._places.acquire(blocking=False):
            # No llegir una altra petició ni obrir un fil en saturació.
            try:
                request.settimeout(0.2)
                request.sendall(b"HTTP/1.0 503 Service Unavailable\r\nConnection: close\r\nContent-Length: 0\r\nRetry-After: 2\r\n\r\n")
            except OSError:
                pass
            finally:
                self.shutdown_request(request)
            return
        try:
            super().process_request(request,client_address)
        except BaseException:
            self._places.release()
            raise
    def process_request_thread(self,request,client_address):
        try:
            super().process_request_thread(request,client_address)
        finally:
            self._places.release()

class Handler(BaseHTTPRequestHandler):
    protocol_version="HTTP/1.0"
    timeout=10
    def version_string(self): return "SobiranIA"
    def handle_expect_100(self):
        self.reply(417,{"error":"Mecanisme de transport no admès."})
        return False
    def log_message(self,*args): pass
    def reply(self,status,data,mime='application/json; charset=utf-8'):
        if not isinstance(data,bytes): data=json.dumps(data,ensure_ascii=False,allow_nan=False).encode()
        self.send_response(status)
        self.send_header('Content-Type',mime)
        self.send_header('Content-Length',str(len(data)))
        self.send_header('Connection','close')
        self.close_connection=True
        self.send_header('Cache-Control','no-store')
        self.send_header('Permissions-Policy','camera=(), microphone=(), geolocation=()')
        if not emmarcat_pilot(): self.send_header('X-Frame-Options','DENY')
        self.send_header('X-Content-Type-Options','nosniff')
        self.send_header('Referrer-Policy','no-referrer')
        ancestres="https://huggingface.co" if emmarcat_pilot() else "'none'"
        self.send_header('Content-Security-Policy',"default-src 'self'; frame-ancestors "+ancestres+"; base-uri 'none'; form-action 'self'")
        self.end_headers()
        if self.command!='HEAD': self.wfile.write(data)
    def do_HEAD(self):
        self.do_GET()
    def do_GET(self):
        # El visor allotjat pot afegir paràmetres a l'URL. No els interpretem,
        # registrem ni reflectim. Només s'accepten les rutes literals conegudes.
        ruta=self.path.partition('?')[0]
        files={'/':('index.html','text/html'),'/app.js':('app.js','text/javascript'),'/style.css':('style.css','text/css')}
        if ruta in files:
            name,mime=files[ruta]; self.reply(200,(WEB/name).read_bytes(),mime+'; charset=utf-8')
        elif ruta=='/api/guardian/estat': self.reply(200,estat_guardian())
        elif ruta=='/api/estat': self.reply(200,{'versio':__version__,'motor':'lèxic','llm':False,'generatiu_habilitat':habilitat(),'moduls':MODULS,'fonts':len(FONTS)})
        elif ruta=='/api/laboratori/integrat/exemple': self.reply(200,exemple_integrat())
        elif ruta=='/api/laboratori/demografia/exemple': self.reply(200,exemple_demografia())
        elif ruta=='/api/laboratori/fiscal/exemple': self.reply(200,exemple_fiscal())
        elif ruta=='/api/laboratori/exemple': self.reply(200,exemple())
        elif ruta=='/api/agents': self.reply(200,perfils())
        elif ruta=='/api/corpus/estat': self.reply(200,estat_local())
        elif ruta in ('/api/coneixement/guia','/api/coneixement/estat','/api/coneixement/manifest'):
            try:
                motor={'/api/coneixement/guia':guia,'/api/coneixement/estat':estat_revisat,
                       '/api/coneixement/manifest':estat_edicio}[ruta]
                self.reply(200,motor())
            except IntegritatError: self.reply(503,{'error':'El corpus necessita una revisió documental.'})
        elif ruta=='/api/corpus': self.reply(200,{'estat':'catàleg de referències, sense ingestió','recursos':cataleg()})
        elif ruta=='/api/fonts': self.reply(200,[{k:f[k] for k in ('id','modul','titol','url')} for f in FONTS])
        else: self.reply(404,{'error':'Recurs no trobat.'})
    def do_POST(self):
        limitador=getattr(self.server,'limitador',None)
        if limitador is not None and not limitador.admet():
            return self.reply(429,{'error':'Límit global de peticions. Torna-ho a provar més tard.'})
        if self.path not in ('/api/consulta','/api/pressupost','/api/genera','/api/agents/consulta','/api/coordinador/pla','/api/coordinador/consulta','/api/laboratori/simula','/api/laboratori/fiscal/simula','/api/laboratori/demografia/simula','/api/laboratori/integrat/simula','/api/coneixement/cerca','/api/coneixement/guia/respon','/api/expedients/crea','/api/expedients/verifica'): return self.reply(404,{'error':'Recurs no trobat.'})
        if self.headers.get_content_type()!='application/json': return self.reply(415,{'error':'Cal enviar dades en format JSON.'})
        try: size=mida_cos(self.headers)
        except ValueError: return self.reply(400,{'error':'Longitud o transport incorrectes.'})
        if not 0<size<=MAX_COS: return self.reply(413,{'error':'Mida de petició no admesa.'})
        try:
            raw=self.rfile.read(size)
            if len(raw)!=size: raise ValueError('Cos incomplet.')
            data=decodifica(raw)
            valida_contracte(self.path,data)
            control=control_llengua(self.path,data)
            if control is not None: return self.reply(*control)
            if self.path=='/api/consulta': result=consulta(data.get('modul'),data.get('pregunta'))
            elif self.path=='/api/genera': result=genera(data.get('modul'),data.get('pregunta'))
            elif self.path=='/api/agents/consulta': result=orienta(data.get('pregunta'),data.get('agent','auto'))
            elif self.path=='/api/coordinador/pla': result=planifica(data.get('pregunta'),data.get('agents'))
            elif self.path=='/api/coordinador/consulta': result=coordina(data.get('pregunta'),data.get('agents'))
            elif self.path=='/api/laboratori/simula': result=simula(data)
            elif self.path=='/api/laboratori/fiscal/simula': result=simula_fiscal(data)
            elif self.path=='/api/laboratori/demografia/simula': result=simula_demografia(data)
            elif self.path=='/api/laboratori/integrat/simula': result=simula_integrat(data)
            elif self.path=='/api/coneixement/cerca': result=cerca_revisada(data.get('pregunta'),data.get('modul','tots'))
            elif self.path=='/api/coneixement/guia/respon':
                if set(data)!={'id'}: raise ValueError('Cal seleccionar una pregunta de la guia.')
                result=respon_guia(data['id'])
            elif self.path=='/api/expedients/crea': result=crea_expedient(data)
            elif self.path=='/api/expedients/verifica': result=verifica_expedient(data)
            else: result=pressupost(data.get('pib'),data.get('ingressos'),data.get('despeses'))
            self.reply(200,result)
        except IntegritatError: self.reply(503,{'error':'El corpus necessita una revisió documental.'})
        except (TimeoutError,socket.timeout): self.reply(408,{'error':'Temps de lectura superat.'})
        except (ValueError,TypeError,OverflowError,UnicodeError,RecursionError): self.reply(400,{'error':'Consulta o valors no vàlids. Revisa les dades introduïdes.'})
    def send_error(self,code,message=None,explain=None): self.reply(code,{'error':'Petició HTTP no admesa.'})

def main():
    parser=argparse.ArgumentParser(description='Servidor SobiranIA')
    parser.add_argument('--host',default='127.0.0.1'); parser.add_argument('--port',type=int,default=8000)
    args=parser.parse_args(); server=ServidorAcotat((args.host,args.port),Handler)
    print(f'SobiranIA disponible a http://{args.host}:{args.port}',flush=True)
    try: server.serve_forever()
    except KeyboardInterrupt: pass
    finally: server.server_close()
if __name__=='__main__': main()
