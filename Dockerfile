
FROM python:3.12.8-slim

WORKDIR /app

# Instalar dependencias aprovechando la cache
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Crear usuario sin privilegios
RUN groupadd -r appgroup && useradd -r -g appgroup appuser

# Copiar el programa
COPY main.py .

# Configurar rutas externas
ENV INPUT_FILE=/app/input/datos.csv
ENV OUTPUT_DIR=/app/output

# Crear directorios y asignar permisos
RUN mkdir -p /app/input /app/output && \
    chown -R appuser:appgroup /app

USER appuser

CMD ["python", "main.py"]
