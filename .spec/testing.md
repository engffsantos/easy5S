# Easy5S - Plano de Testes

## Validacoes minimas por tarefa

### Backend

Executar:

```bash
cd backend
python -m compileall app
```

Quando houver testes:

```bash
pytest
```

### Frontend

Executar:

```bash
cd frontend
npm run build
```

## Testes manuais obrigatorios

### Login

- usuario existente consegue logar;
- senha incorreta retorna erro;
- token e salvo;
- logout remove token.

### Ambientes

- listar ambientes;
- criar ambiente;
- associar responsavel;
- filtrar por tipo;
- filtrar por bloco.

### Funcionarios

- listar funcionarios;
- criar funcionario;
- bloquear email duplicado;
- editar funcionario.

### Perguntas

- listar perguntas;
- criar pergunta;
- filtrar por pilar;
- desativar pergunta.

### Avaliacoes

- selecionar ambiente;
- carregar perguntas;
- responder notas de 0 a 5;
- adicionar observacoes;
- salvar avaliacao;
- calcular media no backend;
- listar avaliacao salva.

### Dashboard

- nao usar `Math.random()`;
- exibir total de ambientes;
- exibir total de avaliacoes;
- exibir media real;
- exibir pontuacao por ambiente;
- exibir pontuacao por pilar.

### Acoes corretivas

- criar acao;
- listar acao;
- responder acao;
- anexar comprovacao;
- aprovar ou rejeitar acao;
- identificar acoes vencidas.
