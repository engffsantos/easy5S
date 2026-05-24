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
    ],
    "correctiveActions": [
      {
        "id": "uuid",
        "questionId": "uuid",
        "employeeId": "uuid",
        "description": "Organizar armario",
        "deadlineType": "short",
        "deadlineDate": "2026-05-30",
        "status": "open",
        "events": [
          {
            "id": "uuid",
            "actionId": "uuid",
            "userId": "uuid",
            "eventType": "created",
            "fromStatus": null,
            "toStatus": "open",
            "observation": null,
            "createdAt": "2026-05-23T10:00:00"
          }
        ]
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
      "score": 2,
      "observation": "Observacao"
    }
  ],
  "correctiveActions": [
    {
      "questionId": "uuid",
      "employeeId": "uuid",
      "description": "Organizar e identificar os materiais da bancada",
      "deadlineType": "short",
      "deadlineDate": "2026-05-30"
    }
  ]
}
```

Regra:

- backend deve calcular `averageScore`;
- frontend nao deve enviar media como fonte de verdade.
- `correctiveActions` e opcional;
- acao corretiva em avaliacao so pode referenciar pergunta respondida com nota ate 3;
- a criacao da avaliacao, respostas e acoes corretivas deve ser atomica.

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
    "evaluationId": "uuid",
    "questionId": "uuid",
    "deadlineType": "short",
    "deadlineDate": "2026-05-30",
    "observation": "Resposta do responsavel",
    "proofImageUrl": "https://exemplo.com/prova.jpg",
    "status": "open",
    "events": [
      {
        "id": "uuid",
        "actionId": "uuid",
        "userId": "uuid",
        "eventType": "created",
        "fromStatus": null,
        "toStatus": "open",
        "observation": null,
        "createdAt": "2026-05-23T10:00:00"
      }
    ]
  }
]
```

### POST /api/actions/

Requer JWT e perfil `admin`, `manager` ou `inspector`.

### PUT /api/actions/:id

Permite atualizar dados da acao, observacao e evidencia.

Nao permite alterar `status`. Status deve ser alterado apenas pelos endpoints de ciclo de vida.

### POST /api/actions/:id/respond

Requer JWT. Permite resposta quando status atual for `open`, `in_progress` ou `rejected`.

Responsavel so pode responder acao atribuida a ele. `admin`, `manager` e `inspector` tambem podem responder.

Transicao:

```txt
open|in_progress|rejected -> answered
```

### POST /api/actions/:id/approve

Requer JWT e perfil `admin`, `manager` ou `inspector`.

Transicao:

```txt
answered -> approved
```

### POST /api/actions/:id/reject

Requer JWT e perfil `admin`, `manager` ou `inspector`.

Transicao:

```txt
answered -> rejected
```

### POST /api/actions/:id/reopen

Requer JWT e perfil `admin`, `manager` ou `inspector`.

Transicao:

```txt
rejected -> in_progress
```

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
