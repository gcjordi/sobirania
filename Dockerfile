FROM docker.io/library/python@sha256:bc21b0346f531d55bcf3759f1f03df668fa0f0ba6bb1f5fa50f395f9dd680ea7
WORKDIR /app
# Base Python 3.12.16 / Alpine 3.25 contrastada al laboratori 49149500870.
# Les revisions APK es tornen a escanejar en cada reconstrucció.
RUN apk upgrade --no-cache && apk add --no-cache openssl
COPY requirements-generatiu.txt .
RUN python -m pip install --no-cache-dir --only-binary=:all: -r requirements-generatiu.txt \
    && adduser -D -u 10001 sobirania
COPY sobirania sobirania
COPY web web
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 SOBIRANIA_CATALA_ESTRICTE=1 SOBIRANIA_GENERATIU=0
USER 10001
EXPOSE 7860
HEALTHCHECK --interval=30s --timeout=5s --start-period=20s CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:7860/api/estat',timeout=3).close()"
CMD ["python","-m","sobirania.server","--host","0.0.0.0","--port","7860"]
