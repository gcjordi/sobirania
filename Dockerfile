FROM python:3.12-slim@sha256:5b5fe805d367f8f5a359ded6ab2652b7f9a206453ee6ee789c0045ba6ec15016
WORKDIR /app
# Correccions identificades a l'auditoria 49135369571. Si no estan disponibles,
# la construcció falla; no es distribueix una imatge amb versions inferiors.
RUN apt-get update \
    && apt-get install -y --no-install-recommends --only-upgrade \
       libc-bin libc6 libssl3t64 libzstd1 openssl openssl-provider-legacy \
    && dpkg --compare-versions "$(dpkg-query -W -f='${Version}' libc-bin)" ge '2.41-12+deb13u6' \
    && dpkg --compare-versions "$(dpkg-query -W -f='${Version}' libc6)" ge '2.41-12+deb13u6' \
    && dpkg --compare-versions "$(dpkg-query -W -f='${Version}' libssl3t64)" ge '3.5.10-1~deb13u1' \
    && dpkg --compare-versions "$(dpkg-query -W -f='${Version}' libzstd1)" ge '1.5.7+dfsg-1+deb13u1' \
    && dpkg --compare-versions "$(dpkg-query -W -f='${Version}' openssl)" ge '3.5.10-1~deb13u1' \
    && dpkg --compare-versions "$(dpkg-query -W -f='${Version}' openssl-provider-legacy)" ge '3.5.10-1~deb13u1' \
    && test "$(dpkg-query -W -f='${Essential}' mount)" = no \
    && plan="$(apt-get -s purge mount)" \
    && printf '%s\n' "$plan" \
    && test "$(printf '%s\n' "$plan" | awk '/^(Remv|Purg|Inst|Conf) / {print $1 " " $2}')" = 'Purg mount' \
    && apt-get purge -y mount \
    && test "$(dpkg-query -W -f='${db:Status-Status}' mount 2>/dev/null || true)" != installed \
    && rm -rf /var/lib/apt/lists/*
COPY requirements-generatiu.txt .
RUN python -m pip install --no-cache-dir -r requirements-generatiu.txt \
    && useradd --create-home --uid 10001 sobirania
COPY sobirania sobirania
COPY web web
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 SOBIRANIA_CATALA_ESTRICTE=1 SOBIRANIA_GENERATIU=0
USER 10001
EXPOSE 7860
HEALTHCHECK --interval=30s --timeout=5s --start-period=20s CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:7860/api/estat',timeout=3).close()"
CMD ["python","-m","sobirania.server","--host","0.0.0.0","--port","7860"]
