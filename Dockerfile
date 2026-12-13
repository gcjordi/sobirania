FROM python:3.12-slim
WORKDIR /app
COPY sobirania sobirania
COPY web web
RUN useradd --create-home --uid 10001 sobirania
USER 10001
EXPOSE 7860
CMD ["python","-m","sobirania.server","--host","0.0.0.0","--port","7860"]
