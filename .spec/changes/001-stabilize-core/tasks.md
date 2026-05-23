# Tarefas - Estabilizar nucleo

## 1. Configuracao

- [ ] Criar `.env.example` no backend.
- [ ] Ajustar `backend/app/config.py` para exigir variaveis de ambiente.
- [ ] Adicionar `FRONTEND_ORIGIN`.
- [ ] Remover fallback inseguro de chaves.

## 2. API frontend

- [ ] Criar `frontend/src/services/api.js`.
- [ ] Substituir chamadas diretas de `axios` no `AuthContext`.
- [ ] Substituir chamadas diretas em `Login.jsx`.
- [ ] Substituir chamadas diretas em `Dashboard.jsx`.
- [ ] Substituir chamadas diretas em `Environments.jsx`.
- [ ] Substituir chamadas diretas em `Evaluations.jsx`.
- [ ] Substituir chamadas diretas em `EvaluationForm.jsx`.

## 3. Backend - ambientes

- [ ] Aplicar `@jwt_required()` em listagem de ambientes.
- [ ] Aplicar `@jwt_required()` em criacao de ambientes.
- [ ] Validar papel `admin` ou `manager` para criar ambiente.
- [ ] Corrigir retorno do ambiente criado.
- [ ] Implementar edicao de ambiente.
- [ ] Implementar exclusao logica ou fisica de ambiente.

## 4. Backend - perguntas

- [ ] Criar `routes/questions.py`.
- [ ] Implementar `GET /api/questions/`.
- [ ] Implementar `POST /api/questions/`.
- [ ] Implementar `PUT /api/questions/:id`.
- [ ] Implementar `DELETE /api/questions/:id` ou desativacao.

## 5. Backend - avaliacoes

- [ ] Criar `routes/evaluations.py`.
- [ ] Implementar `GET /api/evaluations/`.
- [ ] Implementar `GET /api/evaluations/:id`.
- [ ] Implementar `POST /api/evaluations/`.
- [ ] Salvar respostas em `answers`.
- [ ] Calcular `average_score` no backend.
- [ ] Validar score entre 0 e 5.

## 6. Backend - dashboard

- [ ] Criar `routes/dashboard.py`.
- [ ] Implementar `GET /api/dashboard/summary`.
- [ ] Calcular total de ambientes.
- [ ] Calcular total de avaliacoes.
- [ ] Calcular avaliacoes dos ultimos 30 dias.
- [ ] Calcular media geral.
- [ ] Calcular media por ambiente.
- [ ] Calcular media por pilar.

## 7. Backend - acoes corretivas

- [ ] Expandir `GET /api/actions/`.
- [ ] Implementar `POST /api/actions/`.
- [ ] Implementar `PUT /api/actions/:id`.
- [ ] Permitir resposta do responsavel.
- [ ] Preparar campo de imagem.

## 8. Frontend - avaliacao

- [ ] Corrigir bug de observacao apagando nota.
- [ ] Bloquear envio sem ambiente.
- [ ] Bloquear envio sem respostas.
- [ ] Exibir erro amigavel.
- [ ] Exibir loading.

## 9. Frontend - dashboard

- [ ] Consumir `/api/dashboard/summary`.
- [ ] Remover dados aleatorios.
- [ ] Tratar tela sem avaliacoes.
- [ ] Tratar erro de API.

## 10. Validacao

- [ ] Rodar `python -m compileall app`.
- [ ] Rodar `npm run build`.
- [ ] Testar login manualmente.
- [ ] Testar criacao de ambiente.
- [ ] Testar criacao de avaliacao.
- [ ] Testar dashboard real.
