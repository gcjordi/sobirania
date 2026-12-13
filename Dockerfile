FROM docker.io/library/python@sha256:bc21b0346f531d55bcf3759f1f03df668fa0f0ba6bb1f5fa50f395f9dd680ea7 AS builder
RUN printf '%s\n' 'pip==26.3.1 --hash=sha256:5a08f47025d7d2502ca1434017098ba9ad26ab253cbfde8065aa4accc0d22afb' > /tmp/pip-lock.txt && python -m pip install --disable-pip-version-check --no-cache-dir --only-binary=:all: --require-hashes --no-deps -r /tmp/pip-lock.txt
RUN printf '%s\n' 'lingua-language-detector==2.2.0 --hash=sha256:362fbbc21da68c778f3521f42309d1ed6f54d4bd554a5701bf165419be9cc64b --hash=sha256:cd54fe6505b671c0d1e33bf0436e8e9308e8802112eb5ba6fb37d2c5459ab685' > /tmp/lingua-lock.txt && python -m pip install --disable-pip-version-check --no-cache-dir --only-binary=:all: --require-hashes --no-deps --target /opt/sobirania-deps -r /tmp/lingua-lock.txt && PYTHONPATH=/opt/sobirania-deps python -m pip check
FROM docker.io/library/python@sha256:bc21b0346f531d55bcf3759f1f03df668fa0f0ba6bb1f5fa50f395f9dd680ea7
WORKDIR /app
# Base Python 3.12.16 / Alpine 3.25 contrastada al laboratori 49149500870.
# Les revisions APK es tornen a escanejar en cada reconstrucció.
RUN apk upgrade --no-cache && apk add --no-cache openssl
RUN python -m pip uninstall --yes pip && rm -rf /usr/local/lib/python3.12/ensurepip && adduser -D -u 10001 sobirania
COPY --from=builder /opt/sobirania-deps/ /usr/local/lib/python3.12/site-packages/
COPY sobirania sobirania
COPY web web
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 SOBIRANIA_CATALA_ESTRICTE=1 SOBIRANIA_GENERATIU=0
USER 10001
EXPOSE 7860
HEALTHCHECK --interval=30s --timeout=5s --start-period=20s CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:7860/api/estat',timeout=3).close()"
CMD ["python","-m","sobirania.server","--host","0.0.0.0","--port","7860"]
