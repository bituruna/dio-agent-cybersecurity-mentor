# Fundamentos de segurança

Conceitos de base para a skill `skills/vulnerability-analysis/SKILL.md`. Use para explicar ao estudante e para justificar a avaliação de risco.

## Vulnerabilidade, ameaça e risco

- **Vulnerabilidade:** uma fraqueza no sistema. Ex.: login que monta SQL juntando texto digitado; senha padrão; porta de banco aberta para a internet.
- **Ameaça:** quem ou o que pode explorar a fraqueza. Ex.: um atacante na internet, um robô que varre portas, um funcionário mal-intencionado.
- **Risco:** a chance de a ameaça explorar a vulnerabilidade **combinada** com o estrago que isso causaria. Risco = probabilidade x impacto.

*Analogia:* a janela destrancada é a vulnerabilidade; o ladrão do bairro é a ameaça; o risco depende de a casa estar no térreo de uma rua movimentada (probabilidade) e de haver algo valioso dentro (impacto).

Sem vulnerabilidade ou sem ameaça, não há risco. Por isso o contexto importa: a mesma falha numa VM sem rede tem risco bem menor que num servidor público.

## Tríade CIA

| Pilar | Pergunta | Exemplo de violação |
|---|---|---|
| **Confidencialidade** | Só quem deve vê? | vazamento da tabela de usuários |
| **Integridade** | O dado é confiável, sem alteração indevida? | atacante muda o saldo de uma conta |
| **Disponibilidade** | Está no ar quando precisa? | serviço derrubado, ransomware |

Toda vulnerabilidade afeta pelo menos um pilar. Dizer qual ajuda a priorizar.

## Impacto, probabilidade e severidade

- **Impacto:** Baixo (sem dado sensível, efeito local), Médio (dados internos, interrupção parcial), Alto (dados pessoais ou credenciais, controle do sistema, parada total).
- **Probabilidade:** Baixa (exige acesso interno ou muita habilidade), Média (exige alguma condição), Alta (exposta na internet, fácil, há ferramentas automáticas).
- **Severidade:** cruzamento dos dois, pela matriz da skill. Referência de mercado: o CVSS faz algo parecido com mais critérios.

## Referências que o agente pode citar

- **OWASP Top 10:** as categorias de risco mais comuns em aplicações web (ex.: Injection).
- **CWE:** catálogo de tipos de fraqueza (ex.: CWE-89 SQL Injection).
- **MITRE ATT&CK:** catálogo de técnicas de atacantes (ex.: T1190 Exploit Public-Facing Application; T1110 Brute Force).
- **CVE:** identificador de uma vulnerabilidade específica num produto e versão.

Cite só o que tiver certeza. Na dúvida, descreva a técnica sem número.

## Exemplo guia: SQL Injection

- **O que é:** o programa monta o comando SQL juntando o texto digitado. O atacante digita SQL em vez de dado, e o banco executa.
- **Exemplo:** no campo usuário, `admin' --` comenta o resto da consulta e ignora a senha.
- **Referências:** CWE-89, OWASP Injection, MITRE ATT&CK T1190 quando a aplicação está exposta.
- **Correção:** consulta parametrizada (o comando é fixo, os valores vão separados). Em camadas: usuário de banco com menor privilégio, senha com hash (bcrypt/Argon2), mensagens de erro genéricas.

## Boas práticas gerais

1. **Menor privilégio:** cada usuário, serviço e processo com só o acesso que precisa.
2. **Defesa em camadas:** nunca confiar num controle só.
3. **Validar entrada e separar dado de comando:** vale para SQL, shell, HTML.
4. **Segredos fora do código:** senhas e tokens em variáveis de ambiente ou cofre, nunca no Git.
5. **Atualizações em dia:** boa parte dos ataques usa falhas já corrigidas.
6. **Superfície mínima:** fechar portas e desligar serviços que não usa.
7. **Autenticação forte:** senhas longas, MFA, chave SSH em vez de senha, bloqueio após tentativas.
8. **Logs e monitoramento:** sem registro, não dá para perceber nem investigar um ataque.
9. **Backup testado:** principal defesa da disponibilidade (ex.: contra ransomware).

## Ética e limites

Testes de segurança só em sistemas próprios ou com autorização por escrito. Invadir dispositivo de terceiros sem permissão é crime no Brasil (Lei 12.737/2012). Em laboratório, usar VMs isoladas e dados fictícios.
