# Minha Estante — projeto-base

Aplicação Flask com Blueprints, SQLAlchemy ORM 2.x e SQLite. O projeto já abre e
navega; os trechos marcados com `TODO R1`, `TODO R2`, `TODO R3` e `TODO R4`
devem ser completados conforme o enunciado.

## Executar

Na pasta que contém `app.py`:

```text
py conferir.py
py app.py
```

No Windows, se necessário, use `python` no lugar de `py`. Abra o endereço exibido
no terminal e pare o servidor com **Ctrl+C** após cada alteração.

## Usuário criado automaticamente

- E-mail: `lia@escola.edu.br`
- Senha: `estante123`

O banco SQLite `estante.db` é criado na primeira execução.

## Organização

| Arquivo | Função |
|---|---|
| `processamento.py` | Validação dos dados de um livro (R1). |
| `models.py` | Modelos `Usuario` e `Livro` (R2). |
| `acervo.py` | Blueprint da estante: listagem e cadastro (R3 e R4). |
| `auth.py` | Blueprint de autenticação: login, logout e proteção de rota (R4). |
| `database.py` | Base declarativa, engine e fábrica de sessões. |
| `app.py` | Criação do app, registro dos Blueprints e banco inicial. |
| `templates/` | Páginas HTML com Jinja. |

Os arquivos de apoio não precisam ser alterados.
