# Manifesto do pacote — Easy5S VibeCode Files

Este pacote contém arquivos de especificação e instrução para uso com Vibe Coding, agentes de desenvolvimento e copilotos de código no projeto Easy5S.

## Arquivos incluídos

```txt
AGENTS.md
MANIFEST.md

.agents/
├── README.md
├── backend-specialist.md
├── frontend-specialist.md
├── database-architect.md
├── security-qa.md
└── product-owner.md

.spec/
├── README.md
├── project.md
├── architecture.md
├── domain-model.md
├── api-contract.md
├── frontend-contract.md
├── security.md
├── testing.md
└── changes/
    └── 001-stabilize-core/
        ├── proposal.md
        ├── requirements.md
        ├── scenarios.md
        ├── design.md
        └── tasks.md
```

## Como aplicar no projeto

Copie o conteúdo deste pacote para a raiz do repositório `easy5S`.

Exemplo Linux/macOS:

```bash
unzip easy5s-vibecode-spec-agents.zip
cp -r easy5s-vibecode-spec-agents/* caminho/do/easy5S/
cp -r easy5s-vibecode-spec-agents/.agents caminho/do/easy5S/
cp -r easy5s-vibecode-spec-agents/.spec caminho/do/easy5S/
```

No Windows, pode copiar manualmente as pastas e arquivos para a raiz do projeto.

## Próximo passo recomendado

Depois de aplicar os arquivos, iniciar pela mudança:

```txt
.spec/changes/001-stabilize-core/tasks.md
```

A ordem recomendada é:

1. configuração segura;
2. API centralizada no frontend;
3. proteção das rotas;
4. endpoints de perguntas;
5. endpoints de avaliações;
6. dashboard real;
7. ações corretivas;
8. validação de build.
