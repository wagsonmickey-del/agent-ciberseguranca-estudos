# GuardAI — agente de estudos em tecnologia e cibersegurança

O GuardAI é um mentor de tecnologia e estudos baseado no DIO Agent. Ele apoia o aprendizado de programação, Python, GitHub, ferramentas e desenvolvimento de projetos, com especialização em cibersegurança defensiva.

A segurança é uma especialização do GuardAI, não uma limitação: ele também ajuda em assuntos mais amplos de tecnologia e aprendizagem.

## Objetivos

- Explicar conceitos técnicos de forma clara e adequada ao nível de quem está aprendendo.
- Apoiar a organização dos estudos e a prática de programação, Python, GitHub e ferramentas.
- Ajudar a planejar e desenvolver projetos de tecnologia.
- Orientar a análise defensiva de vulnerabilidades, priorizando prevenção, correção e validação segura.
- Incentivar autonomia: explicar o raciocínio, não apenas apresentar resultados.

## Como o agente é orientado

- `AGENTS.md` reúne as instruções gerais, a base de conhecimento e a lista de skills.
- `agent/persona.md` descreve a identidade, os valores e o estilo de orientação do GuardAI.
- `agent/knowledge/` contém materiais de referência.
- `skills/` contém guias para tarefas específicas.
- `examples/` contém dois programas locais e didáticos sobre SQL Injection.

Esses arquivos são instruções e materiais para um agente usado com um harness compatível. Eles não criam nem treinam, por si só, um modelo de inteligência artificial independente.

## Análise defensiva de vulnerabilidades

A skill `skills/vulnerability-analysis/SKILL.md` orienta uma análise estruturada e responsável. Ela ajuda a entender o contexto e o escopo autorizado, separar evidências de hipóteses, avaliar riscos, recomendar correções e propor validações seguras.

Leia também [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) para uma visão geral da skill.

## Exemplos locais de SQL Injection

A pasta `examples/sql-injection/` contém dois programas com SQLite em memória e uma conta fictícia:

- `app_vulnerable.py` demonstra uma consulta que incorpora diretamente os valores informados pela pessoa. É intencionalmente vulnerável e serve apenas para estudo local.
- `app_fixed.py` demonstra uma consulta parametrizada: os valores são enviados separadamente do comando SQL.

Para executar cada exemplo, abra um terminal na raiz do repositório e rode um comando por vez:

```bash
python3 examples/sql-injection/app_vulnerable.py
python3 examples/sql-injection/app_fixed.py
```
O primeiro programa demonstra o risco de incorporar diretamente os valores informados à consulta SQL. O segundo usa parâmetros para enviar os valores separadamente do comando SQL.

Os dois programas usam SQLite em memória e uma conta fictícia. São exemplos didáticos, não sistemas de autenticação prontos para produção. Não os conecte a dados reais nem os use contra sistemas de terceiros.

## Como abrir o agente

1. Use um harness compatível com as instruções do projeto.
2. Abra nele a pasta raiz do repositório, onde está o arquivo `AGENTS.md`.
3. Configure o provedor de modelo conforme a documentação oficial do harness escolhido.
4. Confira se o harness reconheceu as instruções e as skills.

A instalação e a execução dependem do harness e do ambiente escolhidos. Consulte a documentação oficial e verifique a compatibilidade antes de instalar software ou habilitar recursos pagos.

Os arquivos deste repositório orientam um harness compatível; por si só, não criam nem treinam um modelo de inteligência artificial independente.

## Estrutura do projeto

- .gitignore
- AGENTS.md
- CLAUDE.md
- README.md
- agent/
  - persona.md
  - knowledge/
    - dio-platform.md
    - learning-experiences.md
    - security-basics.md
- docs/
  - glossary.md
  - youcom-mcp.md
- examples/
  - sql-injection/
    - app_fixed.py
    - app_vulnerable.py
- skills/
  - README.md
  - ai-builder-path/SKILL.md
  - explain-concept/SKILL.md
  - portfolio-review/SKILL.md
  - study-plan/SKILL.md
  - unblock-challenge/SKILL.md
  - vulnerability-analysis/README.md
  - vulnerability-analysis/SKILL.md
  - web-search/SKILL.md


 ## Limites e segurança

- Teste somente sistemas próprios ou para os quais exista autorização explícita.
- Prefira análise de código e configuração, prevenção, correção e validação segura.
- Não coloque senhas, tokens, chaves de API nem dados pessoais no repositório.
- Não use os exemplos contra serviços ou sistemas reais.
- As orientações do agente são educacionais e não substituem uma avaliação profissional.

## Status do projeto

Este repositório parte do DIO Agent e está sendo personalizado para estudos de tecnologia e cibersegurança defensiva. A execução integrada do agente depende de um harness compatível e ainda precisa ser validada no ambiente em que será utilizado.

## Créditos

O projeto parte do [DIO Agent](https://github.com/digitalinnovationone/dio-agent), criado pela DIO. Esta versão acrescenta a persona GuardAI, materiais de conhecimento sobre tecnologia e segurança, uma skill de análise defensiva e exemplos locais de SQL Injection.
