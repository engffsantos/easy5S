# AGENTS.md — Easy5S

## Objetivo

Este repositório contém o Easy5S, sistema web para avaliação, acompanhamento e melhoria contínua de ambientes com base na metodologia 5S.

Este arquivo funciona como a instrução operacional principal para agentes de desenvolvimento, copilotos de código, ferramentas de Vibe Coding e automações de refatoração.

O agente deve atuar com foco em:

- estabilidade do backend Flask;
- integração correta entre frontend React e API;
- segurança de autenticação JWT;
- organização de banco PostgreSQL;
- remoção gradual de dados mockados;
- aderência aos requisitos definidos em `.spec/`;
- preservação da proposta de produto do Easy5S.

## Estado atual do projeto

O projeto possui backend Flask e frontend React separados em:

```txt
backend/
frontend/
```

O README descreve uma arquitetura com Flask, PostgreSQL, React, TypeScript, Material UI, Vite, Firebase Storage, Render, Vercel e GitHub Actions. Porém, o código atual indica frontend em React com JavaScript/JSX, Create React App, TailwindCSS e `react-scripts`.

Quando houver conflito entre README e código real, o agente deve priorizar o código real e registrar a divergência.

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

## Regras obrigatórias

1. Não colocar secrets, senhas, tokens ou URLs sensíveis no código.
2. Não deixar `SECRET_KEY`, `JWT_SECRET_KEY` ou `DATABASE_URL` com valores reais hardcoded.
3. Não criar novo endpoint no frontend sem implementar ou validar a rota correspondente no backend.
4. Não usar dados mockados em telas que já deveriam consumir a API real.
5. Não alterar o escopo do produto sem atualizar `.spec/`.
6. Não remover autenticação JWT de rotas protegidas.
7. Não criar mudanças grandes sem dividir em tarefas pequenas.
8. Não declarar uma tarefa como concluída sem teste manual ou automatizado mínimo.
9. Não quebrar o fluxo existente de login, dashboard, ambientes e avaliações.
10. Não transformar o projeto em algo específico demais do SENAI; o sistema deve permanecer aplicável a empresas, escolas e ambientes produtivos.

## Convenções de backend

- Usar Flask Blueprint para rotas.
- Manter models em `backend/app/models/`.
- Manter controllers em `backend/app/controllers/` quando houver regra de negócio relevante.
- Evitar lógica complexa diretamente dentro de arquivos de rota.
- Retornar JSON padronizado.
- Usar status HTTP coerentes:
  - `200` para sucesso em leitura/atualização;
  - `201` para criação;
  - `400` para erro de validação;
  - `401` para não autenticado;
  - `403` para sem permissão;
  - `404` para recurso inexistente;
  - `409` para conflito;
  - `500` apenas para erro inesperado.
- Usar rollback em erros de banco.
- Não retornar hash de senha.
- Não expor stack trace para o usuário final.
- Gerar UUID para entidades com `id` string.

## Convenções de frontend

- Usar componentes reutilizáveis sempre que possível.
- Centralizar chamadas Axios em `frontend/src/services/api.js`.
- Não usar URL `http://localhost:5000` espalhada pelas páginas.
- Usar `REACT_APP_API_URL` para configurar a API.
- Usar o `AuthContext` como fonte única de autenticação.
- Evitar lógica duplicada de login em páginas.
- Manter telas mobile-first.
- Usar TailwindCSS de forma consistente.
- Exibir estados de loading, erro e vazio.
- Não esconder falhas apenas no `console.error`.

## Perfis de usuário

Perfis previstos:

- `admin`: controle total.
- `manager`: gestão de ambientes, funcionários, avaliações, ações e relatórios.
- `inspector`: execução de avaliações.
- `responsible`: responsável por ambiente e resposta às ações corretivas.
- `student`: opcional, acesso restrito a consulta.

Antes de criar nova permissão, atualizar `.spec/security.md`.

## Entidades centrais

- User
- Environment
- EnvironmentEmployee
- Question
- Evaluation
- Answer
- CorrectiveAction

Antes de alterar models, verificar `.spec/domain-model.md`.

## Endpoints mínimos esperados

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

## Critérios antes de finalizar qualquer tarefa

Antes de responder que uma tarefa foi concluída, executar ou justificar:

```bash
cd backend && python -m compileall app
```

```bash
cd frontend && npm run build
```

Se não for possível executar, informar claramente o motivo e listar os arquivos alterados.

## Arquivos que exigem cuidado

Não alterar sem necessidade:

```txt
backend/app/config.py
backend/migrations/
frontend/package.json
frontend/package-lock.json
```

Não commitar:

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
3. Ler a especificação da mudança em `.spec/changes/...`.
4. Verificar o código atual.
5. Criar plano curto.
6. Implementar em pequenos passos.
7. Rodar validação.
8. Atualizar documentação afetada.
9. Registrar pendências reais.

## Agentes especializados

Os agentes especializados ficam em `.agents/`.

Usar:

- `.agents/backend-specialist.md` para backend Flask.
- `.agents/frontend-specialist.md` para frontend React.
- `.agents/database-architect.md` para banco, migrations e integridade.
- `.agents/security-qa.md` para segurança e QA.
- `.agents/product-owner.md` para produto e requisitos.

## Política de conclusão

Uma tarefa só pode ser considerada concluída quando:

- código foi implementado;
- impacto foi validado;
- build ou compilação foi testado;
- pendências foram documentadas;
- a mudança não contradiz `.spec/`.
