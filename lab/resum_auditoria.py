"""Resum de vulnerabilitats observades. Un escaneig absent no és un resultat net."""
import json
import sys
from pathlib import Path
from collections import Counter
from datetime import datetime,timezone

SEVERITATS=("CRITICAL","HIGH","MEDIUM","LOW","UNKNOWN")

def resumeix(scan,sbom,python,sistema):
    if not isinstance(scan,dict) or not isinstance(scan.get("Results"),list) or not scan["Results"]:
        raise ValueError("Resultats de l'escàner absents.")
    if not isinstance(sbom,dict) or sbom.get("bomFormat")!="CycloneDX" or not isinstance(sbom.get("components"),list) or not sbom["components"]:
        raise ValueError("SBOM absent o incorrecta.")
    if not isinstance(python,list) or not any(p.get("name","").lower()=="lingua-language-detector" and p.get("version")=="2.2.0" for p in python):
        raise ValueError("Inventari Python incompatible.")
    if not sistema.strip():raise ValueError("Inventari del sistema absent.")
    totals=Counter();classes=Counter();files=[];tipus=set()
    for r in scan["Results"]:
        tipus.add(r.get("Class",""))
        vs=r.get("Vulnerabilities") or []
        if not isinstance(vs,list):raise ValueError("Resultat de vulnerabilitats incorrecte.")
        for v in vs:
            sev=v.get("Severity","UNKNOWN")
            if sev not in SEVERITATS:sev="UNKNOWN"
            totals[sev]+=1;classes[r.get("Class","desconegut")]+=1
            if sev in ("CRITICAL","HIGH"):
                files.append({"id":v.get("VulnerabilityID"),"paquet":v.get("PkgName"),
                              "instal·lada":v.get("InstalledVersion"),"corregida":v.get("FixedVersion") or None,
                              "severitat":sev,"classe":r.get("Class"),"objectiu":r.get("Target")})
    if not {"os-pkgs","lang-pkgs"}<=tipus:
        raise ValueError("Cobertura OS/Python no acreditada.")
    return {"instant_utc":datetime.now(timezone.utc).isoformat(),
            "objectiu":scan.get("ArtifactName"),"components_sbom":len(sbom["components"]),
            "paquets_python":python,"paquets_sistema":len(sistema.splitlines()),
            "troballes_per_severitat":{s:totals[s] for s in SEVERITATS},
            "troballes_per_classe":dict(classes),
            "altes_i_critiques":files,
            "porta_altes_critiques":not files,
            "avis":"Troballes per component i objectiu; no recompte de CVE únics. No equival a auditoria del runtime allotjat ni absència de vulnerabilitats."}

def main():
    d=Path(sys.argv[1])
    r=resumeix(json.loads((d/"vulnerabilitats.json").read_text()),
               json.loads((d/"sbom.cdx.json").read_text()),
               json.loads((d/"python.json").read_text()),
               (d/"sistema.txt").read_text())
    out=json.dumps(r,ensure_ascii=False,indent=2)
    (d/"resum.json").write_text(out+"\n",encoding="utf-8")
    print(out,flush=True)
    return 0 if r["porta_altes_critiques"] else 1

if __name__=="__main__":
    raise SystemExit(main())
