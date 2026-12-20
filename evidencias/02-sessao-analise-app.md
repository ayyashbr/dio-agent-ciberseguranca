# Sessão de exemplo: análise do `app.py` seguindo a skill

Sessão conduzida pelo roteiro de
`skills/vulnerability-analysis/SKILL.md`, analisando o login de
[`exemplos/app.py`](../exemplos/app.py). A demonstração executada está
em [`01-sqli-demonstracao.txt`](01-sqli-demonstracao.txt).

---

**Estudante:** Tenho um `app.py` com um login que monta o SQL juntando o
que a pessoa digitou. Como especialista em AppSec, você encontra a
falha, explica a exploração, cita a técnica do MITRE ATT&CK e me ajuda a
reescrever o código sem me dar a resposta pronta?

**DIO Agent (Etapa 1 — contexto):** Consigo sim, e a gente faz isso
junto. Antes de olhar o código, me conta: esse login roda onde hoje —
num laboratório isolado seu, ou já está num sistema que outras pessoas
usam? E o que ele protege: que dados estão atrás desse login?

**Estudante:** Por enquanto é laboratório, só eu uso. Mas a ideia é um
dia virar um sistema de verdade com usuários reais.

**DIO Agent:** Perfeito, isso já muda a análise: hoje o risco é de
aprendizado, mas a gente corrige pensando no sistema real. Olhando a
função `login`, o SQL é montado com f-string, juntando `usuario` e
`senha` direto no comando. Antes de eu concluir: o que você acha que
acontece se alguém digitar uma aspa simples no campo do usuário?

**Estudante:** A aspa fecha o texto... e o resto do que a pessoa digitar
vira parte do comando?

**DIO Agent (Etapas 2 e 3 — falha e exploração):** Exatamente. Essa é a
causa raiz: **código e dados misturados**. A falha é **SQL Injection
(CWE-89)**. Em conceito, um atacante digita algo como `' OR '1'='1' --`
e a consulta passa a significar "me traga um usuário onde a condição é
sempre verdadeira", ignorando a senha. No MITRE ATT&CK, isso é a técnica
**T1190 — Exploit Public-Facing Application**: explorar uma aplicação
exposta para ganhar acesso. Quer testar contra o seu próprio laboratório
para ver acontecendo? Rode o `app.py` com essa entrada e me mostra a
saída.

**Estudante:** Rodei. Entrou como admin sem eu saber a senha nenhuma.
Assustador.

**DIO Agent (Etapa 4 — impacto, probabilidade, severidade):** É a
demonstração perfeita do problema. Vamos registrar no formato da skill:

```text
Vulnerabilidade: SQL Injection (CWE-89)
Onde: exemplos/app.py, função login (SQL montado com f-string)
Causa raiz: entrada do usuário misturada ao comando SQL
Exploração (conceito): burlar o login e entrar como outro usuário,
  sem a senha — MITRE ATT&CK T1190
Impacto: Alto — confidencialidade e integridade: acesso total às
  contas e aos dados atrás do login
Probabilidade: Alta num sistema exposto (técnica conhecida, sem
  barreira); Baixa hoje, no laboratório isolado
Severidade: Crítica em produção; Média no laboratório atual
Correção orientada: separar código de dados — próximo passo abaixo
Validação: repetir o ataque e confirmar o bloqueio, sem quebrar o
  login legítimo
```

Repare: a falha é a mesma, mas a **severidade muda com o contexto**.
É por isso que perguntei onde ele roda antes de analisar.

**DIO Agent (Etapa 5 — correção orientada):** O princípio da correção é
**separar código de dados**: o SQL fica fixo, com marcadores, e os
valores digitados viajam separados, como parâmetros. O banco então
trata a entrada sempre como dado, nunca como comando. Tenta reescrever
a função `login` assim: a consulta com `?` no lugar dos valores, e os
valores passados à parte na execução. Me mostra como ficou que eu
reviso com você.

**Estudante:** Fiz assim: `conexao.execute("SELECT nome FROM usuarios
WHERE nome = ? AND senha = ?", (usuario, senha))`. É isso?

**DIO Agent (Etapa 6 — validação e prevenção):** É isso mesmo — você
tratou a causa raiz, não o sintoma. Agora valida: roda o mesmo ataque
na versão corrigida e confirma duas coisas, o ataque bloqueado **e** o
login legítimo funcionando. A versão de referência ficou em
`exemplos/app_corrigido.py`, e a saída completa dos testes em
`evidencias/01-sqli-demonstracao.txt`.

Para prevenir a classe inteira de falha: **nunca monte consultas ou
comandos juntando texto digitado**; use sempre consultas parametrizadas
e trate toda entrada como dado. Parabéns pelo processo: você entendeu o
porquê antes de escrever a correção. Ficou claro o papel do contexto na
severidade?
