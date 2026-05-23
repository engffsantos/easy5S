# Proposta - Estabilizar nucleo do Easy5S

## Problema

O projeto possui uma boa base inicial, mas ainda tem inconsistencias entre documentacao e implementacao. Existem chamadas no frontend para endpoints ainda nao implementados, dashboard com dados aleatorios, URLs hardcoded e rotas sem autenticacao.

## Objetivo

Transformar o projeto em um MVP funcional e coerente, com fluxo completo:

```txt
login -> cadastro de funcionarios -> cadastro de ambientes -> perguntas -> avaliacoes -> dashboard real -> acoes corretivas
```

## Escopo

Inclui:

- corrigir configuracao de ambiente;
- centralizar cliente Axios;
- proteger rotas sensiveis;
- implementar endpoints de perguntas;
- implementar endpoints de avaliacoes;
- implementar resumo real do dashboard;
- corrigir formulario de avaliacao;
- remover dados mockados;
- corrigir criacao de relacionamento ambiente-funcionario.

Nao inclui:

- PDF;
- Excel;
- app mobile;
- IA;
- notificacoes;
- multiempresa avancado.
