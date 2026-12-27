# Modelo: Ficha RFC de 6 Pontos e Backlog de Evolução

Referência operacional da skill transversal `afiliado-06-evolucao-automacao`.

---

## Modelo de Ficha RFC (Pedido de Mudança)

```markdown
### RFC-[NUM] — [Título curto da proposta]
- **Gaveta:** Crítico/Obrigatório | Oportunidade Testável | Estacionado no Backlog
- **nivel_esteira atual:** [Nível vigente]

1. **O que mudou e qual a prova:**
   - Fonte primária e data: [URL/documento oficial — YYYY-MM-DD]
   - Aderência a mercado local, nicho e conta nova/em crescimento: [sim/parcial + justificativa]

2. **Por que atualizar agora (gargalo medido na Planilha Mestra):**
   - Indicador afetado: [ex.: Taxa de pulo 3s, Taxa de comentário, Cliques/1000, Créditos/Reel, Horas/semana]
   - Medição atual vs. período: [número real ou "Lacuna: ainda sem medição própria suficiente"]

3. **Aderência ao momento atual:**
   - Entra agora | Aguarda próximo nível | Vai ao Backlog — [justificativa]

4. **Parecer Anti-Quebra (5 Engrenagens):**
   - a) Google Flow e Créditos: [...]
   - b) Biblioteca Modular de Clipes: [...]
   - c) Montagem Determinística (`qa_denso.py` / `montar_reel.py`): [...]
   - d) APIs Meta e ManyChat: [...]
   - e) Compliance e Ética (`#publi`, `Simulação`, `is_ai_generated`): [...]
   - **Veredito:** Sem impacto | Ajuste leve | Quebra a esteira

5. **Custo, Risco e Rollback:**
   - Custo exato: R$ [0,00] | [X] créditos | [Y] min implementação
   - Risco principal: [...]
   - Rollback exato (como desfazer se a mediana piorar): [...]

6. **Plano de Teste Mínimo Isolado:**
   - Bloco controlado: 3 a 4 peças comparáveis mantendo 1 única variável alterada
   - Critério de vitória: ganho real em mediana própria ou redução de horas sem perda
   - Data prevista de fechamento do bloco: YYYY-MM-DD

- **Decisão do Operador:** [ ] Aprovar teste | [ ] Estacionar | [ ] Descartar | [ ] Pedir mais prova
- **Promoção a regra fixa:** somente após fechar bloco comparável com ganho real e novo `DEC-XXX`.
```

---

## Regras da Aba `Backlog_Evolucao`

- Toda entrada estacionada ou aguardando nível recebe 1 linha em `templates/planilha-mestra/Backlog_Evolucao.csv`.
- **Status permitidos:** `Estacionado`, `Aguardando nivel`, `Aguardando RFC`, `Em teste aprovado`, `Promovido a regra`, `Descartado com motivo`, `Rollback executado`.
- Na virada aprovada de `nivel_esteira`, o Muse reavalia automaticamente os itens estacionados e apresenta somente os que passarem no Filtro de Realidade e na Auditoria Anti-Quebra.
