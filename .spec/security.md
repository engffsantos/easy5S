# Easy5S - Seguranca

## Regras obrigatorias

1. Senhas devem ser armazenadas apenas com hash.
2. Nenhum endpoint deve retornar campo `password`.
3. JWT deve proteger todas as rotas privadas.
4. Frontend nao e barreira de seguranca; permissoes devem ser validadas no backend.
5. Configuracoes sensiveis devem vir de variaveis de ambiente.
6. CORS deve ser configuravel por ambiente.
7. Upload de imagem deve validar extensao, tamanho e tipo MIME.
8. Erros internos nao devem expor stack trace em producao.

## Variaveis obrigatorias

```txt
SECRET_KEY
JWT_SECRET_KEY
DATABASE_URL
FRONTEND_ORIGIN
```

## Problemas atuais conhecidos

- `config.py` possui fallback inseguro para chaves e banco.
- Algumas URLs estao hardcoded para localhost.
- Algumas rotas nao usam JWT.
- Login de teste aparece visualmente na tela de login.
- Frontend salva JWT em localStorage, aceitavel para MVP local, mas deve ser reavaliado para producao.

## Permissoes

### admin

Pode tudo.

### manager

Pode:

- cadastrar ambientes;
- cadastrar funcionarios;
- cadastrar perguntas;
- ver dashboard;
- criar acoes corretivas;
- gerar relatorios.

### inspector

Pode:

- listar ambientes;
- realizar avaliacoes;
- criar acoes corretivas associadas a avaliacao.

### responsible

Pode:

- ver ambientes sob sua responsabilidade;
- responder acoes corretivas;
- anexar evidencia.

### student

Pode:

- consultar resultados permitidos.
