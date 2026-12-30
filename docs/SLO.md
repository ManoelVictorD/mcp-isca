# SLO e recuperação — mcp-isca 🎣

- **Objetivo:** demonstração/serviço disponível e íntegro; orçamento
  de erro mensal de 1% das verificações de uptime (quando há uptime).
- **Detecção:** workflow de uptime/console do CI; falha abre alerta e
  só fecha com recuperação verificada, nunca por silêncio.
- **Recuperação:** rollback pela release anterior (docs/ROLLBACK.md);
  dado local do usuário não é tocado pela recuperação.
- **Revisão:** SLO e orçamento revistos a cada rotação de especialistas.

## Capacidade de um testador local (29/12/2026, A190 e A192)

Sem serviço de demanda variável: o mcp-isca roda na máquina de quem audita,
como servidor MCP local e demonstração estática. Os números próprios são o
teto de 120 chamadas por minuto por ferramenta, agora com trava que impede
rajada paralela de passar do limite, provado em teste de 29/12/2026, e 0
processos residentes nossos fora da máquina da pessoa usuária. Pico, aqui,
é o agente em loop contra a própria ferramenta, cortado pelo teto com erro
de limite. Não há Kubernetes nem carga replicada no repositório, logo
orçamento de interrupção de pods é N/A por superfície inexistente, buscada
em 29/12/2026.

## Quando chamar uma pessoa (ESP-20, 2026-12-30)

Aqui, pessoa só é chamada com urgência, ação possível e impacto visível presentes juntos. Urgência é a demonstração ou o relatório afirmando que a isca foi neutralizada quando ela atravessou como instrução, ou o contrário, condenando servidor que tratou o dado como dado. Ação possível é conseguir corrigir o critério, retirar o veredito ou avisar quem já testou, antes que a conclusão vire decisão de conexão. Impacto visível é o erro estar onde o dono do servidor lê e confia. Catálogo de iscas desatualizado sem veredito errado, captura visual divergente e espera de fonte na QA não acordam ninguém: viram registro e correção em horário normal.
