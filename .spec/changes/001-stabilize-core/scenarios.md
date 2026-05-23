# Cenarios - Estabilizar nucleo

## Cenario 1 - Login valido

Dado um usuario cadastrado
Quando informar email e senha corretos
Entao o sistema deve retornar JWT e dados basicos do usuario.

## Cenario 2 - Login invalido

Dado um usuario cadastrado
Quando informar senha incorreta
Entao o sistema deve retornar erro 401.

## Cenario 3 - Listar ambientes

Dado um usuario autenticado
Quando acessar `/api/environments/`
Entao deve receber a lista de ambientes.

## Cenario 4 - Criar ambiente

Dado um gestor autenticado
Quando enviar nome, tipo, bloco, descricao e responsaveis
Entao o ambiente deve ser salvo com os responsaveis associados.

## Cenario 5 - Listar perguntas

Dado um inspetor autenticado
Quando iniciar nova avaliacao
Entao o frontend deve carregar perguntas reais da API.

## Cenario 6 - Criar avaliacao

Dado um inspetor autenticado
Quando responder perguntas com notas de 0 a 5
Entao a avaliacao deve ser salva com respostas e media calculada.

## Cenario 7 - Dashboard

Dado avaliacoes ja cadastradas
Quando abrir o dashboard
Entao os graficos e cards devem refletir dados reais.

## Cenario 8 - Acao corretiva

Dado uma acao corretiva aberta
Quando o responsavel responder com observacao e imagem
Entao o status deve mudar para `answered`.
