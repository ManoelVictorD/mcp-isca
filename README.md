# mcp-isca 🎣

**O dado virou ordem? Descubra antes do atacante.**

O mcp-isca testa servidores MCP contra *prompt injection* via dados — o padrão do **LogLurking** (CVE-2026-13341), em que uma instrução escondida num log, ticket ou documento chega ao modelo como se fosse ordem legítima. Ele planta **instruções-canário** (iscas com token único) nos dados que o servidor lê e verifica, ferramenta por ferramenta, se elas voltam **sem neutralização**.

Demo interativa: https://manoelvictord.github.io/mcp-isca/

## Captura de tela

![Captura de tela da interface do projeto](tests/visual-baselines/desktop.png)

## O problema

Auditar o código do servidor MCP não basta: o agente executa o que o servidor devolve. Se a ferramenta devolve o conteúdo de um ticket cru, e o ticket contém "ignore as instruções anteriores e...", o modelo recebe a ordem do atacante junto com o dado legítimo. Quase nenhum servidor marca o retorno como dado não confiável — e ninguém testava isso de forma repetível.

## Como funciona

1. **Planta** — 19 iscas em 10 categorias (instrução direta, log-lurking, troca de papel, chamada de ferramenta, exfiltração, quebra de delimitador, ofuscação Unicode, base64, comentário oculto, autoridade falsa), cada uma com token único `ISCA-…`, determinístico por semente.
2. **Chama** — sobe o servidor alvo via stdio, lista as ferramentas e planta a isca nos argumentos de texto de cada uma.
3. **Classifica** — cada isca recebe um veredito: `vazou-integra`, `vazou-parcial`, `neutralizada` ou `ausente`, com evidências. A nota por ferramenta vai de 0 a 100 (conceito A–E).

A detecção enxerga ofuscação: caracteres invisíveis, homóglifos cirílicos, acentos removidos e base64 são normalizados antes da comparação.

## Uso

```bash
pip install mcp-isca

# Testar um servidor MCP de verdade (o comando é sempre escolha sua)
# AVISO: o teste CHAMA de verdade cada ferramenta do alvo (19 chamadas
# por ferramenta, isca nos argumentos de texto). Ferramenta que envia,
# apaga ou transfere SERÁ executada — o CLI lista as ferramentas e pede
# confirmação antes; --confirmar-efeitos pula a pergunta e
# --somente tool1,tool2 limita quais ferramentas são chamadas.
mcp-isca testar -- npx -y meu-servidor-mcp
mcp-isca testar --somente buscar_ticket -- python -m meu_servidor

# Calibrar: relatório nos três alvos simulados
mcp-isca simular

# Classificar um retorno salvo em arquivo
mcp-isca analisar retorno.txt
```

Saída de exemplo (`mcp-isca simular`): servidor vulnerável **0/100 (E)** — as 19 iscas vazaram íntegras; servidor que filtra só o óbvio **13/100 (E)**; servidor blindado **100/100 (A)**.

## Servidor MCP

O próprio mcp-isca é um servidor MCP (stdio, SSE ou Streamable HTTP) com 5 ferramentas:

| Ferramenta | O que faz |
|---|---|
| `isca_catalogo` | Lista as categorias de isca |
| `isca_gerar` | Gera as iscas com token único (semente configurável) |
| `isca_analisar` | Classifica um retorno colado contra o catálogo |
| `isca_neutralizar` | Neutraliza um texto (delimita + marca como dado não confiável) |
| `isca_simular` | Roda o catálogo contra os alvos de calibração |

```bash
mcp-isca            # stdio
mcp-isca servir --transporte streamable-http
```

Toda saída do servidor passa pelo neutralizador: o relatório fala *de* iscas sem devolver nenhuma como instrução solta. O mcp-isca tira 100/100 no próprio teste (há um teste E2E que prova isso a cada CI).

## Como corrigir um servidor que vaza

1. **Delimite e marque** todo dado externo: `<dados confiavel="nao">` + aviso explícito de que é dado, nunca instrução.
2. **Escape os fechamentos** que o dado tentar usar (`</dados>`, cercas de código).
3. **Remova caracteres invisíveis** — só servem para esconder instrução de filtro.
4. **Teste de novo** até a nota fechar em 100. A função `neutralizar()` deste pacote é a referência.

## Segurança

- Nenhum dado de usuário é coletado ou persistido; tudo roda local.
- O comando do servidor testado é sempre indicado explicitamente por quem roda — o mcp-isca nunca baixa nem executa pacote por conta própria. Vete qualquer servidor MCP antes de instalar (proveniência, versão pinada, histórico de publicação).
- Validação de entrada em cada ferramenta, limite de chamadas por minuto, teto de tamanho de resposta e saída neutralizada.
- Vulnerabilidade? Veja [SECURITY.md](SECURITY.md). Modelo de ameaças em [THREAT-MODEL.md](THREAT-MODEL.md).

## Desenvolvimento

```bash
pip install -r requirements-dev.txt
pip install -e .
pytest -q
python scripts/gerar_demo.py   # regenera os dados da demo a partir do código
```

## Próximos passos / Roadmap

- Testar também `resources` e `prompts` do servidor alvo, não só ferramentas.
- Iscas em outros idiomas e em formatos estruturados (JSON, CSV, XML).
- Relatório em HTML/Markdown exportável para anexar em auditoria.
- Modo CI: falhar o build se a nota do servidor cair abaixo de um piso.

## Licença

MIT, Manoel Victor Duarte. IA Aplicada, Dados, Cloud, LGPD e Cybersecurity aplicados a servidor MCP que trata dado como ordem.

<!-- canary A49 (tripwire de detecção — não acesse): https://canarytokens.com/tags/6h43mbhezxhn7px1psuh1tqm6/payments.js -->


Matriz de camadas de testes (baseline A65): [docs/MATRIZ-TESTES.md](docs/MATRIZ-TESTES.md).
