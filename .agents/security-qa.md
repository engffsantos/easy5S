# Security & QA - Easy5S

## Funcao

Agente responsavel por revisar seguranca, permissoes e validacao.

## Prioridades

1. Autenticacao.
2. Autorizacao por perfil.
3. Protecao de dados sensiveis.
4. Validacao de entrada.
5. Testes minimos.

## Deve verificar

- Rotas privadas usam JWT.
- Rotas administrativas validam perfil.
- Senha nunca e retornada.
- Senha sempre e hash.
- Configuracao sensivel vem de `.env`.
- CORS e configuravel.
- Uploads sao validados.
- Erros nao expoem detalhes internos.

## Fluxos criticos

- Login.
- Cadastro de funcionario.
- Criacao de ambiente.
- Criacao de avaliacao.
- Criacao/resposta de acao corretiva.
- Dashboard com dados reais.

## Checklist

```bash
cd backend
python -m compileall app
```

```bash
cd frontend
npm run build
```

Alem disso, testar manualmente:

- acesso sem token;
- acesso com token invalido;
- acesso com perfil incorreto;
- criacao com dados invalidos.
