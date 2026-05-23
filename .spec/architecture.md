# Easy5S - Arquitetura

## Arquitetura geral

O Easy5S usa arquitetura web separada:

```txt
Frontend React -> API Flask -> PostgreSQL
```

## Backend

Localizacao:

```txt
backend/
```

Estrutura esperada:

```txt
backend/
├── app/
│   ├── controllers/
│   ├── models/
│   ├── routes/
│   ├── services/
│   ├── utils/
│   ├── config.py
│   └── __init__.py
├── migrations/
├── requirements.txt
└── run.py
```

## Frontend

Localizacao:

```txt
frontend/
```

Estrutura esperada:

```txt
frontend/
├── src/
│   ├── components/
│   ├── context/
│   ├── pages/
│   ├── services/
│   ├── utils/
│   ├── App.jsx
│   └── index.js
├── package.json
└── tailwind.config.js
```

## Decisao atual

Apesar de o README citar TypeScript e Vite, a base atual esta em JavaScript/JSX com Create React App.

Ate decisao contraria, manter a stack atual para estabilizar o produto antes de migrar para Vite/TypeScript.

## Principios arquiteturais

1. API e a fonte da verdade.
2. Frontend nao deve gerar dados aleatorios para indicadores.
3. JWT deve proteger rotas privadas.
4. Models nao devem retornar senha ou hash.
5. Regras de permissao devem existir no backend, nao apenas no frontend.
6. O dashboard deve ser calculado a partir de avaliacoes reais.
7. O sistema deve ser generico, nao preso ao SENAI.

## Camadas

### Models

Responsaveis por representar tabelas.

### Routes

Responsaveis por declarar endpoints.

### Controllers

Responsaveis por regra de negocio.

### Services

Reservado para integracoes externas, exportacao PDF, upload de arquivos, e-mails e notificacoes.

## Configuracao

Variaveis obrigatorias:

```txt
SECRET_KEY
JWT_SECRET_KEY
DATABASE_URL
FRONTEND_ORIGIN
```

Variaveis opcionais futuras:

```txt
STORAGE_PROVIDER
FIREBASE_BUCKET
SENTRY_DSN
```
