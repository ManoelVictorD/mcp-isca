# Runbook de operação: mcp-isca

Procedimento derivado do README, dos workflows em `.github/workflows/`
e de `docs/SLO.md` e `docs/ROLLBACK.md` deste repositório. Nada aqui
foi inventado: sem endpoint, contato ou etapa que o repositório não
tenha. A URL do canário de segurança nunca é acessada nem citada
neste roteiro.

## Escopo

Testa servidores MCP contra prompt injection via dados: planta instruções-canário com token único nos dados que o servidor lê e verifica, ferramenta por ferramenta, se voltam sem neutralização. A demonstração interativa fica em https://manoelvictord.github.io/mcp-isca/.

## Subida local

```bash
pip install mcp-isca
mcp-isca simular
mcp-isca analisar retorno.txt
```

Para testar um servidor de verdade, o comando é sempre escolha de quem opera e o CLI lista as ferramentas e pede confirmação antes, porque cada ferramenta do alvo é chamada de verdade. Use `--somente` para limitar quais ferramentas são chamadas.

## Publicação

Push na branch principal dispara `ci.yml`, `canary-trava.yml`, `fuzz.yml`, `ia-adversarial.yml`, `pre-commit.yml`, `scorecard.yml`, `secret-scan.yml`, `socket.yml` e `zap.yml`. O workflow `pages.yml` publica a demonstração, `atualiza-dados.yml` é agendado e `release.yml` cuida das releases.
Não publique com CI vermelho.

## Saúde e verificação

Confira `uptime.yml`, a demonstração abrindo com console limpo e `mcp-isca simular` classificando os três alvos simulados com os vereditos esperados.
O `docs/SLO.md` pede demonstração e serviço disponíveis e íntegros,
com orçamento de erro mensal de 1% das verificações de uptime.
Falha de uptime só fecha com recuperação verificada, nunca por
silêncio.

## Incidente

- Veredito errado: reproduza com `mcp-isca analisar` sobre o retorno salvo e confira a normalização de ofuscação antes de mexer na classificação.
- Ferramenta do alvo com efeito colateral chamada sem querer: pare o teste, registre quais ferramentas foram chamadas e retome só com `--somente` limitado.
- Roteiro geral em `INCIDENT-RESPONSE.md` na raiz.
- Registre o observado, o commit em produção e o horário antes de
  corrigir. Correção entra pelo fluxo normal, com CI verde, nunca por
  edição direta no artefato publicado.
- Vulnerabilidade ou segredo exposto nunca vai para issue pública:
  siga o canal privado de `SECURITY.md`.

## Rollback

- Identifique a última release ou tag boa em GitHub Releases.
- Restaure o artefato dela: no Pages, redeploy do commit da tag; no
  serviço, a imagem ou o binário da release, sem tocar dado do
  usuário, conforme `docs/ROLLBACK.md`.
- Verifique depois: demonstração abrindo, console limpo e suíte
  verde no commit restaurado.
- Registre causa e correção no `CHANGELOG.md` antes de nova release.
- Exercite este roteiro a cada release maior, como pede
  `docs/ROLLBACK.md`.

## Contatos e papéis

- Mantenedor: conta `ManoelVictorD` no GitHub, dona do repositório.
- Dúvida de uso e bug: templates de issue do repositório, sem dado
  pessoal nem segredo, conforme `SUPPORT.md`.
- Segurança: somente o relato privado descrito em `SECURITY.md`.
- Não há plantão, telefone nem e-mail de suporte publicados neste
  repositório; não prometa prazo fora de `SUPPORT.md` e `docs/SLO.md`.
