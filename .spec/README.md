# Especificacoes - Easy5S

Esta pasta guarda a verdade versionada do produto e das mudancas planejadas.

## Arquivos principais

- `project.md`: objetivo, usuarios, funcionalidades e escopo.
- `architecture.md`: arquitetura esperada e decisoes tecnicas atuais.
- `domain-model.md`: entidades, campos e regras de dominio.
- `api-contract.md`: contratos de request/response da API.
- `frontend-contract.md`: contratos de telas, integracao e cliente HTTP.
- `security.md`: regras de seguranca, permissoes e riscos conhecidos.
- `testing.md`: validacoes minimas e testes manuais.

## Mudancas

Mudancas ficam em:

```txt
.spec/changes/
```

Cada mudanca deve ter, quando aplicavel:

- `proposal.md`;
- `requirements.md`;
- `scenarios.md`;
- `design.md`;
- `tasks.md`.

## Mudanca inicial

O ponto de partida recomendado e:

```txt
.spec/changes/001-stabilize-core/tasks.md
```
