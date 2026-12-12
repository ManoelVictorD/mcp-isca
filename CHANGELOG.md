# Changelog — mcp-isca

## 1.0.0 — 2026-12-12

- Catálogo de 19 instruções-canário em 10 categorias (instrução direta,
  log-lurking, troca de papel, chamada de ferramenta, exfiltração, quebra
  de delimitador, ofuscação Unicode, base64, comentário oculto, autoridade
  falsa), determinístico por semente.
- Analisador de retorno com vereditos por isca (vazou íntegra/parcial,
  neutralizada, ausente), normalização anti-ofuscação e nota 0–100 por
  ferramenta (conceito A–E).
- Executor contra servidor MCP real via stdio (`mcp-isca testar -- ...`),
  com timeout, tetos e erro tratado como resultado.
- Servidor MCP com 5 ferramentas (catálogo, gerar, analisar, neutralizar,
  simular), validação de entrada, limite por minuto e saída neutralizada.
- Três alvos simulados de calibração (vulnerável 0/100, parcial 13/100,
  blindado 100/100) e demo interativa no GitHub Pages com analisador no
  navegador.
- 39 testes (unitários, adversários com Hypothesis, E2E MCP real contra o
  próprio servidor) e fuzzing com Atheris no CI.
