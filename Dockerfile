FROM python:3.12-slim

ENV PYTHONUNBUFFERED=1 \
    PRODUCTION=1 \
    HOST=0.0.0.0 \
    PORT=8000 \
    DATA_DIR=/data

WORKDIR /app

RUN useradd --create-home --uid 10001 portal \
 && mkdir -p /data \
 && chown portal:portal /data

COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt
COPY --chown=root:root . /app

USER portal

# The app port is not published to the host: only Caddy (80/443) reaches it.
EXPOSE 8000

HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 \
  CMD python -c "import urllib.request,sys; sys.exit(0 if urllib.request.urlopen('http://127.0.0.1:8000/healthz', timeout=4).status == 200 else 1)"

CMD ["python", "server.py"]
