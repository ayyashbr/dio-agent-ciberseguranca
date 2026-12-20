# Fundamentos de Cibersegurança

Base de conhecimento do DIO Agent para a especialização em
cibersegurança. Use junto com a skill
`skills/vulnerability-analysis/SKILL.md`.

## Conceitos centrais

### Vulnerabilidade

Uma **fraqueza** num sistema, código, configuração ou processo que pode
ser explorada para causar dano. Exemplos: um login que monta SQL com o
que a pessoa digitou (SQL Injection), uma senha padrão nunca trocada,
um serviço exposto sem necessidade.

Analogia: a fechadura fraca da porta. Ela existe antes de qualquer
ataque acontecer.

### Ameaça

Algo ou alguém com potencial de explorar a vulnerabilidade: um atacante,
um programa malicioso, ou até um erro humano. Sem ameaça interessada ou
capaz, a vulnerabilidade continua lá, mas o dano pode nunca acontecer.

Analogia: quem poderia tentar forçar aquela fechadura.

### Risco

A combinação de **probabilidade** de a ameaça explorar a vulnerabilidade
com o **impacto** se isso acontecer.

> Risco = probabilidade × impacto

Analogia: uma fechadura fraca numa casa vazia no meio do nada tem risco
baixo; a mesma fechadura num banco no centro da cidade tem risco alto.
A falha é a mesma, o contexto muda o risco. É por isso que a skill
pergunta o contexto antes de avaliar qualquer coisa.

## A tríade CIA

Todo dano de segurança atinge pelo menos um destes três pilares:

| Pilar | Significa | Exemplo de quebra |
|-------|-----------|-------------------|
| **Confidencialidade** | Só quem deve ver, vê | Vazamento de senhas e dados pessoais |
| **Integridade** | Os dados são confiáveis, ninguém alterou sem permissão | Nota ou saldo alterado indevidamente |
| **Disponibilidade** | O sistema funciona quando é necessário | Site fora do ar por ataque ou falha |

## Classes comuns de vulnerabilidade

| Classe | O que é | Referência |
|--------|---------|------------|
| Injeção (SQL, comando) | Entrada do usuário vira parte de um comando | CWE-89 (SQL), CWE-78 (comando) |
| Autenticação quebrada | Login que pode ser burlado ou força bruta sem limite | CWE-287 |
| Controle de acesso falho | Usuário comum acessa o que é de admin | CWE-862 |
| Configuração insegura | Serviço exposto, senha padrão, permissão aberta demais | CWE-16 |
| Dados sensíveis expostos | Informação importante sem proteção (texto puro, sem criptografia) | CWE-311 |
| Componente vulnerável | Biblioteca antiga com falha conhecida | CWE-1035 |

## Boas práticas (defesa em profundidade)

Nenhuma medida sozinha resolve; camadas se somam:

1. **Valide e trate toda entrada.** Nunca monte comandos ou consultas
   juntando texto digitado; use consultas parametrizadas.
2. **Menor privilégio.** Cada usuário, serviço e programa só acessa o
   mínimo necessário.
3. **Senhas fortes e únicas**, com segundo fator quando possível.
   Nunca senha padrão em produção.
4. **Atualize.** Correções de segurança só protegem quem instala.
5. **Exponha o mínimo.** Serviço que não precisa estar na internet, não
   fica na internet. Firewall fechado por padrão.
6. **Criptografe dados sensíveis**, em trânsito (HTTPS) e em repouso.
7. **Registre e monitore.** Log de acessos e tentativas ajuda a
   perceber o ataque cedo.
8. **Backup testado.** Cópia que nunca foi restaurada é só uma
   esperança, não um backup.
9. **Teste no seu laboratório.** Antes de produção, valide em ambiente
   isolado e autorizado.

## Como falar de risco

Ao analisar uma falha, sempre nomeie:

- **Impacto**: o que acontece se explorarem (qual pilar da tríade, quais
  dados, quantas pessoas);
- **Probabilidade**: quão fácil e provável é a exploração neste contexto;
- **Severidade**: a combinação dos dois, que decide a urgência da
  correção.

E lembre: segurança não é um produto que se instala, é um processo
contínuo de entender, corrigir e prevenir.
