#!/usr/bin/env bash
set -euo pipefail
export PYTHONUNBUFFERED=1
d="$(mktemp -d)"
pid=""
cleanup() {
  if [[ -n "$pid" ]]; then kill "$pid" 2>/dev/null || true; wait "$pid" 2>/dev/null || true; fi
  rm -rf "$d"
}
trap cleanup EXIT
model="salamandra-2b-instruct-Q3_K_M.gguf"
rev="c3ae763026802fbdaf90af118093684a991ed9eb"
model_sha="1314bbfca2e6cf8e01c02f201299ec4fa9f0f187f39d4c52041b530598962810"
runtime="llama-b13093-bin-ubuntu-x64.tar.gz"
runtime_sha="3fd8d1d38eb8e02025edbd4a9e4ce2f68ed35ea8436c1608e68212058abf53ff"
curl -fLsS --retry 2 --max-time 240 "https://huggingface.co/tensorblock/salamandra-2b-instruct-GGUF/resolve/$rev/$model" -o "$d/$model"
echo "$model_sha  $d/$model" | sha256sum --check
curl -fLsS --retry 2 --max-time 120 "https://github.com/ggml-org/llama.cpp/releases/download/b13093/$runtime" -o "$d/$runtime"
echo "$runtime_sha  $d/$runtime" | sha256sum --check
mkdir "$d/bin"
tar -xzf "$d/$runtime" -C "$d/bin"
server="$(find "$d/bin" -type f -name llama-server -print -quit)"
test -n "$server"
export LD_LIBRARY_PATH="$(dirname "$server")${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
"$server" -m "$d/$model" --host 127.0.0.1 --port 8080 -c 4096 -np 1 -t 4 > "$d/servidor.log" 2>&1 &
pid=$!
ready=0
for i in $(seq 1 90); do
  if curl -fsS --noproxy '*' --max-time 2 http://127.0.0.1:8080/health >/dev/null 2>&1; then ready=1; break; fi
  if ! kill -0 "$pid" 2>/dev/null; then break; fi
  sleep 2
done
if [[ "$ready" != 1 ]]; then tail -80 "$d/servidor.log"; exit 1; fi
set +e
timeout 540 python -m lab.validacio
rc=$?
set -e
if [[ -r "/proc/$pid/status" ]]; then grep -E '^(VmRSS|VmHWM):' "/proc/$pid/status" || true; fi
tail -30 "$d/servidor.log"
exit "$rc"
