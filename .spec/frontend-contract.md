# Easy5S - Contrato do Frontend

## Stack atual

O frontend atual usa:

- React com JavaScript/JSX;
- Create React App;
- React Router DOM;
- Axios;
- TailwindCSS;
- Chart.js;
- FullCalendar;
- Lucide React.

## Fonte de autenticacao

`frontend/src/context/AuthContext.jsx` deve ser a fonte principal para:

- usuario logado;
- token JWT;
- login;
- logout;
- verificacao de permissao.

Telas nao devem duplicar a logica de login.

## Cliente HTTP

Todas as chamadas HTTP devem passar por:

```txt
frontend/src/services/api.js
```

Regras:

- usar `REACT_APP_API_URL` como `baseURL`;
- anexar `Authorization: Bearer <token>` automaticamente quando houver token;
- evitar `http://localhost:5000` diretamente em paginas ou componentes;
- tratar 401 futuramente com logout ou redirecionamento para login.

## Rotas principais

```txt
/login
/dashboard
/environments
/evaluations
/evaluations/new
/calendar
/employees
/corrective-actions
```

## Estados obrigatorios por tela

Telas que consomem API devem tratar:

- carregando;
- erro;
- vazio;
- sucesso.

## Dashboard

O dashboard deve consumir:

```txt
GET /api/dashboard/summary
```

Nao deve usar `Math.random()` nem mock data para metricas de producao.

## Avaliacao

O formulario de avaliacao deve:

- carregar ambientes reais;
- carregar perguntas reais;
- bloquear envio sem ambiente;
- bloquear envio sem respostas;
- manter nota e observacao independentes;
- enviar respostas para `POST /api/evaluations/`.

## Ambientes

A tela de ambientes deve:

- listar ambientes reais;
- permitir criar ambiente para perfis autorizados;
- exibir responsaveis quando disponivel;
- filtrar por busca, tipo e bloco.

## Acoes corretivas

A tela de acoes corretivas deve:

- listar acoes reais;
- permitir resposta do responsavel;
- enviar observacao e imagem quando a API suportar upload;
- exibir status de forma clara.
