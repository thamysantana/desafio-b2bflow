# Desafio Técnico - Estágio de Desenvolvimento Python (b2bflow)

Este repositório contém a solução do desafio técnico para ler contatos de um banco de dados Supabase e realizar envios de mensagens automatizadas via Z-API.

## 🚀 Tecnologias Utilizadas
- **Python 3.x**
- **Supabase** (Banco de dados Postgres)
- **Z-API** (Integração com WhatsApp)
- **python-dotenv** (Gerenciamento seguro de credenciais)

## ⚙️ Como Instalar e Rodar

1. Instale as dependências:
`pip install -r requirements.txt`

2. Preencha o arquivo `.env` com suas credenciais.

3. Execute a aplicação:
`python main.py`

## 📊 Setup da Tabela (SQL)
Execute o comando abaixo no SQL Editor do Supabase para criar a estrutura da tabela:

```sql
CREATE TABLE contatos (
    id SERIAL PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    telefone VARCHAR(20) NOT NULL,
    criado_em TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);
