# Privacidade — mcp-isca 🎣

- **Telemetria de terceiros: nenhuma.** Sem analytics, pixel ou fonte
  externa rastreável na demonstração.
- **Dado local fica local.** O que a interface guarda no navegador
  (localStorage/IndexedDB, quando usa) serve só ao funcionamento no
  próprio dispositivo, com expiração e caminho de apagar/exportar na
  própria interface quando há dado do usuário.
- **Minimização:** só o campo necessário à tarefa; nada de CPF, senha
  ou dado sensível em log, URL ou armazenamento em claro.
- **Base legal e finalidade:** execução da tarefa pedida pelo usuário;
  nenhum compartilhamento com terceiros além do serviço que o próprio
  usuário configurar explicitamente.
- **Direitos:** apagar os dados locais do navegador encerra o
  tratamento local; dúvidas pelo canal do SECURITY.md.

## Vida curta da isca e do retorno (29/12/2026, A190 e A192)

A isca é texto sintético com token gerado por semente, sem dado de pessoa.
O retorno da ferramenta testada pode conter dado do ambiente de quem testa:
por finalidade, ele é analisado em memória para o relatório daquela
execução e não é gravado pelo mcp-isca em arquivo nem enviado a terceiro.
Encerrada a execução, a cópia em memória termina com o processo, o que
cumpre o término do tratamento sem conservação posterior pelo artigo 16.
Relatório de impacto (artigos 5, XVII, e 38): não há operação de risco alto
sobre pessoa, porque não há coleta sobre pessoa nem decisão automatizada
sobre ela; o cuidado nomeado é o retorno colado pela pessoa auditora, que
deve tratar o relatório como documento do próprio ambiente.
