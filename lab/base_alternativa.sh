#!/usr/bin/env bash
set -euo pipefail
: "RUNNER_TEMP"
d="$RUNNER_TEMP/auditoria"
mkdir -p "$d"
ref='docker.io/library/python@sha256:44cf1793efa7c7a476bb0f2cff81443f4a072c90c1cb127e2924933daa3e8c64'
docker pull "$ref"
printf '%s\n' "$ref" > "$d/base.txt"
python - "$ref" <<'PY'
import sys
from pathlib import Path
s=Path("Dockerfile").read_text()
marker="COPY requirements-generatiu.txt .\n"
if s.count(marker)!=1:
    raise SystemExit("Contracte Dockerfile inesperat")
t="FROM "+sys.argv[1]+"\nWORKDIR /app\nRUN apt-get update && apt-get upgrade -y --no-install-recommends && rm -rf /var/lib/apt/lists/*\n"+s[s.index(marker):]
Path("Dockerfile.bookworm.lab").write_text(t)
PY
cp Dockerfile.bookworm.lab "$d/"
docker build -f Dockerfile.bookworm.lab -t sobirania-auditoria:prova .
docker run --rm --network none --read-only --cap-drop ALL --security-opt no-new-privileges sobirania-auditoria:prova python -c "import sys,ssl; assert sys.version_info[:2]==(3,12); print(sys.version); print(ssl.OPENSSL_VERSION)"
docker run --rm --network none --read-only --cap-drop ALL --security-opt no-new-privileges sobirania-auditoria:prova cat /etc/os-release | tee "$d/os-release.txt"
grep -qx 'VERSION_ID="12"' "$d/os-release.txt"
docker image inspect --format '{{.Id}}' sobirania-auditoria:prova > "$d/imatge-id.txt"
docker run --rm --network none --read-only --cap-drop ALL --security-opt no-new-privileges sobirania-auditoria:prova python -m pip list --format=json > "$d/python.json"
docker run --rm --network none --read-only --cap-drop ALL --security-opt no-new-privileges sobirania-auditoria:prova dpkg-query -W > "$d/sistema.txt"
docker save sobirania-auditoria:prova -o "$RUNNER_TEMP/imatge-sobirania.tar"
