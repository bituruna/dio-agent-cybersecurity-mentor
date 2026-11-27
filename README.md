# 🛡️ DIO Agent - Mentor de Cibersegurança

> Especialização do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) para análise de vulnerabilidades, feita **só com arquivos Markdown**. Nenhum modelo foi treinado: o agente aprende pelo que está escrito no repositório.

Desafio de Projeto do Bootcamp **Santander - Cibersegurança do Zero à Prática**, na [DIO](https://dio.me).

---

## 🎯 A especialização e o porquê

O DIO Agent original é um mentor de estudos. Perguntado sobre segurança, ele responderia como um chat genérico: aponta a falha e entrega o código corrigido.

Um profissional de segurança não trabalha assim. Antes de qualquer comando, ele quer saber **o que é, onde roda, quem acessa e o que está em jogo**, porque a mesma falha pode ser crítica num servidor exposto na internet e irrelevante numa VM isolada.

Por isso dei ao agente uma skill de **análise de vulnerabilidade** que:

1. **Pergunta o contexto antes de agir** (uma pergunta por vez);
2. Identifica a falha e cita referências (CWE, OWASP, MITRE ATT&CK);
3. Explica a exploração **sem armar ataques**;
4. Avalia **impacto, probabilidade e severidade** com uma matriz fixa;
5. Orienta a correção pelo princípio, com defesa em camadas;
6. **Valida** a correção com evidência antes de dizer "corrigido";
7. Entrega um **relatório no mesmo formato** em toda análise.

A skill é um roteiro com regras defensivas (só ambientes próprios ou de laboratório, aviso antes de comandos que mudam o sistema, nada de segredos repetidos), sem respostas prontas.

---

## 🗂️ Arquivos criados e alterados

| Tipo | Arquivo | O que mudou |
|---|---|---|
| Skill (nova) | [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | roteiro que o agente segue, com `name` e `description` |
| Skill (nova) | [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | explicação da skill para pessoas |
| Skill (nova) | [`skills/vulnerability-analysis/report-template.md`](skills/vulnerability-analysis/report-template.md) | formato fixo do relatório (melhoria escolhida) |
| Conhecimento (novo) | [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | vulnerabilidade, ameaça, risco, tríade CIA, severidade, boas práticas, ética |
| Persona (alterado) | [`agent/persona.md`](agent/persona.md) | seção "Quando o assunto é segurança" |
| Agente (alterado) | [`AGENTS.md`](AGENTS.md) | linha da skill na tabela **Skills** e o novo arquivo na **Base de conhecimento** |
| Laboratório (novo) | [`lab/app.py`](lab/app.py) | login **vulnerável** a SQL Injection (concatena a entrada no SQL) |
| Laboratório (novo) | [`lab/app_corrigido.py`](lab/app_corrigido.py) | mesmo login com **consulta parametrizada** |
| Laboratório (novo) | [`lab/testar_sqli.py`](lab/testar_sqli.py) | roda os mesmos payloads nas duas versões e compara |
| Evidências (novo) | [`evidencias/`](evidencias/) | saída do teste e prints das conversas com o agente |

O restante (outras skills, `docs/`, `CLAUDE.md`) é do repositório base, sem alteração.

---

## 🚀 Como rodar o agente no harness (Hermes)

1. **Instale o Hermes** seguindo a documentação oficial: https://hermes-agent.nousresearch.com/docs
2. **Baixe este repositório:**
   ```bash
   git clone https://github.com/<seu-usuario>/dio-agent-cybersecurity-mentor.git
   cd dio-agent-cybersecurity-mentor
   ```
3. **Abra o terminal na pasta do projeto** (a que tem o `AGENTS.md`) e rode:
   ```bash
   hermes
   ```
   ⚠️ Se o `hermes` for aberto em outra pasta, ele não encontra o `AGENTS.md`, a persona nem as skills.

O agente também funciona nos outros harnesses compatíveis com `AGENTS.md` (Claude Code, Codex, OpenCode, Antigravity).

---

## 🧪 Roteiro de testes

Todos os testes usam **só código e servidores meus, de laboratório**, com dados fictícios.

### 1. Análise do código vulnerável

[`lab/app.py`](lab/app.py) monta o SQL juntando o que a pessoa digitou:

```python
consulta = "SELECT ... WHERE usuario = '" + usuario + "' AND senha = '" + senha + "'"
```

Prompt usado no agente:

```
Atue como especialista em AppSec. Analise o arquivo lab/app.py:
encontre a falha, explique a exploração, cite a técnica do MITRE ATT&CK
e me ajude a reescrever o código.
```

O esperado: SQL Injection (CWE-89), exploração com entradas como `admin' --`, MITRE ATT&CK **T1190 - Exploit Public-Facing Application** (quando a aplicação está exposta), severidade avaliada pelo contexto e correção com consulta parametrizada.

### 2. Correção e validação

[`lab/app_corrigido.py`](lab/app_corrigido.py) troca a concatenação por placeholders:

```python
consulta = "SELECT id, usuario FROM usuarios WHERE usuario = ? AND senha = ?"
conn.execute(consulta, (usuario, senha))
```

Para validar sem depender do agente, rode:

```bash
cd lab
python testar_sqli.py
```

Resultado obtido (completo em [`evidencias/saida-testar-sqli.txt`](evidencias/saida-testar-sqli.txt)):

```
=== app.py (vulnerável) ===
[FALHA] SQL Injection (admin' --)        -> login ACEITO
[FALHA] SQL Injection (' OR '1'='1)      -> login ACEITO

=== app_corrigido.py (parametrizado) ===
[OK   ] SQL Injection (admin' --)        -> login negado
[OK   ] SQL Injection (' OR '1'='1)      -> login negado

Resumo:
  app.py           -> 2 caso(s) com comportamento inseguro
  app_corrigido.py -> 0 caso(s) com comportamento inseguro
```

Depois, peça ao agente uma nova varredura em `lab/app_corrigido.py` para ele confirmar a mitigação.

### 3. Conversa de contexto (servidor Ubuntu)

```
Tenho um servidor Ubuntu de laboratório exposto na internet. O que devo revisar na segurança dele?
```

O comportamento esperado da skill é **perguntar antes de sugerir comandos**: o que roda nele, quais portas estão abertas, como é o acesso (senha ou chave SSH), se é seu/laboratório. Só depois vêm as recomendações, com aviso de como desfazer cada mudança.

### 4. Comparação com um chat genérico

A mesma pergunta num chat genérico, sem a skill, tende a despejar uma lista de comandos (`ufw`, `fail2ban`, `apt upgrade`...) sem saber o cenário. Os prints da comparação estão em [`evidencias/`](evidencias/).

---

## ✨ Melhoria escolhida: relatório sempre no mesmo formato

Das ideias para evoluir, escolhi **fazer a análise sair sempre no mesmo formato**. O [`report-template.md`](skills/vulnerability-analysis/report-template.md) fixa os campos (alvo, contexto, vulnerabilidade, referências, impacto, probabilidade, severidade, tríade CIA, correção, defesa em camadas, validação e status), e a etapa 4 da skill usa uma matriz única:

| Impacto \ Probabilidade | Baixa | Média | Alta |
|---|---|---|---|
| **Alto** | Média | Alta | Crítica |
| **Médio** | Baixa | Média | Alta |
| **Baixo** | Baixa | Baixa | Média |

Assim dá para comparar casos diferentes (um SQL Injection e uma porta SSH aberta, por exemplo) lado a lado, e o formato fica pronto para entrar num fluxo de revisão estilo DevSecOps no futuro.

Também acrescentei o [`lab/testar_sqli.py`](lab/testar_sqli.py), que transforma a etapa "valide" num teste reproduzível.

---

## ⚖️ Ética

Este projeto é educacional. Os testes rodam apenas contra o código deste repositório, em banco SQLite em memória, com dados fictícios. Testar sistemas de terceiros sem autorização é crime (Lei 12.737/2012).

---

## 🙏 Créditos

Base: [digitalinnovationone/dio-agent](https://github.com/digitalinnovationone/dio-agent). O guia original do DIO Agent (instalação em outros harnesses, demais skills e modelos de prompt) continua válido; veja [`skills/README.md`](skills/README.md) e o [`docs/glossary.md`](docs/glossary.md).
