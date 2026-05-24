# Easy5S - Modelo de Dominio

## User

Representa funcionario, gestor, inspetor, administrador, responsavel ou aluno.

Campos minimos:

```txt
id
name
email
password
role
```

Regras:

- `email` deve ser unico.
- `password` deve ser hash.
- `role` deve seguir lista controlada.

Papeis validos:

```txt
admin
manager
inspector
responsible
student
```

## Environment

Representa ambiente fisico avaliado.

Campos minimos:

```txt
id
name
type
block
description
status
```

Tipos sugeridos:

```txt
classroom
laboratory
office
workshop
production
warehouse
other
```

Status sugeridos:

```txt
active
inactive
maintenance
```

## EnvironmentEmployee

Associacao entre ambiente e responsavel.

Campos minimos:

```txt
id
environment_id
employee_id
```

Regras:

- deve possuir `id`;
- deve apontar para ambiente existente;
- deve apontar para usuario existente;
- idealmente evitar duplicidade de mesmo funcionario no mesmo ambiente.

## Question

Pergunta de avaliacao 5S.

Campos minimos:

```txt
id
text
pillar
environment_type
block
environment_id
is_active
```

Campos `environment_type`, `block` e `environment_id` podem ser opcionais para permitir perguntas gerais.

Pilares validos:

```txt
seiri
seiton
seiso
seiketsu
shitsuke
```

Labels em portugues:

```txt
seiri: Utilizacao
seiton: Organizacao
seiso: Limpeza
seiketsu: Padronizacao
shitsuke: Disciplina
```

## Evaluation

Avaliacao realizada em um ambiente.

Campos minimos:

```txt
id
environment_id
inspector_id
date
average_score
status
```

Status validos:

```txt
draft
completed
cancelled
```

## Answer

Resposta de uma pergunta dentro de uma avaliacao.

Campos minimos:

```txt
id
evaluation_id
question_id
score
observation
```

Regras:

- `score` deve estar entre 0 e 5.
- `observation` e opcional.
- resposta pertence a uma avaliacao.

## CorrectiveAction

Acao corretiva aberta a partir de avaliacao ou manualmente.

Campos minimos:

```txt
id
environment_id
employee_id
evaluation_id
question_id
description
deadline_type
deadline_date
observation
proof_image_url
status
```

Tipos de prazo:

```txt
short
medium
long
```

Status:

```txt
open
in_progress
answered
approved
rejected
overdue
closed
```

Regras:

- responsavel deve responder dentro do prazo;
- resposta deve aceitar observacao;
- quando aplicavel, deve aceitar imagem de comprovacao;
- gestor ou inspetor deve poder aprovar ou rejeitar.
- acao criada por avaliacao deve apontar para pergunta respondida com nota ate 3.
- alteracao de status deve respeitar o ciclo `open|in_progress|rejected -> answered -> approved|rejected`.
- reabertura so deve ocorrer de `rejected` para `in_progress`.

## CorrectiveActionEvent

Historico auditavel de eventos de uma acao corretiva.

Campos minimos:

```txt
id
action_id
user_id
event_type
from_status
to_status
observation
created_at
```

Tipos de evento:

```txt
created
answered
approved
rejected
reopened
```

Regras:

- toda criacao de acao corretiva deve registrar evento `created`;
- toda resposta deve registrar evento `answered`;
- toda aprovacao, rejeicao ou reabertura deve registrar evento correspondente;
- eventos nao devem ser apagados em fluxo normal do produto.
