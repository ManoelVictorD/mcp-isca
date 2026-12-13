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

## Cobertura por catálogo de ameaças (A57–A64) — 13/12/2026

Fechamento da auditoria integral: cobertura declarada **por catálogo e por
superfície**, nunca absoluta. Catálogos: OWASP Top10 2025/ASVS 5/API 2023/
LLM+Agentic 2026/MCP, MITRE ATT&CK/ATLAS, CWE Top25 2025, NIST CSF2/SSDF/
AI RMF, CIS v8.1, CISA KEV, STRIDE/LINDDUN, SLSA v1.2, LGPD/ANPD.
Superfície deste repo: ia, mcp, web.
Nível ASVS (A58): L2 (login/dados ou MCP/IA). Achado mapeia ASVS+OWASP+CWE.
Evidência automatizada presente: Gitleaks+TruffleHog `--results=verified,unknown` (action injeta `--fail`; repetir a flag quebra o CLI — provado em log 13/12); SBOM CycloneDX em CI; ZAP baseline agendado; fuzz em CI; uptime horário Pages (A28); console silencioso A39 em CI.
KEV∩inventário (A60): catálogo CISA KEV 2026.12.11 (11/12/2026) × alertas
Dependabot abertos = **0 matches** em 13/12/2026 (alertas abertos: 0).
SLSA (A61): sem release pública binária: N/A registrado (A61); SBOM em CI cobre o inventário. LLM/agente (A59): MCP/IA presente: conteúdo lido é entrada não confiável, allowlist de tools, log de tool-call, eval adversarial nos testes do repo (A59); promptfoo/garak/PyRIT ficam como camada de release.
Humano (A63): callback em número conhecido + dupla aprovação para mudança
sensível; voz/vídeo/rosto não autenticam. Resposta (A64): plano em
`INCIDENT-RESPONSE.md`; tabletop simulado registrado em 13/12/2026,
próximo trimestral até 2027-03-13; restore drill onde houver dados
persistentes (ver exceções/gatilhos neste documento, se houver).
Toda vulnerabilidade, ainda que improvável, entra na matriz ou é N/A por
superfície inexistente — probabilidade baixa nunca exclui ameaça.

| # | Ameaça (catálogo) | Aplicação | Prevenção/detecção/teste/evidência ou motivo do N/A |
|---|---|---|---|
| 1 | Broken Access Control/IDOR/BOLA | N/A | superfície inexistente neste repo (auth/backend) — nunca por improbabilidade |
| 2 | Misconfiguration/headers/CSP | aplicável | controles da baseline + evidência em CI (ver acima) |
| 3 | Supply chain/pacote malicioso | aplicável | controles da baseline + evidência em CI (ver acima) |
| 4 | Injection | aplicável | controles da baseline + evidência em CI (ver acima) |
| 5 | XSS | aplicável | controles da baseline + evidência em CI (ver acima) |
| 6 | SSRF | aplicável | controles da baseline + evidência em CI (ver acima) |
| 7 | Auth quebrada/credential stuffing | N/A | superfície inexistente neste repo (auth) — nunca por improbabilidade |
| 8 | Phishing/deepfake IA (humano) | aplicável | controles da baseline + evidência em CI (ver acima) |
| 9 | Segredo vazado | aplicável | controles da baseline + evidência em CI (ver acima) |
| 10 | Crypto fraca/JWT | N/A | superfície inexistente neste repo (auth/backend) — nunca por improbabilidade |
| 11 | Desserialização/upload/path traversal | aplicável | controles da baseline + evidência em CI (ver acima) |
| 12 | XXE/zip-slip | N/A | superfície inexistente neste repo (backend/desktop) — nunca por improbabilidade |
| 13 | Rate limit/custo/DoS | aplicável | controles da baseline + evidência em CI (ver acima) |
| 14 | Prompt injection | aplicável | controles da baseline + evidência em CI (ver acima) |
| 15 | Excessive agency/tool misuse MCP | aplicável | controles da baseline + evidência em CI (ver acima) |
| 16 | Tool poisoning/memória/RAG | aplicável | controles da baseline + evidência em CI (ver acima) |
| 17 | Vazamento prompt/PII em LLM | aplicável | controles da baseline + evidência em CI (ver acima) |
| 18 | Modelo ML malicioso/pickle | aplicável | controles da baseline + evidência em CI (ver acima) |
| 19 | CI/CD poisoning/PPE | aplicável | controles da baseline + evidência em CI (ver acima) |
| 20 | Conta bot/GitHub roubada | aplicável | controles da baseline + evidência em CI (ver acima) |
| 21 | KEV sem patch | aplicável | controles da baseline + evidência em CI (ver acima) |
| 22 | Container/K8s privilegiado | N/A | superfície inexistente neste repo (docker/k8s) — nunca por improbabilidade |
| 23 | Cloud IAM/rede exposta | N/A | superfície inexistente neste repo (cloud/k8s) — nunca por improbabilidade |
| 24 | IoT credencial/OTA/debug | N/A | superfície inexistente neste repo (iot) — nunca por improbabilidade |
| 25 | Mobile storage/pinning | N/A | superfície inexistente neste repo (mobile) — nunca por improbabilidade |
| 26 | Desktop auto-update/segredo binário | N/A | superfície inexistente neste repo (desktop) — nunca por improbabilidade |
| 27 | Insider/offboarding | aplicável | controles da baseline + evidência em CI (ver acima) |
| 28 | Físico: tela/dispositivo | aplicável | controles da baseline + evidência em CI (ver acima) |
| 29 | Privacidade/LGPD/RIPD | N/A | superfície inexistente neste repo (auth/backend/dados) — nunca por improbabilidade |
| 30 | Webhook replay/pagamento | N/A | superfície inexistente neste repo (pagamento) — nunca por improbabilidade |
| 31 | Race/TOCTOU | N/A | superfície inexistente neste repo (auth/backend) — nunca por improbabilidade |
| 32 | DNS takeover/email spoof | aplicável | controles da baseline + evidência em CI (ver acima) |
| 33 | Localhost/dev server exposto | aplicável | controles da baseline + evidência em CI (ver acima) |
| 34 | Extensão editor/navegador maliciosa | aplicável | controles da baseline + evidência em CI (ver acima) |
| 35 | Malware que chama LLM/agente atacante | aplicável | controles da baseline + evidência em CI (ver acima) |
| 36 | Data poisoning/backdoor | aplicável | controles da baseline + evidência em CI (ver acima) |
| 37 | Roubo de modelo/inferência | aplicável | controles da baseline + evidência em CI (ver acima) |
| 38 | Backup/ransomware/restore | N/A | superfície inexistente neste repo (backend/dados) — nunca por improbabilidade |
| 39 | Log forjado/ausente | N/A | superfície inexistente neste repo (auth/backend) — nunca por improbabilidade |
| 40 | Licença/acessibilidade/performance | aplicável | controles da baseline + evidência em CI (ver acima) |
