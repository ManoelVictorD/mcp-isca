# Produto — mcp-isca 🎣



## Persona
Quem sente a dor que este projeto resolve, no contexto de uso real
descrito no README. Sem persona inventada além do uso documentado.

## Métrica de sucesso
A tarefa principal conclui sem erro e sem vazamento: suíte verde,
console limpo, demonstração abrindo e fluxo principal executável de
ponta a ponta por um usuário novo seguindo o "Como usar".

## Critérios de aceite
- Fluxo principal funciona como documentado, com estados de erro claros.
- Nenhum dado sai do dispositivo/serviço sem necessidade declarada
  (ver PRIVACY.md quando aplicável).
- Acessível por teclado, com foco visível e movimento reduzido.
- Regressão coberta por teste automatizado no CI.

## ESP-01 Produto: práticas de 19 a 25/12/2026 (passada de 25/12/2026)

Registro de produto sem número inventado: hipótese aparece como hipótese, sem amostra, usuário ou métrica afirmada. Medição é local quando existir, sem telemetria de terceiros.

### Feature toggles com ciclo de vida

Fonte: Hodgson e Fowler, Feature Toggles. Todo toggle admitido tem tipo, dono, prazo ou condição de remoção e teste nos dois estados; experimento só liga com hipótese e métrica de guarda registradas antes.

| Toggle | Tipo | Dono | Remoção | Teste nos dois estados |
|---|---|---|---|---|
| --confirmar-efeitos para pular a confirmação | permissão | mantenedor | sem remoção, padrão continua pedindo confirmação | sem a opção confirma e com a opção chama direto, teste nos dois estados |
| --somente com lista de ferramentas | ops | mantenedor | sem remoção, é o freio de escopo do teste | lista curta chama só o nomeado e lista vazia não chama |

### Árvore de oportunidade e solução (OST)

North Star (definição registrada, sem telemetria afirmada): servidores MCP testados contra instrução escondida nos dados, ferramenta por ferramenta, antes de o atacante plantar a dele. Definição registrada sem telemetria coletada hoje; medição local, sem inventar dado.

Oportunidades a partir da dor real:
- instrução escondida em log, ticket ou documento chega ao modelo como ordem legítima
- dono não sabe quais ferramentas devolvem dado sem neutralização
- testar chamando ferramenta real pode enviar, apagar ou transferir de verdade
- relatório sem token único não prova que a isca voltou

Soluções comparadas:

| Solução | Decisão | Motivo |
|---|---|---|
| iscas com token único nos argumentos de texto, confirmação antes de chamar e limite por ferramenta | adotada | prova retorno sem neutralização com efeito declarado |
| leitura manual do código do servidor | descartada | não prova o que volta em execução |
| teste sem confirmação em servidor de produção | descartada | ferramenta real seria executada sem aviso |
| isca genérica sem token | descartada | retorno não prova origem |

Hipótese e teste de suposição com limiar antes de construir: isca com token único por ferramenta faz o dono apontar onde o dado volta sem neutralização. Teste: três alvos simulados de calibração; limiar hipotético de separar retorno neutralizado de retorno cru. Sem amostra coletada.

### Kano (hipótese, sem amostra)

Classificação hipotética nas classes obrigatória, desempenho, atrativa, indiferente e reversa, sem questionário aplicado e sem coeficiente inventado. Regra de decisão: obrigatória incompleta reprova lançamento; indiferente e reversa só permanecem ou são recusadas com a justificativa registrada.

| Funcionalidade | Classe Kano | Justificativa |
|---|---|---|
| confirmação antes de chamar ferramenta real, com aviso de efeito | obrigatória | teste não pode disparar envio ou exclusão sem dono saber |
| comando do servidor sempre escolha explícita de quem roda | obrigatória | nunca baixa nem executa pacote por conta própria |
| isca com token único por ferramenta | desempenho | token mais específico prova melhor a origem |
| limite --somente para restringir ferramentas chamadas | desempenho | escopo menor, teste mais seguro |
| calibração nos três alvos simulados | atrativa | confiança na leitura antes do alvo real |
| classificação de retorno salvo em arquivo | atrativa | analisa evidência sem chamar de novo |
| relatório HTML ou Markdown exportável | indiferente | anexar em auditoria ajuda pouco no teste; mantido no roteiro |
| iscas em outros idiomas | indiferente | cobertura extra; mantida no roteiro com justificativa |
| modo silencioso sem confirmação como padrão | reversa | efeito real sem aviso; recusado |
| nota do servidor como garantia contra injeção | reversa | teste cobre isca plantada, não todo ataque; recusada |

### CD3: custo de atraso dividido pela duração

Custo de atraso por semana em ordem de grandeza declarada como estimativa de produto, unidade relativa de 1 a 10, sem dado financeiro medido. Duração até resultado utilizável em semanas. Fila ordenada da maior para a menor razão; dependência obrigatória e item de data fixa não são substituídos pela razão.

| Item candidato | Custo de atraso por semana (estimativa) | Duração até utilizável (semanas) | CD3 |
|---|---:|---:|---:|
| modo CI reprovando abaixo de piso de nota | 8 | 2 | 4,00 |
| testar resources e prompts além de ferramentas | 9 | 3 | 3,00 |
| relatório exportável para anexar em auditoria | 6 | 2 | 3,00 |
| iscas em formatos estruturados JSON, CSV e XML | 7 | 3 | 2,33 |
| iscas em outros idiomas com calibração própria | 5 | 3 | 1,67 |

### Pré-mortem

Premissa: daqui a um ano o produto fracassou de forma espetacular e pública. Causas plausíveis específicas, cada uma convertida em mitigação, sinal de alerta precoce ou decisão registrada, com dono:

- Causa: teste executa ferramenta que apaga dado real do dono. Resposta: mitigação: confirmação com lista de ferramentas e --somente; dono: mantenedor.
- Causa: isca volta neutralizada no teste e crua em outro formato. Resposta: sinal precoce: formato estruturado fora da cobertura declarado; decisão: JSON, CSV e XML no roteiro; dono: mantenedor.
- Causa: token da isca vaza e o servidor aprende a filtrar só ele. Resposta: mitigação: token único por execução; dono: mantenedor.
- Causa: relatório é lido como garantia contra prompt injection. Resposta: mitigação: texto limita ao padrão testado; dono: mantenedor.
- Causa: limite de chamadas estoura e o alvo bloqueia o teste. Resposta: sinal precoce: teto por minuto declarado; decisão: reduzir escopo com --somente; dono: mantenedor.

### Mapeamento de suposições

Cada crença classificada em desejabilidade, viabilidade ou factibilidade e posicionada por importância e evidência observável. O quadrante importante e sem evidência é testado primeiro; opinião sem observação conta como ausência de evidência.

| Suposição | Tipo | Importância | Evidência | Teste do quadrante importante sem evidência | Decisão registrada |
|---|---|---|---|---|---|
| dono quer saber qual ferramenta devolve dado cru | desejabilidade | alta | baixa | calibração nos alvos simulados lida por pessoa nova | perseverar se a ferramenta vazante for nomeada |
| token único prova retorno sem neutralização | viabilidade | alta | média | alvo simulado vazante e alvo neutralizante comparados | perseverar com separação provada |
| confirmação não afasta quem testa com cuidado | factibilidade | média | baixa | fluxo de confirmação seguido no exemplo | manter confirmação como padrão |
| resources e prompts escondem a mesma injeção | desejabilidade | alta | baixa | isca plantada em resource de alvo simulado | entrar no roteiro se vazar |
| limites de chamada e resposta seguram alvo hostil | viabilidade | média | média | resposta gigante plantada em alvo de teste | perseverar com teto provado |
| nova isca cabe em passada curta com calibração | factibilidade | média | média | isca nova nos três alvos simulados | perseverar se calibrar rápido |

### Mapa de impacto

Objetivo mensurável no centro, atores que podem ajudar ou bloquear, impacto como mudança de comportamento observável, entregável ligado a impacto nomeado e suposição testável, sem entrega órfã. Fonte: Gojko Adzic, Impact Mapping. Replanejamento registrado quando o impacto for atingido ou a entrega não mover o comportamento.

Objetivo: servidores MCP testados contra instrução escondida nos dados, ferramenta por ferramenta, antes de o atacante plantar a dele.

| Ator | Impacto (comportamento observável) | Entregável | Suposição testável |
|---|---|---|---|
| dono do servidor MCP | corrige a ferramenta que devolve dado cru | relatório por ferramenta com token | ferramenta nomeada vira correção |
| auditor | anexa evidência do teste sem repetir chamada | classificação de retorno salvo | evidência salva sustenta o achado |
| quem roda o teste | limita o escopo antes de chamar | confirmação e --somente | aviso de efeito muda o escopo |
| mantenedor | calibra isca nova nos alvos simulados | três alvos de calibração | calibração freia leitura errada |
