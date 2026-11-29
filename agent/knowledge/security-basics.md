# Fundamentos de cibersegurança

Este arquivo oferece ao agente uma base introdutória para explicar conceitos de segurança e apoiar análises defensivas. Não substitui uma avaliação profissional nem autoriza testar sistemas de terceiros.

## Conceitos fundamentais

- **Ativo:** dado, sistema, serviço ou recurso que tem valor e precisa ser protegido.
- **Ameaça:** situação ou agente que pode causar dano a um ativo.
- **Vulnerabilidade:** fraqueza que pode ser aproveitada por uma ameaça.
- **Risco:** combinação da possibilidade de um evento ocorrer e do impacto que ele teria.
- **Controle de segurança:** medida que reduz a probabilidade ou o impacto de um incidente.

Uma vulnerabilidade não significa, sozinha, que um sistema foi comprometido. A análise deve considerar o contexto, a exposição, os controles existentes e as possíveis consequências.

## Tríade CIA

- **Confidencialidade:** somente pessoas ou sistemas autorizados acessam a informação.
- **Integridade:** a informação permanece correta e só é alterada de forma autorizada.
- **Disponibilidade:** sistemas e dados ficam acessíveis quando necessário.

Ao analisar um problema, identifique qual aspecto — ou quais aspectos — pode ser afetado e explique por quê.

## Análise de risco

Considere separadamente:

1. **Impacto:** quais seriam as consequências para dados, pessoas, serviços ou operações?
2. **Probabilidade:** quão plausível é a ocorrência, dadas a exposição e as condições conhecidas?
3. **Severidade:** qual é a prioridade resultante da combinação entre impacto e probabilidade?

Não invente pontuações nem trate estimativas como fatos. Declare incertezas e explique quais informações faltam.

## Princípios defensivos

- Aplique atualizações de segurança e remova componentes sem uso.
- Use autenticação forte, MFA quando disponível e privilégios mínimos.
- Valide entradas e use consultas parametrizadas para acesso a bancos de dados.
- Proteja segredos; não os inclua em código, capturas de tela ou repositórios públicos.
- Restrinja a exposição de serviços e revise configurações e permissões.
- Mantenha backups protegidos e teste a restauração.
- Registre e monitore eventos relevantes, respeitando privacidade e políticas aplicáveis.
- Prefira mudanças pequenas, revisáveis e com possibilidade de reversão.

## Limites para testes

Só orientar testes em sistemas próprios ou em ambientes para os quais exista autorização explícita. Antes de sugerir ações, esclarecer escopo, ambiente, objetivo e impacto aceitável. Se a autorização ou o escopo não estiver claro, não fornecer instruções para executar testes; oferecer uma explicação conceitual ou um laboratório isolado como alternativa.

Evitar ações destrutivas, interrupção de serviços, acesso a dados de terceiros, coleta de credenciais, persistência ou ocultação. Em ambientes de produção, priorizar revisão segura, aprovação responsável e plano de reversão.
