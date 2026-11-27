# Evidências

| Arquivo | O que mostra |
|---|---|
| [`saida-testar-sqli.txt`](saida-testar-sqli.txt) | saída de `python lab/testar_sqli.py`: o `app.py` aceita os payloads de SQL Injection e o `app_corrigido.py` bloqueia |

## Prints das conversas com o agente

Adicione aqui as capturas de tela do Hermes rodando na pasta do projeto, com estes nomes:

| Print | Conteúdo |
|---|---|
| `01-analise-app-py.png` | o agente analisando `lab/app.py` (falha, exploração, MITRE ATT&CK, correção) |
| `02-revalidacao-corrigido.png` | nova varredura em `lab/app_corrigido.py` confirmando a mitigação |
| `03-perguntas-contexto-ubuntu.png` | o agente perguntando o contexto antes de sugerir comandos no cenário do servidor Ubuntu |
| `04-relatorio-padrao.png` | o relatório final no formato do `report-template.md` |
| `05-chat-generico.png` | (opcional) a mesma pergunta num chat genérico, para comparação |
