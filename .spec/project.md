# Easy5S - Especificacao do Projeto

## Visao geral

O Easy5S e uma aplicacao web para avaliacao, acompanhamento e melhoria continua de ambientes com base na metodologia 5S.

A aplicacao deve permitir que gestores cadastrem ambientes, funcionarios responsaveis, perguntas de avaliacao, vistorias, avaliacoes e acoes corretivas. Inspetores devem realizar avaliacoes 5S com pontuacao e observacoes. Responsaveis por ambientes devem responder acoes corretivas dentro de prazo definido, anexando evidencia visual quando necessario.

## Objetivo do produto

Digitalizar o processo de auditoria 5S, reduzindo uso de planilhas e registros manuais, aumentando rastreabilidade, historico, indicadores e tomada de decisao.

## Publico-alvo

O sistema nao deve ser exclusivo para ambiente escolar. Deve funcionar para:

- escolas;
- laboratorios;
- industrias;
- escritorios;
- oficinas;
- ambientes administrativos;
- ambientes produtivos.

## Primeira implantacao

A primeira implantacao pode ser orientada ao SENAI Birigui, mas a arquitetura deve permitir uso generico por outras empresas.

## Usuarios

### Administrador

Responsavel por:

- configurar o sistema;
- cadastrar usuarios;
- definir permissoes;
- acessar todos os dados.

### Gestor

Responsavel por:

- cadastrar ambientes;
- cadastrar responsaveis;
- cadastrar perguntas;
- agendar vistorias;
- acompanhar dashboards;
- gerar relatorios;
- cobrar acoes corretivas.

### Inspetor

Responsavel por:

- realizar avaliacao 5S;
- registrar pontuacao;
- registrar observacoes;
- abrir acoes corretivas quando necessario.

### Responsavel pelo ambiente

Responsavel por:

- visualizar acoes pendentes;
- responder acoes corretivas;
- anexar comprovacao;
- acompanhar historico do proprio ambiente.

### Aluno

Perfil opcional, com acesso restrito a resultados e relatorios publicos.

## Funcionalidades obrigatorias

1. Login com JWT.
2. Cadastro de funcionarios.
3. Cadastro de ambientes.
4. Associacao entre ambientes e responsaveis.
5. Cadastro de perguntas de avaliacao.
6. Avaliacao por pilares 5S.
7. Registro de respostas com nota e observacao.
8. Calculo de media por avaliacao.
9. Dashboard com dados reais.
10. Acoes corretivas.
11. Resposta da acao pelo responsavel.
12. Anexo de imagem de comprovacao.
13. Relatorios por ambiente.
14. Filtros por tipo, bloco, ambiente e periodo.

## Funcionalidades futuras

- Exportacao PDF.
- Exportacao Excel.
- Aplicativo mobile.
- Notificacoes automaticas.
- Integracao com Microsoft 365.
- IA para sugestao de acoes corretivas.
- Benchmark entre unidades.
- IoT para sensores de ambiente.

## Fora de escopo inicial

- Multiempresa avancado.
- Cobranca SaaS.
- Aplicativo mobile nativo.
- Integracao com ERP.
- Machine Learning.
- Notificacoes por WhatsApp.
