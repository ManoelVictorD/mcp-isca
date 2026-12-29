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
