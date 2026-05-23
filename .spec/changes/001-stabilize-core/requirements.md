# Requisitos - Estabilizar nucleo

## R1 - Configuracao segura

O backend deve carregar `SECRET_KEY`, `JWT_SECRET_KEY`, `DATABASE_URL` e `FRONTEND_ORIGIN` por variaveis de ambiente.

## R2 - API centralizada no frontend

O frontend deve usar um unico arquivo `src/services/api.js` para chamadas HTTP.

## R3 - Ambientes protegidos

Rotas de ambientes devem exigir JWT.

## R4 - Perguntas 5S

A API deve permitir listar perguntas.

## R5 - Avaliacoes

A API deve permitir criar e listar avaliacoes com respostas.

## R6 - Media calculada no backend

A media de avaliacao deve ser calculada pelo backend.

## R7 - Dashboard real

Dashboard deve consumir dados reais da API, sem `Math.random()`.

## R8 - Acoes corretivas

A API deve listar acoes corretivas e estar preparada para criacao e atualizacao.

## R9 - Formulario de avaliacao

O formulario nao deve apagar a nota quando o usuario digitar observacao.

## R10 - Build valido

Backend deve compilar e frontend deve gerar build.
