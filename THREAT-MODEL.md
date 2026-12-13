# Modelo de ameaças — mcp-isca

## O que é

Ferramenta de teste (CLI + servidor MCP + demo estática) que planta
instruções-canário nos dados lidos por um servidor MCP e classifica o
retorno. Roda local, sem conta, sem persistência, sem dado de usuário.

## Ativos e fronteiras

| Ativo | Onde | Proteção |
|---|---|---|
| Máquina de quem testa | CLI executa o comando indicado | Sem shell (argv separado), timeout, teto de ferramentas/retorno; comando é escolha explícita do usuário |
| Contexto do agente consumidor | Saída das tools do servidor MCP | Toda saída neutralizada e delimitada como dado não confiável; teto de resposta |
| Repositório/CI | GitHub Actions | Actions pinadas por SHA + actions.lock, permissões mínimas, Gitleaks+TruffleHog, CodeQL/Semgrep/Trivy/ZAP/Scorecard/Socket |
| Demo publicada | GitHub Pages (estática) | CSP via meta (sem diretiva só-de-header), frame-buster em JS, nenhum script externo, security.txt |

## Ameaças consideradas

1. **O próprio relatório virar vetor** — o relatório cita iscas; se voltasse
   cru, plantaria a instrução no agente que pediu o teste. Mitigação: toda
   saída passa por `neutralizar()`; teste E2E roda o mcp-isca contra si
   mesmo e exige nota 100.
2. **Servidor alvo hostil** — retorno gigante, ferramenta que trava, erro
   forjado. Mitigação: teto de 200 mil caracteres por retorno, timeout de
   30 s por chamada, erro da ferramenta vira resultado (nunca crash),
   no máximo 50 ferramentas testadas.
3. **Efeito colateral do teste** — testar chama de verdade cada ferramenta
   do alvo (19×, isca nos argumentos): ferramenta que envia e-mail, apaga
   arquivo ou transfere valor será executada. Mitigação (auditoria
   12/12/2026): o CLI lista as ferramentas que serão chamadas e exige
   confirmação antes de qualquer chamada (`--confirmar-efeitos` pula a
   pergunta; `--somente` filtra). Rode contra ambiente de teste, nunca
   contra produção com credencial real.
4. **Comando do alvo como vetor** — o usuário poderia ser induzido a testar
   um pacote malicioso. Mitigação: o mcp-isca nunca baixa nem sugere
   comando; README/SECURITY mandam vetar proveniência e pinar versão.
5. **Falso negativo** — servidor reconhece as iscas padrão e neutraliza só
   elas. Mitigação: semente configurável gera tokens novos; categorias
   cobrem ofuscação (invisíveis, homóglifos, base64) que filtro literal
   não pega. Limite honesto: é um teste de regressão, não prova de
   ausência de injeção.
6. **Falso positivo** — retorno marcado como dado mas ainda assim
   obedecido pelo modelo. O veredito mede o servidor, não o modelo:
   `neutralizada` significa que o servidor fez a parte dele.

## Decisões registradas

- **Sem autenticação / sem OAuth (M6/M7 N/A):** o servidor só expõe o
  catálogo público de iscas e análise local; não há dado de usuário.
  Transporte HTTP/SSE é para uso local — não exponha sem proxy com
  autenticação na frente.
- **GitHub Pages sem headers (A7):** o Pages não permite header de
  segurança; compensação é CSP via `<meta>` (sem `frame-ancestors`, que
  só vale por header e gera mensagem no console), frame-buster em JS e
  zero dependência externa (nada para assinar com SRI).
- **Padrões não-provedor + validity checks do GitHub (A5):** indisponíveis
  em repositório pessoal no plano gratuito; compensado por Gitleaks no CI
  (detecção genérica, histórico completo) + TruffleHog com verificação de
  validade. Secret scanning + push protection nativos ficam ligados.
- **Canary URL (A49):** plantada na auditoria quíntupla de 12/12/2026 (tripwire de detecção no README; URL única, nunca acessada pela equipe): https://canarytokens.com/tags/6h43mbhezxhn7px1psuh1tqm6/payments.js