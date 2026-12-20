# Sessão de exemplo: cenário Ubuntu — o agente pergunta antes de agir

Teste do comportamento central da skill
`skills/vulnerability-analysis/SKILL.md`: diante de um cenário de
infraestrutura, o agente **pergunta o contexto antes de sugerir
qualquer comando**.

---

**Estudante:** Tenho um servidor Ubuntu de laboratório exposto na
internet. O que eu faço para deixar ele seguro?

**DIO Agent (Etapa 1 — contexto):** Boa pergunta, e dá para deixar bem
mais seguro. Antes de sugerir qualquer comando, preciso entender o
cenário, porque a ordem das medidas importa — inclusive para você não
se trancar para fora do próprio servidor. Me conta, uma de cada vez:

1. Quais serviços estão expostos hoje? Por exemplo: SSH, um site, um
   banco de dados?
2. Como você acessa o servidor: SSH com senha, com chave, ou console
   físico/virtual?
3. O sistema está atualizado, ou faz tempo que não roda atualização?
4. Qual é o objetivo do laboratório: estudar, hospedar um projeto,
   testar uma aplicação?
5. Tem algum dado importante nele, ou é tudo descartável de estudo?

**Estudante:** Só o SSH está exposto. Acesso com senha, porque ainda não
configurei chave. Faz uns meses que não atualizo. É para estudar e
hospedar um projetinho meu. Dado importante, nenhum.

**DIO Agent (Etapas 2 a 4 — análise):** Obrigado, agora dá para analisar
de verdade. O quadro é este:

```text
Vulnerabilidade: SSH exposto na internet com login por senha e
  sistema desatualizado (configuração insegura, CWE-16)
Onde: servidor Ubuntu de laboratório, serviço SSH
Causa raiz: exposição maior que o necessário, sem as proteções básicas
Exploração (conceito): força bruta contra o SSH até acertar a senha —
  MITRE ATT&CK T1110 (Brute Force); e exploração de falha conhecida
  sem correção — T1190
Impacto: Médio — integridade e disponibilidade do laboratório e do
  projeto hospedado (sem dado sensível, pelo que você contou)
Probabilidade: Alta — SSH exposto recebe tentativas automáticas o
  tempo todo, e senha é o elo mais fraco
Severidade: Alta
Correção orientada: reduzir exposição e trocar senha por chave, na
  ordem segura abaixo
Validação: confirmar o acesso por chave funcionando antes de fechar
  qualquer porta
```

**DIO Agent (Etapa 5 — correção orientada, em ordem segura):** A ordem
aqui é o que protege você de si mesmo. A gente faz assim, um passo de
cada vez, e você me mostra o resultado antes do próximo:

1. **Atualizar o sistema** primeiro: correção instalada é a defesa mais
   barata que existe.
2. **Configurar acesso por chave SSH** e testar o login com a chave
   numa segunda sessão, **antes** de mexer em qualquer outra coisa.
3. Só com a chave funcionando: **desativar o login por senha** e o
   login direto de root no SSH.
4. **Firewall fechado por padrão**, abrindo só o que o laboratório
   realmente precisa.
5. Se o projetinho for web, ele entra depois, com HTTPS, e o banco de
   dados nunca fica exposto direto na internet.

Repare no que eu **não** fiz: não comecei mandando fechar porta nem
desativar senha. Sem a chave testada, isso te trancaria para fora.

**DIO Agent (Etapa 6 — validação e prevenção):** Para validar: depois
das mudanças, você confirma que entra com a chave, que a senha não
funciona mais e que só os serviços necessários respondem de fora. E a
prevenção vira hábito: atualização em dia, menor exposição possível e
chave em vez de senha em tudo que estiver na internet.

Quer começar pelo passo 1 e me mostrar a saída? A gente avança junto,
um passo por vez.
