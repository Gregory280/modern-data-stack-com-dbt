
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .

COPY src/ ./src/
COPY consultas/ ./consultas/
COPY chave/ ./chave/

CMD ["python3", "-m", "src.enviar_resumo_diario"]
