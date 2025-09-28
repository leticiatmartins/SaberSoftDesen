# Usa a imagem oficial do Python, versão 3.10, baseada em alpine (mais leve)
FROM python:3.10-alpine

# Define o diretório de trabalho dentro do contêiner
WORKDIR /usr/src/app

# Instala dependências do sistema
RUN apk update \ 
    && apk add postgresql-dev gcc python3-dev musl-dev 

# Copia o arquivo de requisitos e instala as dependências
# ESTAS DUAS INSTRUÇÕES DEVEM ESTAR SEPARADAS DA ANTERIOR!
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

# Copia o restante do código da sua aplicação para o contêiner
COPY . .

# Define a porta que o Django usará
EXPOSE 8000