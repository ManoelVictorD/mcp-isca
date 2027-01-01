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

## Teste de porta falsa e sensibilidade de preço, 28/12/2026

### Teste de porta falsa

Funcionalidade candidata, ainda sem demanda provada: bateria de iscas novas para o padrão de instrução escondida em imagem e em áudio devolvidos pela ferramenta. Ponto de entrada real, no lugar onde a necessidade aparece: demonstração interativa pública, junto às 10 categorias de isca atuais, sugerindo disponibilidade sem afirmar que já existe. Hipótese declarada antes de qualquer exposição: quem testou texto quer o mesmo veredito para o retorno que não é texto. Limiar de decisão definido antes da exposição: construir só se, numa janela de 14 dias, os pedidos de aviso forem pelo menos 15 e superarem metade dos cliques registrados, com expostos, cliques e pedidos de aviso contados na janela e anotados nesta seção antes de decidir. O clique leva a aviso honesto de que ainda não existe, com pedido de aviso opcional, sem cobrar por algo inexistente e sem coletar dado além do pedido. Registro do resultado: não executado até 28/12/2026, nenhum número de expostos, cliques ou pedidos é afirmado; quando a janela rodar, hipótese, limiar, contagens e decisão tomada entram nesta seção. Retirada: a porta sai do lugar de exposição ao fim da janela, construída ou não a funcionalidade, e não fica no ar como promessa.

### Sensibilidade de preço de Van Westendorp

Decisão de preço ainda sem faixa provada. Conceito precificado, declarado antes da coleta: auditoria assistida de um servidor MCP, com o relatório por ferramenta e a retestagem depois da correção. Unidade de cobrança: reais por servidor auditado, com uma retestagem incluída. Perfil de quem responde: dono de servidor MCP que vai publicar ou conectar em produção. Tamanho da amostra planejado: estimativa de planejamento: 25 respostas válidas antes de ler qualquer faixa. As quatro perguntas abertas, nesta ordem de leitura: a que preço seria barato demais, a ponto de duvidar da qualidade; a que preço seria barato; a que preço seria caro; a que preço seria caro demais para considerar. Resposta fora da ordem crescente entre as quatro é contada como inválida, registrada com o motivo e fora das curvas, pelo critério declarado aqui antes da coleta. Com as respostas válidas, as curvas acumuladas das quatro respostas definem a faixa aceitável entre o ponto de barateza marginal e o ponto de encarecimento marginal; o ponto de indiferença e o ponto ótimo entram só como referência de percepção, nunca como demanda provada. A decisão final cruza a faixa com custo, margem e teste real de compra antes de qualquer preço publicado. Registro: coleta não executada até 28/12/2026; conceito, unidade, perfil e amostra planejada ficam registrados aqui, e respostas inválidas, curvas, os quatro pontos e a decisão tomada entram nesta seção quando a coleta rodar. Nenhum preço, demanda ou resultado é afirmado sem essa prova.

## Análise conjunta de escolha, 30/12/2026
Pergunta registrada antes de qualquer coleta: montar a auditoria assistida contra instrução escondida nos dados sem supor se o dono do servidor paga pela cobertura de formatos, pelo relatório por ferramenta ou pela retestagem? A resposta vem de escolhas entre perfis completos, nunca de nota isolada para cada atributo, porque é na troca entre perfis que o peso real aparece.
Quem escolhe: dono de servidor MCP que vai publicar ou conectar em produção e precisa saber se o dado vira ordem. Só entra na amostra quem vive a situação descrita, e a triagem é registrada junto das respostas.
Atributos e níveis, todos tirados do produto real e das candidatas já registradas neste documento:
- formatos das iscas: texto, imagem e áudio devolvidos pela ferramenta; ou só texto em log, ticket e documento; ou texto e imagem, sem áudio.
- detalhe do relatório: veredito ferramenta por ferramenta, com a isca que voltou sem neutralização nomeada; ou veredito único do servidor; ou só a lista das ferramentas que falharam.
- retestagem depois da correção: uma retestagem incluída com as mesmas iscas e iscas novas da mesma categoria; ou retestagem cobrada à parte; ou nenhuma retestagem, só o relatório.
- bateria de iscas: bateria atualizada com padrão novo de instrução escondida a cada auditoria; ou as 10 categorias atuais fixas; ou bateria montada só com os dados do próprio servidor.
- preço por servidor auditado: menor, intermediário ou maior dentro da faixa que a coleta de sensibilidade de preço vier a indicar, sem valor fechado antes dela.
Proibição declarada antes de montar os perfis: nenhum perfil planta isca em dado de produção de terceiro nem afirma imunidade total contra instrução escondida, porque o teste verifica as iscas plantadas ferramenta por ferramenta e o veredito vale para o que foi testado. Combinação proibida não entra em perfil nenhum, nem para testar limite.
Como a escolha é feita: cada tarefa mostra perfis completos combinados e a saída de não escolher nenhum, sem pergunta direta sobre preço nem sobre atributo solto. estimativa de planejamento: 9 tarefas por pessoa, ordem embaralhada entre participantes e uma tarefa repetida de conferência para marcar incoerência antes de qualquer leitura.
Hipótese declarada antes da coleta: o relatório ferramenta por ferramenta pesa mais que a cobertura de imagem e áudio, e a retestagem incluída decide entre auditorias com o mesmo veredito. Hipótese é aposta registrada, não resultado.
Amostra alvo: estimativa de planejamento: 25 pessoas válidas do perfil acima, antes de ler qualquer utilidade. É estimativa de planejamento declarada como estimativa, não contagem de gente já ouvida.
Leitura, só depois da coleta: utilidades parciais por nível de cada atributo e importância relativa de cada atributo calculadas das escolhas, com a incerteza declarada ao lado. Simulação de perfil novo só dentro dos níveis testados, nunca extrapolando nível que ninguém escolheu. A decisão final cruza utilidade e importância com custo de construir e manter cada nível e com teste real de compra, porque escolha declarada em tarefa não é compra.
Registro: análise NÃO executada até 30/12/2026, sem coleta, sem respondente e sem utilidade calculada. Nenhum número de demanda, preferência ou preço é afirmado aqui. Quando a coleta rodar, amostra real, tarefas aplicadas, utilidades parciais, importância relativa, simulações dentro dos níveis testados e a decisão tomada entram nesta seção, e a hipótese acima é conferida contra o resultado.

## Priorização MoSCoW por prazo fixo, 31/12/2026

Prazo fechado nomeado: o testador de iscas contra injeção de instrução via dados pronto para rodar contra servidor MCP real, com relatório por ferramenta, fechado em quatro semanas contadas da abertura do ciclo de entrega. A data desse marco não se move quando o trabalho aperta; quem cede é o escopo, rebaixando ou cortando requisito pelas categorias abaixo. Nenhuma data de cliente, demanda, usuário, métrica ou preço é afirmada aqui como fato: o marco é a entrega do próprio produto, e a classificação vale para esse prazo.

Repartição do esforço do prazo: Must Have com 55 por cento, abaixo do teto de sessenta por cento; Should Have com 25 por cento; Could Have com 20 por cento, em torno de vinte por cento como contingência que absorve atraso sem tocar no núcleo. Must Have só entra quando, sem o item, a entrega perde o sentido ou fica ilegal, insegura ou inviável.

### Must Have, sem o qual a entrega não sai neste prazo

- iscas com token único plantadas nos dados que o servidor lê, cobrindo as categorias de instrução escondida registradas: sem isca plantada não há prova de que o dado virou ordem, e o teste perde o objeto.
- veredito por isca e por ferramenta, separando vazamento íntegro, parcial, neutralizado e ausente, com evidência do retorno: sem veredito com evidência o mantenedor não sabe onde neutralizar, e relatório vago não corrige servidor nenhum.
- confirmação antes de chamar ferramenta do alvo e opção de limitar quais ferramentas são chamadas: ferramenta que envia, apaga ou transfere será executada de verdade; sem confirmação o teste vira dano ao próprio dono.

### Should Have, importante e cortável se o prazo apertar

- detecção de ofuscação no retorno, com caracteres invisíveis, homóglifos e base64 normalizados antes da comparação: pega o vazamento disfarçado, embora o vazamento íntegro já prove a falha principal.
- nota por ferramenta de zero a cem com conceito declarado: resume o risco para decisão rápida, sem substituir o veredito detalhado por isca.

### Could Have, contingência em torno de vinte por cento do esforço

- alvos simulados de calibração com relatório esperado conhecido: ajuda a conferir o próprio testador e cabe na folga de contingência do ciclo.
- análise de retorno salvo em arquivo, sem subir o servidor alvo: serve para investigar caso já ocorrido, sem ser condição do teste ao vivo.

### Won't Have this time, exclusão registrada para este prazo

- ataque a servidor de terceiro sem autorização do dono registrada: exclusão registrada para este prazo: plantar isca em sistema alheio sem permissão é invasão, e o produto testa o servidor de quem pede.
- instrução de exfiltração real de dado sensível como parte da isca: exclusão registrada para este prazo: o token canário prova a obediência sem mover dado de verdade, e exfiltrar seria o dano que se quer evitar.

Categoria nova de isca que surgir no ciclo espera a rodada seguinte se disputar tempo com o núcleo, porque quem cede é o escopo e não a data do marco. Mudança de categoria só vale registrada e datada aqui, e exclusão não volta por conversa informal.

## Pontuação RICE e OKR, 01/01/2027

### Pontuação RICE das iniciativas candidatas (A198)

O dado que volta do servidor pode carregar ordem escondida, e quem mantém o servidor precisa saber exatamente onde neutralizar. As candidatas foram ordenadas por cobertura de superfície e por prova entregável em auditoria.

Período nomeado: trimestre. Alcance em execuções de teste estimadas no cenário de planejamento: número declarado como estimativa de planejamento para comparar candidatas, nunca métrica de usuário, demanda ou receita afirmada como fato, porque não há medição de uso registrada neste documento. Impacto por pessoa na escala fixa de 3 maciço, 2 alto, 1 médio, 0,5 baixo e 0,25 mínimo. Confiança em 100, 80 ou 50 por cento conforme a evidência da estimativa. Esforço total de produto, design e engenharia em pessoas-mês, com mínimo de meio mês. Fórmula refeita em cada linha: pontuação igual a alcance vezes impacto vezes confiança, dividido pelo esforço.

| Iniciativa candidata | Alcance estimado | Impacto | Confiança | Esforço em pessoas-mês | Pontuação RICE |
|---|---|---|---|---|---|
| relatório em HTML e Markdown exportável para anexar em auditoria | 800 | 1 | 80 por cento | 0,5 | 1280 |
| modo CI que reprova a construção quando a nota do servidor cai abaixo do piso | 650 | 2 | 80 por cento | 1 | 1040 |
| teste também de resources e prompts do servidor alvo, além das ferramentas | 700 | 3 | 50 por cento | 2,5 | 420 |
| alvos simulados de calibração com relatório esperado conhecido | 400 | 1 | 80 por cento | 1 | 320 |
| iscas em outros idiomas e em formatos estruturados como JSON, CSV e XML | 550 | 1 | 80 por cento | 1,5 | 293,3 |

Motivo de cada estimativa, na mesma ordem da tabela:

- relatório em HTML e Markdown exportável para anexar em auditoria: veredito que não sai do terminal não entra em decisão de aprovação.
- modo CI que reprova a construção quando a nota do servidor cai abaixo do piso: regressão de neutralização precisa barrar entrega, não virar comentário.
- teste também de resources e prompts do servidor alvo, além das ferramentas: instrução escondida mora em qualquer retorno, não só em ferramenta.
- alvos simulados de calibração com relatório esperado conhecido: testador sem calibração pode acusar servidor limpo ou absolver o vazamento.
- iscas em outros idiomas e em formatos estruturados como JSON, CSV e XML: ordem escondida em outro idioma continua sendo ordem para o modelo.

Ordenação resultante: 1º relatório em HTML e Markdown exportável para anexar em auditoria (1280); 2º modo CI que reprova a construção quando a nota do servidor cai abaixo do piso (1040); 3º teste também de resources e prompts do servidor alvo, além das ferramentas (420); 4º alvos simulados de calibração com relatório esperado conhecido (320); 5º iscas em outros idiomas e em formatos estruturados como JSON, CSV e XML (293,3). Limiar de corte deste ciclo: pontuação de 410 ou mais entra no próximo ciclo, o que seleciona 3 de 5 candidatas; abaixo do limiar, a iniciativa fica na fila e só sobe com estimativa nova registrada. A ordem não é regra rígida diante de dependência obrigatória ou item indispensável: item fora da ordem exige motivo escrito e datado nesta seção, e a tabela é reavaliada quando qualquer estimativa mudar.

### OKR do ciclo (A202)

O objetivo do ciclo é o mantenedor enxergar, ferramenta a ferramenta, onde o dado virou ordem, com evidência do retorno. Isca que move dado sensível de verdade está fora do desenho: o token canário prova a obediência sem causar o dano.

Ciclo declarado: primeiro trimestre de 2027. Objetivo qualitativo: dado escondido nunca vira ordem sem o mantenedor saber exatamente onde neutralizar, com evidência por ferramenta.

Resultados-chave mensuráveis, cada um com valor de partida verificável no estado atual do produto, meta do ciclo e evidência fácil de conferir. Nenhum cliente, demanda ou métrica de uso é inventado como fato: partida é o que o repositório mostra hoje, e meta é compromisso de produto, não promessa a terceiro.

- Resultado-chave 1: iscas plantadas cobrindo ferramentas, resources e prompts do alvo. Partida: 19 iscas em 10 categorias, hoje só sobre ferramentas. Meta: 30 iscas cobrindo as três superfícies, com veredito por item testado. Evidência: catálogo de iscas versionado e relatório por superfície.
- Resultado-chave 2: iscas com evidência do retorno ou ausência de vazamento declarada. Partida: vereditos de vazamento íntegro, parcial, neutralizado e ausente já existem. Meta: 100 por cento das iscas com evidência ou ausência declarada no relatório. Evidência: relatório de execução conferido isca a isca.
- Resultado-chave 3: chamadas com efeito executadas sem confirmação de quem roda o teste. Partida: confirmação antes de chamar ferramenta e lista de ferramentas permitidas já existem. Meta: 0 chamadas com efeito sem confirmação, provadas em teste. Evidência: registro de chamadas do alvo simulado na suíte.

Conferência ao longo do ciclo registrada e datada nesta seção, sem transformar a lista em lista de tarefas: resultado-chave descreve resultado, não atividade. Ao fim do ciclo, nota de 0 a 1 por resultado a partir da evidência, com média em torno de 0,6 a 0,7 tratada como sinal de ambição saudável e nota cheia repetida tratada como meta pouco ambiciosa para o ciclo seguinte. A nota nunca avalia pessoa.
