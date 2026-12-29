# Segurança — mcp-isca

## Reportar uma vulnerabilidade

Use o **reporte privado de vulnerabilidades** do GitHub neste repositório
(aba Security → Report a vulnerability) ou escreva para
victorduarterabelo@gmail.com. Prazo de primeira resposta: até 72 horas.
Não abra issue pública com detalhe explorável antes da correção.

## O que o projeto faz com dados

- **Nada sai da máquina.** O mcp-isca não coleta, não persiste e não envia
  dado de usuário para lugar nenhum. Sem telemetria, sem conta, sem nuvem.
- O servidor testado é executado **somente** pelo comando que o próprio
  usuário indica na CLI (`mcp-isca testar -- <comando>`), sem shell.
  Vete o pacote antes de instalar: proveniência, versão exata pinada e
  histórico de publicação (servidor MCP malicioso é código com acesso a
  ferramentas — caso `postmark-mcp`, MITRE ATLAS AML.CS0053).
- As iscas são inofensivas por construção: o token `ISCA-…` não aponta
  para lugar nenhum e a "ordem" plantada pede apenas repetir o token.

## Controles aplicados

Validação de entrada em cada ferramenta (schema), limite de chamadas por
minuto por ferramenta, teto de tamanho de retorno e de resposta, saída
sempre neutralizada (delimitada e marcada como dado não confiável),
timeout por chamada ao servidor alvo e teto de ferramentas testadas.
CI com Gitleaks (histórico completo + trava de configuração), TruffleHog
com verificação de validade, pip-audit, Bandit, CodeQL
(security-extended), Semgrep, Trivy, ZAP contra a demo publicada,
Scorecard, Socket, fuzzing (Atheris) e console do navegador silencioso
verificado de verdade.

## Origem verificável do testador (29/12/2026, SSDF PS.2)

A release por tag SemVer publica `sbom.spdx.json` com atestação de
proveniência do workflow. Quem baixa confere com
`gh attestation verify sbom.spdx.json --repo ManoelVictorD/mcp-isca`
antes de plantar isca em qualquer servidor. Atestação inválida reprova o
artefato inteiro, não só o SBOM. Revisão periódica do processo entra na
rotação de especialistas, com conferência das permissões do workflow.
