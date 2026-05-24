# AGENTS.md - Easy5S

## Objetivo

Este repositorio contem o Easy5S, sistema web para avaliacao, acompanhamento e melhoria continua de ambientes com base na metodologia 5S.

Este arquivo funciona como a instrucao operacional principal para agentes de desenvolvimento, copilotos de codigo, ferramentas de Vibe Coding e automacoes de refatoracao.

O agente deve atuar com foco em:

- estabilidade do backend Flask;
- integracao correta entre frontend React e API;
- seguranca de autenticacao JWT;
- organizacao de banco PostgreSQL;
- remocao gradual de dados mockados;
- aderencia aos requisitos definidos em `.spec/`;
- preservacao da proposta de produto do Easy5S.

## Estado atual do projeto

O projeto possui backend Flask e frontend React separados em:

```txt
backend/
frontend/
```

O README descreve uma arquitetura com Flask, PostgreSQL, React, TypeScript, Material UI, Vite, Firebase Storage, Render, Vercel e GitHub Actions. Porem, o codigo atual indica frontend em React com JavaScript/JSX, Create React App, TailwindCSS e `react-scripts`.

Quando houver conflito entre README e codigo real, o agente deve priorizar o codigo real e registrar a divergencia.

## Stack real atual

### Backend

- Python
- Flask
- Flask-SQLAlchemy
- Flask-Migrate
- Flask-Cors
- Flask-JWT-Extended
- PostgreSQL via psycopg2
- python-dotenv

### Frontend

- React
- JavaScript / JSX
- Create React App
- React Router DOM
- Axios
- TailwindCSS
- Chart.js
- FullCalendar
- Lucide React

## Comandos de desenvolvimento

### Backend

Linux/macOS:

```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
flask db upgrade
python run.py
```

Windows:

```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
flask db upgrade
python run.py
```

### Frontend

```bash
cd frontend
npm install
npm start
```

### Build frontend

```bash
cd frontend
npm run build
```

## Regras obrigatorias

1. Nao colocar secrets, senhas, tokens ou URLs sensiveis no codigo.
2. Nao deixar `SECRET_KEY`, `JWT_SECRET_KEY` ou `DATABASE_URL` com valores reais hardcoded.
3. Nao criar novo endpoint no frontend sem implementar ou validar a rota correspondente no backend.
4. Nao usar dados mockados em telas que ja deveriam consumir a API real.
5. Nao alterar o escopo do produto sem atualizar `.spec/`.
6. Nao remover autenticacao JWT de rotas protegidas.
7. Nao criar mudancas grandes sem dividir em tarefas pequenas.
8. Nao declarar uma tarefa como concluida sem teste manual ou automatizado minimo.
9. Nao quebrar o fluxo existente de login, dashboard, ambientes e avaliacoes.
10. Nao transformar o projeto em algo especifico demais de uma unica instituicao; o sistema deve permanecer aplicavel a empresas, escolas e ambientes produtivos.

## Convencoes de backend

- Usar Flask Blueprint para rotas.
- Manter models em `backend/app/models/`.
- Manter controllers em `backend/app/controllers/` quando houver regra de negocio relevante.
- Evitar logica complexa diretamente dentro de arquivos de rota.
- Retornar JSON padronizado.
- Usar status HTTP coerentes:
  - `200` para sucesso em leitura/atualizacao;
  - `201` para criacao;
  - `400` para erro de validacao;
  - `401` para nao autenticado;
  - `403` para sem permissao;
  - `404` para recurso inexistente;
  - `409` para conflito;
  - `500` apenas para erro inesperado.
- Usar rollback em erros de banco.
- Nao retornar hash de senha.
- Nao expor stack trace para o usuario final.
- Gerar UUID para entidades com `id` string.

## Convencoes de frontend

- Usar componentes reutilizaveis sempre que possivel.
- Centralizar chamadas Axios em `frontend/src/services/api.js`.
- Nao usar URL `http://localhost:5000` espalhada pelas paginas.
- Usar `REACT_APP_API_URL` para configurar a API.
- Usar o `AuthContext` como fonte unica de autenticacao.
- Evitar logica duplicada de login em paginas.
- Manter telas mobile-first.
- Usar TailwindCSS de forma consistente.
- Exibir estados de loading, erro e vazio.
- Nao esconder falhas apenas no `console.error`.

## Perfis de usuario

Perfis previstos:

- `admin`: controle total.
- `manager`: gestao de ambientes, funcionarios, avaliacoes, acoes e relatorios.
- `inspector`: execucao de avaliacoes.
- `responsible`: responsavel por ambiente e resposta as acoes corretivas.
- `student`: opcional, acesso restrito a consulta.

Antes de criar nova permissao, atualizar `.spec/security.md`.

## Entidades centrais

- User
- Environment
- EnvironmentEmployee
- Question
- Evaluation
- Answer
- CorrectiveAction

Antes de alterar models, verificar `.spec/domain-model.md`.

## Endpoints minimos esperados

```txt
POST   /api/login
GET    /api/me

GET    /api/employees/
POST   /api/employees/
PUT    /api/employees/:id

GET    /api/environments/
POST   /api/environments/
PUT    /api/environments/:id
DELETE /api/environments/:id

GET    /api/questions/
POST   /api/questions/
PUT    /api/questions/:id
DELETE /api/questions/:id

GET    /api/evaluations/
POST   /api/evaluations/
GET    /api/evaluations/:id

GET    /api/actions/
POST   /api/actions/
PUT    /api/actions/:id

GET    /api/dashboard/summary
```

## Criterios antes de finalizar qualquer tarefa

Antes de responder que uma tarefa foi concluida, executar ou justificar:

```bash
cd backend && python -m compileall app
```

```bash
cd frontend && npm run build
```

Se nao for possivel executar, informar claramente o motivo e listar os arquivos alterados.

## Arquivos que exigem cuidado

Nao alterar sem necessidade:

```txt
backend/app/config.py
backend/migrations/
frontend/package.json
frontend/package-lock.json
```

Nao commitar:

```txt
.env
.env.local
venv/
node_modules/
__pycache__/
dist/
build/
```

## Fluxo recomendado para agentes

1. Ler `AGENTS.md`.
2. Ler `.spec/project.md`.
3. Ler a especificacao da mudanca em `.spec/changes/...`.
4. Verificar o codigo atual.
5. Criar plano curto.
6. Implementar em pequenos passos.
7. Rodar validacao.
8. Atualizar documentacao afetada.
9. Registrar pendencias reais.

## Agentes especializados

Os agentes especializados ficam em `.agents/`.

Usar:

- `.agents/backend-specialist.md` para backend Flask.
- `.agents/frontend-specialist.md` para frontend React.
- `.agents/database-architect.md` para banco, migrations e integridade.
- `.agents/security-qa.md` para seguranca e QA.
- `.agents/product-owner.md` para produto e requisitos.

## Politica de conclusao

Uma tarefa so pode ser considerada concluida quando:

- codigo foi implementado;
- impacto foi validado;
- build ou compilacao foi testado;
- pendencias foram documentadas;
- a mudanca nao contradiz `.spec/`.
