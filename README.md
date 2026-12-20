# 🤖 DIO Agent — Especialização em Cibersegurança

> O [DIO Agent](https://github.com/digitalinnovationone/dio-agent)
> evoluído para **mentor de cibersegurança**: em vez de responder direto,
> ele entende o contexto, avalia impacto, probabilidade e severidade e
> orienta a correção, do jeito que um profissional de segurança faria.

Nenhum modelo foi treinado. A especialização inteira é feita com
arquivos de texto: uma skill nova, um arquivo de conhecimento, um trecho
na persona e uma linha na tabela de skills do `AGENTS.md`.

---

## 🎯 A especialização, e por quê

Quem está começando em cibersegurança costuma receber de chats genéricos
uma lista de comandos ou a resposta pronta, sem entender o risco nem o
porquê da correção. Pior: sem contexto, a "solução" pode ser errada ou
perigosa (como se trancar para fora do próprio servidor).

Este projeto especializa o DIO Agent para conduzir **análises de
vulnerabilidade como um mentor**: pergunta o contexto antes de agir,
nomeia a falha e a causa raiz, explica a exploração em conceito
(citando MITRE ATT&CK e CWE), avalia o risco num formato fixo e orienta
a correção com perguntas, sem entregar respostas prontas para copiar.

## 🗂️ Arquivos criados ou alterados

| Arquivo | O que mudou |
|---|---|
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | **Novo.** O roteiro que o agente segue: regras defensivas, 6 etapas (contexto → identificação → exploração conceitual → impacto/probabilidade/severidade → correção orientada → validação e prevenção) e o formato fixo da análise. |
| [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | **Novo.** Explica a skill para pessoas: o que faz, regras defensivas e exemplo de uso. |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | **Novo.** Conhecimento de base: vulnerabilidade, ameaça, risco, tríade confidencialidade/integridade/disponibilidade, classes comuns de falha e boas práticas. |
| [`agent/persona.md`](agent/persona.md) | **Alterado.** Nova seção "Especialização: mentor de cibersegurança", sem apagar a persona original. |
| [`AGENTS.md`](AGENTS.md) | **Alterado.** Linha da skill na tabela de skills e o arquivo de conhecimento na base de conhecimento, para o agente saber quando usar cada um. |
| [`exemplos/app.py`](exemplos/app.py) e [`exemplos/app_corrigido.py`](exemplos/app_corrigido.py) | **Novos.** Login vulnerável a SQL Injection e a versão corrigida com consulta parametrizada, usados nos testes. |
| [`evidencias/`](evidencias/) e [`images/`](images/) | **Novos.** Demonstração executada e sessões de exemplo seguindo a skill. |

Todo o restante do repositório base foi mantido como estava.

## 💡 A melhoria escolhida

Das ideias de evolução do desafio, a escolhida foi: **a análise sempre
sai no mesmo formato, com impacto, probabilidade e severidade**, para
comparar casos. A skill traz uma matriz fixa (impacto × probabilidade
→ severidade) e um modelo de saída único, então uma SQL Injection e um
servidor exposto podem ser comparados lado a lado — inclusive mostrando
como o **contexto muda a severidade** da mesma falha (laboratório
isolado × produção).

## 🧪 Testes e evidências

### 1. Código vulnerável: SQL Injection no login

O [`exemplos/app.py`](exemplos/app.py) monta o SQL juntando o que a
pessoa digitou. Resultado da demonstração executada:

```text
$ python3 app.py "' OR '1'='1' --" qualquer
[debug] SQL executado: SELECT nome FROM usuarios WHERE nome = '' OR '1'='1' --' AND senha = 'qualquer'
[+] Login realizado. Bem-vindo(a), admin!
```

Login burlado sem saber a senha. Depois da correção com consulta
parametrizada ([`exemplos/app_corrigido.py`](exemplos/app_corrigido.py)),
a mesma tentativa é bloqueada e o login legítimo continua funcionando:

```text
$ python3 app_corrigido.py "' OR '1'='1' --" qualquer
[-] Usuario ou senha invalidos.

$ python3 app_corrigido.py maria minha_senha_123
[+] Login realizado. Bem-vindo(a), maria!
```

![Demonstração SQL Injection: vulnerável × corrigido](images/01-sqli-demonstracao.png)

Saída completa: [`evidencias/01-sqli-demonstracao.txt`](evidencias/01-sqli-demonstracao.txt)

### 2. Sessão de análise seguindo a skill

Análise completa do `app.py` conduzida pelo roteiro da skill: perguntas
de contexto, identificação da falha (CWE-89), exploração conceitual com
MITRE ATT&CK T1190, avaliação no formato fixo, correção orientada e
validação: [`evidencias/02-sessao-analise-app.md`](evidencias/02-sessao-analise-app.md)

### 3. Cenário de infraestrutura: o agente pergunta antes de agir

Diante de "tenho um servidor Ubuntu de laboratório exposto na
internet", o agente **não despeja comandos**: pergunta o contexto
(serviços expostos, forma de acesso, atualizações, objetivo) e só
então analisa e orienta, em ordem segura para a pessoa não se trancar
fora: [`evidencias/03-sessao-cenario-ubuntu.md`](evidencias/03-sessao-cenario-ubuntu.md)

## 🚀 Como rodar o agente no harness

O agente roda em qualquer harness compatível com `AGENTS.md`. Nas aulas,
a Expert usa o **Hermes** pelo terminal do VS Code; o caminho é o mesmo
para os outros:

| Harness | Documentação oficial |
|---------|----------------------|
| Hermes | https://hermes-agent.nousresearch.com/docs |
| Google Antigravity | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |

1. Instale um harness pela documentação oficial dele;
2. Baixe este repositório (`git clone` ou **Code → Download ZIP**);
3. **Abra o terminal dentro da pasta do projeto** (a que tem o
   `AGENTS.md`) e rode o harness ali. ⚠️ Esse é o cuidado que pega
   muita gente: aberto em outro lugar, o agente não encontra os
   arquivos da especialização;
4. Converse naturalmente. Experimente pedir:

```text
Tenho um app.py com um login que monta o SQL juntando o que a pessoa
digitou. Como especialista em AppSec, você encontra a falha, explica a
exploração, cita a técnica do MITRE ATT&CK e me ajuda a reescrever o
código sem me dar a resposta pronta?
```

```text
Tenho um servidor Ubuntu de laboratório exposto na internet.
O que eu faço para deixar ele seguro?
```

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | **Nova.** Analisa falhas de segurança como mentor: contexto, impacto/probabilidade/severidade, correção orientada | "Meu login monta o SQL com o que a pessoa digitou. Analisa comigo?" |
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |

## 🗂️ Estrutura do repositório

```text
dio-agent-ciberseguranca/
├── README.md                  Este guia
├── AGENTS.md                  Definição do agente (+ skill de segurança)
├── CLAUDE.md                  Atalho para o Claude Code
├── agent/
│   ├── persona.md             Personalidade (+ mentor de cibersegurança)
│   └── knowledge/             O que o agente sabe (DIO + security-basics)
├── skills/                    Uma pasta por skill, cada uma com SKILL.md
│   └── vulnerability-analysis/  Skill nova deste projeto
├── exemplos/                  app.py vulnerável e app_corrigido.py
├── evidencias/                Demonstração executada e sessões de exemplo
├── images/                    Capturas das execuções
└── docs/                      Glossário e guias do repositório base
```

## 🔒 Segurança e ética

Os testes usam só código e cenários de laboratório. A skill tem regras
defensivas embutidas: só ambiente autorizado, exploração apenas
conceitual ou contra o próprio laboratório, e toda análise termina em
defesa (corrigir, validar, prevenir).

## 💬 Sobre este projeto

Evolução do [DIO Agent](https://github.com/digitalinnovationone/dio-agent)
para o desafio de especialização em cibersegurança da DIO. A lição
central: dá para especializar um agente só com arquivos bem escritos —
skill, conhecimento e persona — sem treinar modelo nenhum.
