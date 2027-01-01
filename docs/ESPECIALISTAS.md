# Especialistas por disciplina — mcp-isca

Vereditos ESP-01–21 (A110/F93) sobre a árvore desta passada, base HEAD `1e2399aba472049da9a4ed6bc7f5638264c0a8f3`;
o CI do novo HEAD e a reauditoria mecânica confirmam o veredito publicado.
Domínio: teste de MCP contra prompt injection via dados (LogLurking). Identidade: ameixa/magenta/lima, fita de isolamento.
Método: cada departamento aplicável prova repertório (referência de elite do
arsenal/skill), método nomeado, critério verificável e evidência executável;
divergência resolve-se por evidência da disciplina, nunca por média.

| ID | Departamento | Veredito | Referência → método/critério → evidência |
|---|---|---|---|
| ESP-01 | Produto/requisitos | PASSA | app-ideas + dor real do programa → critério de aceite por dor nomeada → README/THREAT-MODEL descrevem dor, limites e não-objetivos. Dor: teste de MCP contra prompt injection via dados (LogLurking). |
| ESP-02 | Arquitetura de software | PASSA | system-design-primer (arsenal §2) → fronteiras núcleo puro × interface → núcleo testável separado da UI; docs/architecture quando aplicável. |
| ESP-03 | UX/UI/design system | PASSA | awesome-design-systems + awesome-design (arsenal §3) → tokens próprios + screenshot 1440/768/390 olhado → tests/visual-baselines/{desktop,tablet,mobile}.png + scripts/visual-qa-check.mjs. Identidade própria: ameixa/magenta/lima, fita de isolamento; estados carregando/vazio/erro exercitados. |
| ESP-04 | Front-end | PASSA | MDN + console zero A39/A96 → console/pageerror/requestfailed = 0 nos 3 viewports → visual-qa-check.mjs reprova qualquer mensagem; console-check no CI. |
| ESP-05 | Back-end/API | PASSA | OWASP API Security Top 10 → validação no servidor, erro sem vazamento → suíte de API/adversarial no CI. Superfície: MCP + simulador. |
| ESP-06 | Dados/BI | PASSA | ColorBrewer + ECharts/D3 (arsenal BI) → hierarquia visual, frescor e proveniência do dado → dataset versionado + teste de frescor/estrutura. Dados: catálogo de iscas versionado. |
| ESP-07 | Mobile/PWA | N/A — demo sem PWA instalável | superfície inexistente nomeada; nenhum código dessa superfície no repo |
| ESP-08 | Desktop | N/A — sem app desktop | superfície inexistente nomeada; nenhum código dessa superfície no repo |
| ESP-09 | IoT/embarcado | N/A — sem hardware | superfície inexistente nomeada; nenhum código dessa superfície no repo |
| ESP-10 | Cloud/DevOps/SRE | PASSA | SRE Workbook + custo zero → CI completo, timeout por job, actions pinadas por SHA → .github/workflows/ci.yml + actions.lock. |
| ESP-11 | Segurança ofensiva | PASSA | OWASP WSTG + PayloadsAllTheThings → abuse cases e testes adversariais reais → testes adversarial/fuzz no CI. |
| ESP-12 | Segurança defensiva/AppSec | PASSA | OWASP CheatSheetSeries → SAST/DAST/SCA/secret-scan + canário A49 → CodeQL/Semgrep/Trivy/gitleaks/ZAP no CI. |
| ESP-13 | Privacidade/LGPD/governança IA | PASSA | LGPD + guias ANPD → minimização, base legal e limite declarado → THREAT-MODEL + textos de limite na UI. |
| ESP-14 | QA/testes todas camadas | PASSA | matriz de 51 camadas + A109 antecipatórios → cobertura com threshold, mutação, axe, visual, estados → CI: coverage/mutação/axe/visual-qa/estados. resolução ESP-14 2026-12-21: 16 linhas GAP da MATRIZ-TESTES fechadas (10 teste novo no CI, 4 evidência existente citada, 2 N/A por superfície); matriz sem GAP. |
| ESP-15 | Performance | PASSA | web.dev Core Web Vitals → budget medido (bytes/load) como ratchet → performance-budget/elevacao-ui no CI. |
| ESP-16 | Acessibilidade | PASSA | WCAG 2.2 AA + a11yproject → axe critical/serious = 0 nos 3 viewports → visual-qa-check.mjs (axe-core) reprova critical/serious. |
| ESP-17 | Código limpo/higiene | PASSA | A107 (lint/format/type/TODO/monolito) → lint+type reais no CI, TODO com dono, sem monolito >800 → CI lint/typecheck ou mypy; reauditoria higiene-codigo-limpo. |
| ESP-18 | Documentação/DX | PASSA | docs executáveis → README com uso real e limites honestos → README + docs/DESIGN.md/AUDITORIA-ESPECIALIZADA.md. |
| ESP-19 | Release/supply chain | PASSA | SLSA + SBOM CycloneDX → deps pinadas, SBOM, rollback por commit → sbom/scorecard/dependency-review no CI. |
| ESP-20 | Observabilidade/incidente | PASSA | runbook + INCIDENT-RESPONSE → erro visível com recuperação, sem falha silenciosa → estado erro exercitado no visual-qa; INCIDENT-RESPONSE.md quando há serviço. |
| ESP-21 | Dados/ML/IA | PASSA | eval de prompt injection (LogLurking) → golden/eval determinístico, dado ≠ instrução → suíte golden/adversarial no CI. Superfície: prompt injection/eval de neutralização. |

## Matriz de cobertura e cadeia referência → decisão → evidência (A108)

| Contemplado (já existia, preservado) | Inserido agora (17/12/2026) |
|---|---|
| baseline A1–A106, CI de segurança, testes, identidade própria | estado carregando real, QA visual 3 viewports com baseline, console zero provado, axe onde faltava, A107–A110 |

- Referência: arsenal §3 (design systems/a11y) + WCAG 2.2 → decisão: placeholder
  carregando acessível e gate visual-qa 1440/768/390 neste domínio (ameixa/magenta/lima, fita de isolamento) →
  evidência: `scripts/visual-qa-check.mjs`, `tests/visual-baselines/`, CI verde do novo HEAD.
- Referência: OWASP CheatSheetSeries → decisão: erro sempre visível com recuperação,
  nunca falha silenciosa → evidência: estado erro exercitado no visual-qa.

## Arsenal 17/12/2026 — referência → decisão → evidência (29 referências, 345→374)

- mocasus/unprompted + darkroomengineering/satus → arquétipo nomeado
  "bancada de isolamento de isca", filtro anti-genérico medido por screenshot 1440/768/390 olhado
  → evidência `tests/visual-baselines/` + folha de contato do grupo.
- style-dictionary/terrazzo + fatihaydost/brand-identity-skill →
  tokens CSS próprios como fonte única já existente; decisão de não
  adicionar compilador de token sem medição (build atual já emite os
  tokens) → evidência stylesheet do repo + identidade no screenshot.
- ubuwaits/beautiful-web-type → tipografia com prova visual nos 3
  viewports → evidência baselines desktop/tablet/mobile.
- frankxai/awesome-motion-design-agent-skills → QA de motion/interface
  pelo gate visual-qa (console zero, overflow zero, axe) → evidência
  `scripts/visual-qa-check.mjs` no CI.
- workersio/breakscale → falha observável: estado erro visível com
  recuperação, nunca falha silenciosa → evidência estado erro
  exercitado no visual-qa.
- Série/BI: catálogo de iscas, sem série densa.
- IA Aplicada: graphiti/LightRAG NÃO adotados: eval determinístico de neutralização é o critério; memória grafo não melhora a prova.
- mcp-gsc N/A: demo sem SEO.
- anchore/grype → supply chain já coberta por Trivy/SBOM no CI;
  decisão de não duplicar scanner sem ganho medido. kyverno N/A:
  sem Kubernetes. authelia ver acima/N/A sem SSO multi-serviço.
- 3D/shader (r3f-scroll-rig, glsl-studies, shader-skills, glslViewer,
  gre/gl-react, orillusion, huashu-motion) N/A: sem WebGL/shader/vídeo
  de lançamento nesta superfície; williamngan/pts contemplado como
  vocabulário geométrico onde há gráfico/radar, sem dependência nova.
- Watchlist sem licença (edge-ai-for-beginners, Qwen-SVG) NÃO usada
  como referência aprovada.

## Onda G5 — classes novas (2026-12-19)

Correção das classes `wf-codeql-linguagens` e `gh-workflows-ativos` da auditoria intermediária de 2026-12-19: CodeQL em matriz com todas as linguagens presentes (`javascript-typescript`, `python`), `queries: security-extended` e `category: "/language:${{ matrix.language }}"` por linguagem, para nenhuma linguagem com código ficar sem SAST e nenhum alerta ficar sem fechamento por falta de análise. Workflow `CI` desativado manualmente reativado via API (`PUT actions/workflows/<id>/enable`, HTTP 204) antes do push; CI reativado roda neste HEAD. Scripts `format-check`/`lint-real` sem TOCTOU onde presentes: travessia por `Dirent`, symlink não seguido e leitura pelo descritor (`openSync` + `readFileSync(fd)`), sem `statSync` antes de ler (CodeQL `js/file-system-race`).

| Auditor | Veredito | Evidência |
|---|---|---|
| AUD-06 Back-end/segurança | PASSA | Matriz CodeQL cobre `javascript-typescript`, `python` com security-extended e categoria própria; race de sistema de arquivos removida sem supressão |
| AUD-08 Arsenal aplicado | PASSA | Regras incorporadas: toda linguagem presente entra na matriz CodeQL; workflow desativado é falha a corrigir na mesma passada, nunca estado aceito |
| AUD-09 Cético | PASSA | Diff conferido arquivo a arquivo contra o HEAD sincronizado; nenhum gate enfraquecido; CI@HEAD e alertas relidos ao vivo após o push |

AUD PASSA — Onda G5, 2026-12-19.

## ESP-01 Produto: passada de 25/12/2026

Veredito ESP-01: PASSA nesta passada, amarrado ao HEAD base `552df3f1bc5a8c8bc6b26dd3b53380ab2bcb5076` e ao commit filho direto desta passada, que contém este registro; o HEAD final publicado e o CI são conferidos no relatório do grupo F da passada de 25/12/2026 às 06:15. Aplicado em `docs/PRODUTO.md`: feature toggles com ciclo de vida ou N/A nomeado, árvore de oportunidade e solução com North Star sem telemetria afirmada, Kano com 10 itens nas classes obrigatória, desempenho, atrativa, indiferente e reversa, CD3 com 5 candidatos ordenados, pré-mortem com 5 causas com mitigação, sinal ou decisão e dono, mapeamento de suposições em desejabilidade, viabilidade e factibilidade e mapa de impacto de Gojko Adzic com ator, impacto, entregável e suposição testável. Nenhum número, usuário, métrica ou amostra inventado; hipótese registrada como hipótese. Vereditos existentes das demais disciplinas preservados sem alteração.

## ESP-01 Produto, passada de 28/12/2026

Base relida no remoto antes da edição: `7c623e9a02ed` (`7c623e9a02ed3e2531408b1e274fca860b0c60dc`). Aplicado em `docs/PRODUTO.md`, preservando tudo o que existia: teste de porta falsa com funcionalidade candidata específica deste produto, ponto de entrada honesto, hipótese e limiar de decisão definidos antes da exposição, registro do resultado declarado como não executado até a janela rodar e retirada da porta ao fim da janela; e sensibilidade de preço de Van Westendorp com conceito precificado e unidade de cobrança declarados antes da coleta, as quatro perguntas abertas, critério para resposta inválida, curvas acumuladas e faixa aceitável entre o ponto de barateza marginal e o ponto de encarecimento marginal, com ponto de indiferença e ponto ótimo só como referência de percepção e decisão cruzada com custo, margem e teste real de compra. Nenhum número, usuário, métrica, amostra ou preço inventado como fato; estimativa declarada como estimativa e coleta não executada registrada como tal. Vereditos existentes das demais disciplinas preservados sem alteração.
- Correção da varredura semanal de 28/12/2026 (frente B): clichê de padrão de IA retirado do rodapé da página e do README, trocado por texto do domínio de servidor MCP; detector de sinais de padrão de IA rerodado onde aplicável, design e conteúdo aprovado preservados.

## Registro de 29/12/2026 para ESP-08 até ESP-14

Base: `0cc20234466ed97ecc22f8e16a33500ba9a68a5b`, relida no remoto. A peça
central desta passada foi uma correção de verdade: o limite por ferramenta
conferia e registrava sem trava, e a rajada paralela do teste novo expôs a
janela de corrida. `rate_limit.py` ganhou trava ao redor da conferência e
do registro, na mesma passada, e o teste prova teto exato com a ferramenta
já cheia e 30 chamadas simultâneas recusadas.

Vereditos: ESP-08 N/A, sem Electron ou empacotamento desktop, só servidor
MCP local e demonstração estática. ESP-09 N/A, sem firmware nem aparelho.
ESP-10 N/A, sem serviço de demanda variável nem Kubernetes, decisão com o
teto próprio registrada em `docs/SLO.md`. ESP-11 PASSA pela corrida no
limite corrigida; poluição de parâmetro HTTP é N/A sem servidor HTTP
próprio. ESP-12 PASSA pela verificação de integridade da release em
`SECURITY.md`; objeto de usuário não existe para autorização por objeto.
ESP-13 PASSA com vida curta da isca e do retorno em `PRIVACY.md`. ESP-14
PASSA com caso de uso da pessoa auditora, retorno neutralizado como fluxo
alternativo, categoria desconhecida como exceção e delimitador forjado na
adivinhação de erro, em `tests/test_esp08_14_20261229.py`.

## ESP-01 Produto, passada de 30/12/2026

Base relida no remoto antes da edição: `7069e44cde1f` (`7069e44cde1f900a1684f7be360b24e8bc56d224`). Aplicado em `docs/PRODUTO.md`, preservando tudo o que existia: análise conjunta de escolha com atributos e níveis reais deste produto, perfis completos combinados, proibição declarada antes de montar os perfis, tarefa de escolha com opção de não escolher nenhum, hipótese registrada antes da coleta, amostra alvo declarada como estimativa, utilidades parciais e importância relativa só após a coleta, simulação só dentro dos níveis testados e decisão cruzada com custo e teste real de compra. Registro declarado NÃO executado e sem coleta até rodar; nenhum número, demanda, preferência ou preço inventado como fato. Vereditos existentes das demais disciplinas preservados sem alteração.

## ESP-15 a ESP-21 (2026-12-30)

Matriz: ESP-15 N/A, ESP-16 PASSA, ESP-17 PASSA, ESP-18 PASSA, ESP-19 PASSA, ESP-20 PASSA, ESP-21 N/A.

A isca existe para provar se dado não confiável vira ordem dentro do servidor MCP; se a prova mente, o dono conecta achando que está blindado. ESP-16 foi aplicado na demonstração: trocar entre alvo vulnerável, parcial e blindado em `docs/app.js` agora troca o título da aba junto, nomeando o comportamento em exame. ESP-15 é N/A nomeado com busca feita: não há `img`, `picture` nem fundo raster de conteúdo na página; o único `new Image` vive no comparador de pixels da QA visual, carregando captura de teste fora da interface, e os PNG são baselines. Em ESP-17, a espera de fontes da QA visual deixou de engolir o erro e passou a avisar com nome, e o arquivo ilegível pulado pelo `check-links.py` foi declarado no `except`. ESP-18 criou o `.env.example` das ferramentas (`CHROME_PATH`, `CHROMIUM_EXECUTABLE`, `ESP14_ROOT`, `CI`) e fechou o `.gitignore` para `.env` e variantes preservando o exemplo. ESP-19 já estava certo e foi conferido no conteúdo do workflow: só `pull_request`, `fail-on-severity: high`, action por SHA completo. ESP-21 é N/A nomeado: busca por treino, inferência, embedding e biblioteca de modelo não achou superfície; quem recebe a isca é o servidor avaliado, e o veredito sai de regra determinística sobre token e instrução, sem modelo próprio para validar resposta.

## ESP-01 Produto, passada de 31/12/2026

Base relida no remoto antes da edição: `89d6a297b23d` (`89d6a297b23d83b1cbf5b9cc3b112e4c43c114cc`). Aplicado em `docs/PRODUTO.md`, preservando tudo o que existia: priorização MoSCoW por prazo fixo (A194) com o marco de entrega deste produto nomeado e fechado, Must Have limitado a iscas com token único plantadas nos dados que o servidor lê, cobrindo as categorias de instrução escondida registradas; veredito por isca e por ferramenta, separando vazamento íntegro, parcial, neutralizado e ausente, com evidência do retorno; confirmação antes de chamar ferramenta do alvo e opção de limitar quais ferramentas são chamadas, esforço de Must Have em 55 por cento do prazo, abaixo do teto de sessenta por cento, Could Have em 20 por cento como contingência, e Won't Have this time com exclusão registrada para ataque a servidor de terceiro sem autorização do dono registrada; instrução de exfiltração real de dado sensível como parte da isca. Escopo cede e prazo não, reclassificação só com registro datado, e nenhum número de demanda, usuário ou preço afirmado como fato. Vereditos existentes das demais disciplinas preservados sem alteração.

## ESP-01 Produto, passada de 01/01/2027

Base relida no remoto antes da edição: `c8ab594e0894` (`c8ab594e08943fb655e2e0225ef515e6623472d8`). Aplicado em `docs/PRODUTO.md`, preservando tudo o que existia: pontuação RICE (A198) das iniciativas candidatas deste produto com alcance declarado como estimativa de planejamento, impacto na escala fixa, confiança por evidência, esforço em pessoas-mês, fórmula refeita, ordenação resultante com relatório em HTML e Markdown exportável para anexar em auditoria no topo e limiar de corte de 410 pontos, e OKR (A202) do ciclo primeiro trimestre de 2027 com objetivo de dado escondido nunca vira ordem sem o mantenedor saber exatamente onde neutralizar, com evidência por ferramenta, três resultados-chave com partida verificável no estado atual, meta e evidência, nota de 0 a 1 ao fim do ciclo e nenhum número de cliente, demanda ou uso afirmado como fato. Com RICE e OKR, as 13 práticas ESP-01 ficam registradas neste produto. Vereditos existentes das demais disciplinas preservados sem alteração.
