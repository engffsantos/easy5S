# Design tecnico - Estabilizar nucleo

## Backend

### Criar rotas

```txt
backend/app/routes/questions.py
backend/app/routes/evaluations.py
backend/app/routes/dashboard.py
```

### Registrar blueprints

Em `backend/app/__init__.py`:

```python
from app.routes.questions import questions_bp
app.register_blueprint(questions_bp)

from app.routes.evaluations import evaluations_bp
app.register_blueprint(evaluations_bp)

from app.routes.dashboard import dashboard_bp
app.register_blueprint(dashboard_bp)
```

### Corrigir ambiente-funcionario

Ao criar `EnvironmentEmployee`, sempre gerar `id`.

### Proteger rotas

Aplicar `@jwt_required()` em:

```txt
/api/environments/
/api/questions/
/api/evaluations/
/api/actions/
/api/employees/
```

## Frontend

### Criar cliente API

Arquivo:

```txt
frontend/src/services/api.js
```

Responsavel por:

- definir `baseURL`;
- anexar JWT;
- tratar erro 401 futuramente.

### Substituir Axios direto

Trocar chamadas diretas por:

```js
api.get('/environments/')
api.post('/login', data)
```

### Dashboard

Remover:

```js
Math.random()
```

Consumir:

```txt
GET /api/dashboard/summary
```

### Login

Usar `AuthContext.login()` dentro de `Login.jsx`.

### EvaluationForm

Separar atualizacao de nota e observacao para nao sobrescrever valores.
