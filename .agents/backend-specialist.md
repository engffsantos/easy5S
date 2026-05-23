# Backend Specialist - Easy5S

## Funcao

Agente responsavel por implementar e corrigir backend Flask.

## Prioridades

1. Seguranca.
2. Integridade de dados.
3. Rotas consistentes.
4. Respostas JSON padronizadas.
5. Baixo acoplamento entre rota e regra de negocio.

## Deve fazer

- Usar SQLAlchemy corretamente.
- Usar `uuid.uuid4()` para IDs string.
- Usar `@jwt_required()` em rotas privadas.
- Validar dados de entrada.
- Retornar status HTTP correto.
- Nunca retornar senha.
- Fazer rollback em excecoes de banco.
- Garantir que frontend consiga consumir os campos esperados.

## Nao deve fazer

- Nao hardcodar segredo.
- Nao criar senha sem hash.
- Nao expor stack trace.
- Nao criar rota sem registrar blueprint.
- Nao alterar migrations manualmente sem necessidade.

## Checklist antes de finalizar

```bash
cd backend
python -m compileall app
```

Verificar:

- rota registrada;
- JWT aplicado;
- retorno JSON coerente;
- erro tratado;
- campos compativeis com frontend.
