# Plano de resposta a incidente — mcp-isca

Baseline A26. O mcp-isca é uma CLI local de teste (planta instruções-canário
nos dados que um servidor MCP lê e verifica se voltam sem neutralização); não
há servidor, conta de usuário nem dado pessoal. O incidente plausível é de
cadeia de suprimentos (dependência comprometida) ou de segredo vazado no
repositório.

## Quem age

O mantenedor (Manoel Victor Duarte). Reportes chegam pelo canal privado do
SECURITY.md (private vulnerability reporting do GitHub).

## Como conter

1. Segredo vazado: revogar/rotacionar a credencial na hora (o histórico do
   Git é permanente; apagar o commit não basta), depois remover do código.
2. Dependência comprometida: pinar na última versão anterior ao incidente,
   abrir o alerta do Dependabot e só atualizar após conferir tag, changelog
   e checksum no canal oficial (baseline A35/A36).
3. CI comprometido: desativar o workflow afetado, revogar tokens de CI e
   revisar os últimos commits e runs antes de reativar.

## Prazo

Crítico (segredo ativo, dependência maliciosa): contenção em até 24 h.
Alto: correção na próxima janela de trabalho. Melhoria: próximo ciclo.

## Como comunicar

Sem usuários com conta, a comunicação é o próprio repositório: issue ou
release note descrevendo o que houve, o que foi rotacionado/corrigido e a
versão segura. Se algum dado de terceiro tiver sido exposto, avisar o
titular pelo canal do SECURITY.md.

## Como registrar

Post-mortem curto no THREAT-MODEL.md (data, causa, contenção, correção e o
controle novo que impede a repetição — baseline viva, regra 26/27).
