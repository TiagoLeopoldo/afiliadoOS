# Estado Atual da Esteira (`nivel_esteira`)

> Arquivo template. Na inicialização (Caminho A — Modo Zero, ou Caminho B — Acoplamento de Projeto Existente após aprovação expressa do diagnóstico), o Meta Muse copia para `config/estado-nivel-esteira.md`.
> **Regra absoluta:** o Muse nunca define nem avança `nivel_esteira` sozinho. Enquanto houver qualquer item em `bloqueadores_criticos_pendentes`, é **proibido propor avanço para Nível 2 ou Nível 3**. Quando os gatilhos do nível vigente forem batidos e não houver bloqueadores abertos, o Muse apresenta os números verificados e solicita aprovação expressa de `{{NOME_OPERADOR}}`, registrando um novo `DEC-XXX` na ata.

- **nivel_esteira:** `Fase 0 - Onboarding`
- **modo_entrada:** `{{MODO_ENTRADA}}` *(`do_zero` | `projeto_existente`)*
- **nivel_inicial_aprovado:** `{{NIVEL_INICIAL_APROVADO}}` *(`Fase 0 - Onboarding` | `Fase 0 - Ajuste de Base` | `Nível 1` | `Nível 2` | `Nível 3`)*
- **diagnostico_inicial_dec_id:** `{{DIAGNOSTICO_INICIAL_DEC_ID}}` *(ex.: `DEC-001` no acoplamento de projeto existente, ou `Não aplicável - início do zero`)*
- **bloqueadores_criticos_pendentes:**
  - `{{BLOQUEADORES_CRITICOS_PENDENTES}}` *(lista explícita de bloqueadores críticos em aberto; usar `Nenhum` apenas quando zerados e conferidos. Enquanto houver qualquer item aqui, é proibido propor avanço para Nível 2 ou Nível 3)*
- **Status atual:** Aguardando conclusão guiada da Etapa 0.0 (`afiliado-00-onboarding-guiado`) e aprovação inicial do operador.
- **Folha oficial do personagem de IA:** Não gerada / Pendente de aprovação
- **Piloto Zero:** Não selecionado / Não produzido (ou `Dispensado por histórico validado aprovado em {{DIAGNOSTICO_INICIAL_DEC_ID}}`)
- **Produção em lote e agendamento:** Bloqueados até aprovação expressa do Piloto Zero (no Modo Zero) ou conclusão do acoplamento e eliminação dos bloqueadores críticos P0 (no Modo Projeto Existente)

---

## Mapa de Progressão e Critérios de Transição

| Nível | Objetivo Central | Cadência Semanal | Canais Ativos | Gatilho para Propor Próximo Nível |
|---|---|---|---|---|
| **Fase 0 - Onboarding / Ajuste de Base** | Modo Zero: definir nicho, marca, canais, cadastros, página de links, planilha e Piloto Zero. Projeto Existente: zerar `bloqueadores_criticos_pendentes` e completar itens `Ausente` essenciais. | 0 (apenas Piloto Zero ou ajustes P0/P1) | Setup inicial / correção limpa sem escalar | Checklist de base 100% + `bloqueadores_criticos_pendentes: Nenhum` + aprovação expressa (`DEC-XXX`) |
| **Nível 1: Ignição e Banco Modular** | Estabilizar rotina, validar qualidade no ar e abastecer a Biblioteca Modular de Clipes | 4 Reels/semana (3 Únicos + 1 Lista) | Instagram + Threads (DM manual ou ManyChat gratuito/teste) | 2 semanas seguidas sem atraso/quebra + 8 a 10 produtos catalogados na Biblioteca Modular + primeiros cliques e comentários qualificados + zero bloqueadores críticos |
| **Nível 2: Equilíbrio e Otimização** | Converter Biblioteca Modular em volume de cliques e primeiras vendas com baixo gasto de créditos | 6 Reels/semana (mix 50/50 ou 60/40) | Instagram + Threads + Facebook (apenas vencedores) | Portão de 30 dias batido: 20 Reels acumulados, mediana >= 400 views (ou 3 > 2 mil), 120 a 150 cliques e >= 1 venda validada + zero bloqueadores críticos |
| **Nível 3: Escala e Reciclagem** | Escalar cliques qualificados e comissão validada rumo à meta mensal de lucro líquido | 6 Reels/semana (mix vencedor + reciclagem) | Instagram + Threads + Facebook + WhatsApp (com demanda real) | Portões de 60 e 90 dias (rumo a R$ 500+ Lucro Líquido de Caixa e R$ 650 comissão validada) |
