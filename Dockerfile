FROM docker.io/library/python:3.14.5-slim@sha256:7d8de339aa8619f9b25e7d474d687ae4f6ef9704adad90a136af0f485adeccb7

ARG APP_VERSION=1.0.0

LABEL org.opencontainers.image.title="container-trust-verification-lab"
LABEL org.opencontainers.image.version="${APP_VERSION}"
LABEL org.opencontainers.image.source="https://github.com/yusufcan65/container-trust-verification-lab"

ENV APP_VERSION=${APP_VERSION} \
    PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1

WORKDIR /app

COPY app/main.py /app/main.py

USER 10001:10001

EXPOSE 8080

CMD ["python", "/app/main.py"]
