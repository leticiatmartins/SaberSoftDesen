# 📚 Plataforma de Estudos (SaberSoftDev) - Backend API

**Status da Entrega 1: CONCLUÍDO**



## 🛠️ Visão Geral e Stack Tecnológico

Este repositório contém a **Camada de Lógica de Negócios (Backend API)** do projeto, implementada seguindo a arquitetura de **Três Camadas** e utilizando o **Desenho de Classes UML** como blueprint.

### Tecnologias Principais

| Categoria | Tecnologia | Função no Projeto |
| :--- | :--- | :--- |
| **Lógica/API** | **Python 3.10** + **Django Rest Framework** | Desenvolvimento rápido da API REST. |
| **Banco de Dados** | **PostgreSQL 14** | Servidor robusto para persistência de dados, rodando em contêiner. |
| **Infraestrutura** | **Docker Compose** | Gerencia o ambiente, garantindo que o Backend e o BD rodem de forma isolada e portátil. |



## ✅ Prova de Implementação (Entrega 1)

Os requisitos de código e testes foram validados com sucesso no ambiente Docker.

| Requisito | Status | Comprovação |
| :--- | :--- | :--- |
| **Ambiente Docker e BD c/ Volume** | ✅ **CONCLUÍDO** | Infraestrutura definida em `docker-compose.yml`. |
| **1 História de Usuário (Cadastro)** | ✅ **CONCLUÍDO** | Lógica de criação do `Aluno` e `User` em `aluno/serializers.py`. |
| **Testes (CRUD com teste Skipado)** | ✅ **CONCLUÍDO** | O comando `python manage.py test aluno` retorna **`OK (skipped=1)`**. |
| **Arquitetura e UML** | ✅ **CONCLUÍDO** | Detalhes em `ARQUITETURA.md` (Design 3-Tier). |



## ⚙️ Instruções para Validação (Professor)

Para validar a implementação da História de Usuário (Cadastro/Read) e dos testes, siga os passos abaixo.

### Preparação do Ambiente
Passo 1
````
 python3 -m venv .venv        
````
Passo 2
`````
source .venv/bin/activate   
`````
Passo 3
`````
pip install -r requirements.txt    
``````

Certifique-se de que o Docker Desktop está rodando e, em seguida, inicie os serviços:
Inicia o BD (PostgreSQL) e o Backend (Django) na porta 8001

```bash
docker-compose up -d
```

### 2. Validação dos Testes Automatizados

Este comando prova que a lógica (Criação e Listagem) funciona no ambiente BD:
```bash
docker-compose exec backend python manage.py test aluno
```
Executa os testes (C, R e o teste skipado)
RESULTADO ESPERADO: Ran 3 tests in X.XXxs - OK (skipped=1)
### 3. Validação Manual da API (Criação)

A História de Usuário é verificada pelo Status Code 201 Created na rota de cadastro:
```bash
curl -i -X POST http://localhost:8001/api/v1/aluno/cadastro/ \
     -H "Content-Type: application/json" \
     -d '{
            "nome_completo": "Teste Final Sucesso",
            "user": {
                "email": "teste.final.sucesso@unb.br",
                "password": "SenhaCorreta2025!"
            }
        }'
```
4. Validação da Listagem (GET)
```bash
curl -i -X GET http://localhost:8001/api/v1/aluno/
```
