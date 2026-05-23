# Easy5S - Contrato da API

## Padrao de resposta

Sucesso simples:

```json
{
  "message": "Operacao realizada com sucesso"
}
```

Erro:

```json
{
  "error": "Descricao objetiva do erro"
}
```

Lista:

```json
[
  {}
]
```

## Autenticacao

### POST /api/login

Request:

```json
{
  "email": "admin@senai.com",
  "password": "123"
}
```

Response:

```json
{
  "access_token": "jwt",
  "user": {
    "id": "uuid",
    "name": "Administrador",
    "email": "admin@senai.com",
    "role": "manager"
  }
}
```

### GET /api/me

Requer JWT.

Response:

```json
{
  "id": "uuid",
  "name": "Nome",
  "email": "email@dominio.com",
  "role": "manager"
}
```

## Funcionarios

### GET /api/employees/

Requer JWT.

Response:

```json
[
  {
    "id": "uuid",
    "fullName": "Nome completo",
    "email": "email@dominio.com",
    "role": "responsible"
  }
]
```

### POST /api/employees/

Requer JWT e perfil `admin` ou `manager`.

Request:

```json
{
  "fullName": "Nome completo",
  "email": "email@dominio.com",
  "password": "senha",
  "role": "responsible"
}
```

## Ambientes

### GET /api/environments/

Requer JWT.

Response:

```json
[
  {
    "id": "uuid",
    "name": "Laboratorio de TI",
    "description": "Laboratorio com computadores",
    "block": "A",
    "type": "laboratory",
    "status": "active",
    "responsibleIds": ["uuid"]
  }
]
```

### POST /api/environments/

Requer JWT e perfil `admin` ou `manager`.

Request:

```json
{
  "name": "Laboratorio de TI",
  "type": "laboratory",
  "block": "A",
  "description": "Laboratorio com computadores",
  "responsibleIds": ["uuid"]
}
```

## Perguntas

### GET /api/questions/

Requer JWT.

Response:

```json
[
  {
    "id": "uuid",
    "text": "O ambiente possui apenas materiais necessarios?",
    "pillar": "seiri",
    "isActive": true
  }
]
```

## Avaliacoes

### GET /api/evaluations/

Requer JWT.

Response:

```json
[
  {
    "id": "uuid",
    "environmentId": "uuid",
    "inspectorId": "uuid",
    "date": "2026-05-23",
    "averageScore": 4.2,
    "status": "completed",
    "answers": [
      {
        "questionId": "uuid",
        "score": 4,
        "observation": "Organizado"
      }
    ]
  }
]
```

### POST /api/evaluations/

Requer JWT e perfil `admin`, `manager` ou `inspector`.

Request:

```json
{
  "environmentId": "uuid",
  "inspectorId": "uuid",
  "date": "2026-05-23",
  "status": "completed",
  "answers": [
    {
      "questionId": "uuid",
      "score": 4,
      "observation": "Observacao"
    }
  ]
}
```

Regra:

- backend deve calcular `averageScore`;
- frontend nao deve enviar media como fonte de verdade.

## Acoes corretivas

### GET /api/actions/

Requer JWT.

Response:

```json
[
  {
    "id": "uuid",
    "description": "Organizar armario",
    "environmentId": "uuid",
    "employeeId": "uuid",
    "deadlineType": "short",
    "deadlineDate": "2026-05-30",
    "status": "open"
  }
]
```

### POST /api/actions/

Requer JWT e perfil `admin`, `manager` ou `inspector`.

### PUT /api/actions/:id

Permite atualizar status, observacao e evidencia.

## Dashboard

### GET /api/dashboard/summary

Requer JWT.

Response:

```json
{
  "totalEnvironments": 10,
  "totalEvaluations": 35,
  "recentEvaluations": 8,
  "averageScore": 4.1,
  "environmentScores": [
    {
      "id": "uuid",
      "name": "Laboratorio de TI",
      "score": 4.4
    }
  ],
  "pillarScores": [
    {
      "pillar": "seiri",
      "score": 4.2
    }
  ]
}
```
