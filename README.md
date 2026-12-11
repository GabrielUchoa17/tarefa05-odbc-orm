# Tarefa 05 — Driver Direto (DB-API) × ORM (SQLAlchemy)

DCT2201 – Banco de Dados (2026.2) · UFRN/CERES · Prof. Taciano Silva
Aluno: Gabriel Samir Costa Uchôa Monteiro Oliveira (`GabrielUchoa17`)

Comparação de duas formas de acessar o banco `biblioteca` (MariaDB, tabelas `autores` 1:N `livros`):

| Parte | Abordagem | Biblioteca | Script |
|---|---|---|---|
| A | Driver direto (DB-API 2.0, PEP 249) | `mysql-connector-python` | `acesso_direto.py` |
| B | ORM (Data Mapper + Unit of Work) | `SQLAlchemy 2.x` | `models.py`, `com_orm.py` |
| extra | Demonstração do problema N+1 | `SQLAlchemy 2.x` | `demo_n_mais_1.py` |

## Estrutura

```
.
├── docker-compose.yml          # MariaDB 11.4 + usuário da aplicação
├── db/
│   ├── init/01_schema.sql      # CREATE DATABASE/TABLE (executado pelo contêiner)
│   ├── init/02_dados_iniciais.sql
│   └── criar_usuario_app.sql   # só se reaproveitar o contêiner da Tarefa 03
├── config.py                   # lê credenciais do .env
├── acesso_direto.py            # Parte A
├── models.py                   # Parte B: entidades Autor e Livro
├── com_orm.py                  # Parte B: inserção + eager loading (echo=True)
├── demo_n_mais_1.py            # Conta SELECTs: lazy × joinedload
├── requirements.txt
└── .env.example
```

## Como executar

Pré-requisitos: Docker (com Compose) e Python 3.10+.

```bash
# 1. Subir o MariaDB (cria banco, tabelas, dados iniciais e usuário biblioteca_app)
cp .env.example .env
docker compose up -d
docker compose ps          # aguarde o status "healthy"

# 2. Ambiente Python
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# 3. Executar
python acesso_direto.py     # Parte A
python com_orm.py           # Parte B (log SQL do ORM ligado)
python demo_n_mais_1.py     # N+1: lazy loading × eager loading
```

> Cada execução de `acesso_direto.py` e `com_orm.py` insere um novo autor e um novo livro.
> Para recomeçar do zero: `docker compose down -v && docker compose up -d`.

### Reaproveitando o contêiner da Tarefa 03

Se você já tem o `mariadb-server` rodando (senha root `password`):

```bash
docker exec -i mariadb-server mariadb -uroot -ppassword < db/init/01_schema.sql
docker exec -i mariadb-server mariadb -uroot -ppassword < db/init/02_dados_iniciais.sql   # opcional
docker exec -i mariadb-server mariadb -uroot -ppassword < db/criar_usuario_app.sql
```

## Destaques

- **Sem root na aplicação:** os scripts usam o usuário `biblioteca_app`, com privilégios só no banco `biblioteca`.
- **SQL parametrizado:** placeholders `%s`; o driver envia os valores separados do comando. A busca com `x' OR '1'='1` retorna 0 linhas.
- **Transação na Parte A:** autor e livro são inseridos juntos; qualquer erro faz `rollback`.
- **Unit of Work na Parte B:** `autor.livros.append(livro)` basta; o ORM ordena os `INSERT`s e preenche `autor_id`.
- **Eager loading:** `joinedload(Livro.autor, innerjoin=True)` gera um único `SELECT ... INNER JOIN`; `selectinload(Autor.livros)` gera 2 consultas fixas.
- **Log de SQL:** `create_engine(..., echo=True)` em `models.py`.

## Saída esperada (resumo)

```
$ python demo_n_mais_1.py
Lazy loading (N+1): 6 livros -> 6 SELECT(s)
Eager loading (joinedload): 6 livros -> 1 SELECT(s)
```
