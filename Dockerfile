# Imagem base recomendada para Django + PostgreSQL
FROM python:3.10-slim

# Evita buffer no log
ENV PYTHONUNBUFFERED=1

# Diretório de trabalho
WORKDIR /usr/src/app

# Instala dependências do sistema para compilar psycopg2 e outros
RUN apt-get update && \
    apt-get install -y gcc libpq-dev python3-dev && \
    apt-get clean

# Copia e instala dependências Python antes do resto do projeto
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copia o código da aplicação
COPY . .

# Expõe a porta usada pelo Django
EXPOSE 8001
