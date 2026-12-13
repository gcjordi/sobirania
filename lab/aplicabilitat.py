"""Inventari defensiu dels components citats als avisos, no prova d'explotació."""
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path
from sobirania import server

PAQUETS=("util-linux","mount","libacl1","ncurses-bin","libsqlite3-0","libsystemd0","libudev1","perl-base")
NOMS={"mount","umount","nsenter","infocmp","systemd-homed","homectl","perl","Tar.pm"}
def ordre(args):
    p=subprocess.run(args,capture_output=True,text=True,timeout=15)
    return p.returncode,p.stdout

def main():
    assert os.getuid()!=0
    assert os.statvfs("/").f_flag & os.ST_RDONLY
    assert sorted(p.name for p in Path("/sys/class/net").iterdir())==["lo"]
    imports={m:m in sys.modules for m in ("sqlite3","_sqlite3","subprocess","tarfile")}
    files={}
    for p in PAQUETS:
        c,out=ordre(["dpkg-query","-L",p])
        files[p]={"inventari_disponible":c==0,
                  "fitxers_especifics":[x for x in out.splitlines() if x.startswith("/") and Path(x).name in NOMS and Path(x).is_file()]}
    # Sonda separada, no importa SQLite al procés que ha importat el servidor.
    c,out=ordre([sys.executable,"-c","import sqlite3,json; c=sqlite3.connect(':memory:'); print(json.dumps({'versio':sqlite3.sqlite_version,'opcions':[r[0] for r in c.execute('pragma compile_options') if 'FTS' in r[0] or 'SESSION' in r[0]]}))"])
    assert c==0
    r={"imports_despres_carregar_server":imports,"inventari":files,
       "executables_PATH":{n:shutil.which(n) for n in sorted(NOMS-{"Tar.pm"})},
       "sqlite_sonda_separada":json.loads(out),
       "avis":"Inventari i importació inicial, no prova d'inabastabilitat. L'absència d'un executable en PATH no acredita absència de codi. No s'han executat explotacions."}
    print(json.dumps(r,ensure_ascii=False,indent=2))
    return 0
if __name__=="__main__":
    raise SystemExit(main())
