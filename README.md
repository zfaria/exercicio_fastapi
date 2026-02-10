# FastAPI User Management API

API REST desenvolvida com FastAPI para cadastro de usuários, aplicando
boas práticas de arquitetura backend, validação e regras de negócio.

## 🚀 Tecnologias
- Python 3.10+
- FastAPI
- Pydantic
- SQLAlchemy
- SQLite
- Pytest

## 🧠 Arquitetura
O projeto segue separação clara de responsabilidades:

- **Routes**: recebem as requisições HTTP
- **Schemas**: validam os dados de entrada e saída
- **Services**: aplicam regras de negócio
- **Repositories**: acessam o banco de dados
- **Database**: configuração e modelos

Essa separação permite:
- fácil manutenção
- testes isolados
- mudanças internas sem quebrar o contrato da API

## 📌 Funcionalidades
- Criar usuário
- Validação automática de dados
- Regra de negócio para evitar e-mails duplicados
- Testes automatizados dos endpoints

## ▶️ Como rodar o projeto

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload