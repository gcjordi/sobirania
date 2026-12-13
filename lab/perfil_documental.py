"""Prova de defensa en profunditat, no sandbox ni canvi del servidor operatiu."""
import json
import os
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path
from lab import acceptacio_pilot as acceptacio

EVENTS={"subprocess.Popen","os.system","os.exec","os.posix_spawn","os.fork",
        "os.forkpty","sqlite3.connect","socket.connect","socket.getaddrinfo"}
MODULS={"sqlite3","_sqlite3","tarfile"}
BIBLIOTEQUES=("libsqlite3","_sqlite3","libacl","libmount","libblkid","libsmartcols",
              "libuuid","libncurses","libtinfo","libsystemd","libudev")
def control(event,args):
    return event in EVENTS or (event=="import" and args and args[0].split(".")[0] in MODULS)

def servidor(log):
    assert os.environ.get("SOBIRANIA_GENERATIU")=="0"
    assert not os.environ.get("SOBIRANIA_MAGATZEM")
    with open(log,"a",encoding="utf-8",buffering=1) as h:
        lock=threading.Lock()
        def audita(event,args):
            if control(event,args):
                with lock:h.write(event+"\n")
                raise PermissionError("Operació exclosa del perfil documental de prova.")
        sys.addaudithook(audita)
        from sobirania import server
        assert not MODULS.intersection(sys.modules)
        s=server.ServidorAcotat(("127.0.0.1",7860),server.Handler)
        print("PREPARAT",flush=True)
        try:s.serve_forever()
        finally:s.server_close()

def prova_sonda():
    # Confirmació positiva dels controls amb esdeveniments explícits, sense executar accions.
    denegats=[]
    def hook(event,args):
        if control(event,args):
            denegats.append(event)
            raise PermissionError("Sonda.")
    sys.addaudithook(hook)
    for event,args in [(e,()) for e in sorted(EVENTS)]+[("import",("sqlite3",)),("import",("tarfile",))]:
        try:sys.audit(event,*args)
        except PermissionError:pass
        else:raise AssertionError(event)
    assert len(denegats)==len(EVENTS)+2
    print(json.dumps({"sondes_denegades":len(denegats)}))

def main():
    assert os.getuid()!=0 and os.statvfs("/").f_flag & os.ST_RDONLY
    assert sorted(p.name for p in Path("/sys/class/net").iterdir())==["lo"]
    probe=subprocess.run([sys.executable,"-m","lab.perfil_documental","sonda"],
                         capture_output=True,text=True,check=True,timeout=10)
    with tempfile.TemporaryDirectory() as t:
        d=Path(t);log=d/"denegats.txt";log.touch()
        p=subprocess.Popen([sys.executable,"-m","lab.perfil_documental","servidor",str(log)],
                           stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
        mostres=0;observades=set();errors=[]
        atura=threading.Event()
        def mostreja():
            nonlocal mostres
            while not atura.is_set():
                try:
                    raw=Path(f"/proc/{p.pid}/maps").read_text()
                    mostres+=1
                    for l in raw.splitlines():
                        parts=l.split(maxsplit=5)
                        if len(parts)==6 and parts[5].startswith("/"):
                            nom=Path(parts[5]).name
                            if any(nom.startswith(b) for b in BIBLIOTEQUES):observades.add(nom)
                except OSError as e:errors.append(type(e).__name__);return
                atura.wait(.05)
        fil=None
        try:
            # La disponibilitat es comprova per HTTP, no es bloqueja llegint stdout.
            acceptacio.PORT=7860
            for _ in range(50):
                if p.poll() is not None:raise RuntimeError("Servidor no iniciat.")
                try:
                    if acceptacio.peticio("GET","/api/estat")[0]==200:break
                except OSError:pass
                time.sleep(.1)
            else:raise RuntimeError("Servidor no disponible.")
            fil=threading.Thread(target=mostreja);fil.start()
            os.chdir(d)
            resultat=acceptacio.main()
            assert resultat==0
        finally:
            atura.set()
            if fil is not None:fil.join()
            p.terminate()
            try:sortida,_=p.communicate(timeout=10)
            except subprocess.TimeoutExpired:p.kill();sortida,_=p.communicate()
        denegats=log.read_text().splitlines()
        assert not denegats,denegats
        assert mostres>0 and not errors
        print(json.dumps({"sonda":json.loads(probe.stdout),"grups_guardian":len(acceptacio.RESULTATS),
                          "denegacions_durant_bateria":len(denegats),"mostres_maps":mostres,
                          "biblioteques_objectiu_observades":sorted(observades),
                          "avis":"Observació periòdica i audit hooks Python en un procés de prova. No intercepten tot codi natiu ni garanteixen inabastabilitat. No és una mitigació desplegada."},ensure_ascii=False),flush=True)
    return 0
if __name__=="__main__":
    if len(sys.argv)>1 and sys.argv[1]=="servidor":servidor(sys.argv[2])
    elif len(sys.argv)>1 and sys.argv[1]=="sonda":prova_sonda()
    else:raise SystemExit(main())
