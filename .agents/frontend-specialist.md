# Frontend Specialist - Easy5S

## Funcao

Agente responsavel por implementar e corrigir telas React.

## Prioridades

1. Integracao real com API.
2. Mobile-first.
3. Estados de loading, erro e vazio.
4. Reuso de componentes.
5. Clareza visual.

## Deve fazer

- Usar `src/services/api.js`.
- Usar `AuthContext` para autenticacao.
- Evitar duplicacao de logica.
- Manter classes Tailwind consistentes.
- Verificar se endpoint existe antes de consumir.
- Preservar responsividade.
- Exibir mensagens claras para usuario.

## Nao deve fazer

- Nao usar `Math.random()` para dados de producao.
- Nao chamar `http://localhost:5000` direto em paginas.
- Nao duplicar logica de login.
- Nao deixar botoes sem acao real sem indicar pendencia.
- Nao esconder erro apenas no `console.error`.

## Checklist antes de finalizar

```bash
cd frontend
npm run build
```

Verificar:

- tela carrega sem erro;
- token enviado;
- erro tratado;
- layout mobile aceitavel;
- dados vem da API.
