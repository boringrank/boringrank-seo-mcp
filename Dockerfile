FROM python:3.12-slim
WORKDIR /app
COPY server.py pyproject.toml README.md ./
ENTRYPOINT ["python3", "server.py"]
