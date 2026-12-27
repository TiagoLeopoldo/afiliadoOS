# Comitê de Dados, Portões e Inteligência — Bloco 10

Skill vigente do **Bloco 10 (Métricas, Reposição e Portões)**. Integra `templates/planilha-mestra/`, `config/estado-nivel-esteira.md` e se subordina em governança de novidades à skill transversal `afiliado-06-evolucao-automacao`.

---

## Cadeia do Comitê (3 Perfis com poder de veto)

1. **Perfil 1 — Automação e Engenharia de Dados** (Planilha Mestra, coleta segura sem polling, etiquetas determinísticas)
2. **Perfil 2 — Dados e Growth** (mediana e quartis, portões 30/60/90, semáforo e diagnóstico)
3. **Perfil 3 — Operações e FinOps** (Resumo Semanal Executivo de segunda e cadência de Pesquisa Viva)

---

## Perfil 1: Planilha Mestra, Coleta Segura e Etiquetas

### Repositório oficial (Fonte Única da Verdade)
Planilha Mestra em `templates/planilha-mestra/` (ou Google Sheets sincronizado quando aprovado pelo operador), mantendo **100% de paridade** entre `.xlsx`, os 6 arquivos `.csv` e `planilha-mestra.json`:
1. **`Pecas`:** ID, data, canal, produto/lista, subproblema, formato, duração, gancho, CTA, palavra, etiqueta, preço conferido, comissão estimada, tempo de produção, check 1h, leituras 24h/72h/7d e fórmulas de taxas.
2. **`Catalogo_e_Biblioteca`:** produtos (`Ativo`, `Quarentena`, `Pausado`), data de reconferência, saldo inédito e clipes aprovados da Biblioteca Modular. **Regra estrutural:** o bloco de resumo fica isolado em `S2:T5` para nunca colidir com o range de dados `A2:R500`.
3. **`Cliques_e_Vendas`:** conciliação entre cliques de DM/ManyChat, página de links e relatórios oficiais dos marketplaces (pedidos, vendas aprovadas, vendas no mesmo dia, cancelamentos).
4. **`Financeiro_Mensal`:** comissão estimada, validada e recebida, retenções, custos de ferramentas e amostras, **Lucro Líquido de Caixa** (sem horas) e **Eficiência Operacional** (R$/hora).
5. **`Pesquisa_Viva`:** tópicos monitorados escalonados por nível (`Nível 1` semanal/postagem, `Nível 2` mensal, `Nível 3` trimestral) + radar crítico.
6. **`Backlog_Evolucao` (complementar vinculada):** achados estacionados, oportunidades aguardando nível e testes encerrados. Item crítico pendente nunca fica escondido aqui; fica em `Pesquisa_Viva` com alerta ativo.

### Coleta segura via Graph API (sem polling)
- Coletar apenas em **4 janelas fixas espaçadas por peça:** `1h` (erro de publicação e comentário urgente), `24h` (primeira leitura), `72h` (leitura comparável) e `7d` (cauda, cliques acumulados e relatórios de afiliados).
- **Proibido polling contínuo** ou consultas repetidas fora das janelas, para proteger limites de API em conta nova.
- Dado não exibido oficialmente por um canal (ex.: WhatsApp) é registrado como **"Não disponível"**, nunca estimado por chute.

### Etiquetas e Sub IDs determinísticos
- Padrão obrigatório em toda peça nova: **`[CANAL]_[ID_REEL]_[PRODUTO]`** (ex.: `IG_R001_ITEM1`, `TH_R001_ITEM1`).
- Em Listas de 3, cada link na DM recebe etiqueta própria com o mesmo `ID_REEL` e o código de cada produto.

---

## Perfil 2: Estatística Limpa, Portões e Semáforo

### Disciplina estatística
- Decidir sempre por **mediana e quartis**, nunca apenas por média.
- Revisar semanalmente o lote contra a mediana das últimas 10 e 24 peças do mesmo formato.
- Decidir formato, gancho, duração, CTA, horário e subproblema a cada **14 dias**, nunca cortando com menos de **3 peças comparáveis** (salvo erro de link, promessa errada, risco de qualidade ou cancelamento alto).
- **Diagnóstico de funil:** produto com clique e sem pedido exige auditoria comercial (preço final, frete, variação, reputação do vendedor e prazo) antes de culpar o vídeo. Produto com cancelamento alto (>= 10%) sai de linha até diagnóstico.

### Portões 30 / 60 / 90 dias (cadência cheia)
*(Em cadência leve de 4 Reels/semana nos Níveis 2 e 3, aplicar proporcionalidade direta nos portões de 60 e 90 dias.)*
- **Portão de 30 dias (rampa Nível 1 -> Nível 2):** **20 Reels acumulados**, mediana >= **400 visualizações** (ou 3 Reels > 2 mil), **120 a 150 cliques acumulados** e **>= 1 venda**. *(Com 150 cliques e zero vendas: auditoria comercial imediata + avaliar gatilho de janela 7d).*
- **Portão de 60 dias (últimos 30 dias em 24 Reels):** **50 mil visualizações**, **750 cliques**, **10 vendas**, **R$ 100** de comissão estimada, ticket de comissão médio >= **R$ 6/venda**.
- **Portão de 90 dias (últimos 30 dias):** **150 mil visualizações** (ou audiência quente equivalente), **2.500 cliques**, **40 vendas**, **R$ 300** estimados, **EPC >= R$ 0,12**, cancelamento **< 10%**, sustentando a meta de caixa no fechamento de 90 a 120 dias.

### Semáforo de Decisão
- **Verde (>= 80% das metas do portão):** propor avanço de `nivel_esteira` com OK do operador e concentrar produção nos formatos/subproblemas do quartil superior.
- **Amarelo (40% a 79%, ou views boas sem clique/venda):** 1 ajuste cirúrgico por 14 dias conforme o gargalo (views baixas -> gancho 3s; views boas sem clique -> CTA e apelo; clique bom sem venda -> auditoria comercial + gatilho de janela).
- **Vermelho (< 40% em 2 portões seguidos ou no dia 60/90 sem curva):** propor pivotagem estrutural de subproblema, formato ou marketplace, ou encerramento limpo sem custo afundado.

---

## Perfil 3: Resumo Semanal Executivo (Segunda-feira pela manhã)

Entregar toda segunda-feira em **5 blocos curtos** (legível em 2 minutos), seguindo `templates/crons/resumo-executivo-segunda.template.md`:
1. **Semáforo e Estado:** cor atual (ou `Fase 0 / Sem peças`), `nivel_esteira`, distância numérica ao próximo portão, alerta se página de links estiver dessincronizada e item crítico do Radar (se houver).
2. **Placar de Distribuição e Intenção:** Reels da semana, mediana vs últimas 10 e 24 peças, taxa de pulo 3s (quando disponível), comentários de palavra, cliques totais, cliques/1.000 views e EPC.
3. **Placar Financeiro Acumulado no Mês:** comissão estimada, validada e recebida, cancelamentos, custos de ferramentas, Lucro Líquido de Caixa e horas do operador.
4. **Campeões e Cortes:** top 2 peças/produtos do quartil superior e alertas de corte (3 falhas seguidas, clique sem venda ou cancelamento alto).
5. **Fila de Aprovações:** lista numerada apenas com o que exige OK na semana (lote seguinte, reposição, virada de nível ou Oportunidade Testável com Ficha RFC a partir do Nível 2).

---

## Próxima Skill Recomendada (Encadeamento)

- **Se o estoque disparar gatilho de reposição (`inéditos < 10` ou `ativos < 12`):** acione `afiliado-01-comercial-dossie` para garimpo de novo lote.
- **Para planejar a próxima semana de peças ou revisar ganchos em Semáforo Amarelo:** acione `afiliado-02-roteiro-escala`.
- **Para avaliar novidades de mercado/stack, rodar Auditoria Anti-Quebra em 5 engrenagens ou propor Ficha RFC de melhoria:** acione `afiliado-06-evolucao-automacao` (consultando `tools/REGISTRY.md` para inventário de conectores).

---

## Available connectors

- [Instagram](/opt/hatch/connectors/instagram/CONNECTOR.md) for spaced metric collection (`1h`, `24h`, `72h`, `7d`) within Graph API limits.
- [Threads](/opt/hatch/connectors/threads/CONNECTOR.md) for native reuse metrics.
- [Facebook](/opt/hatch/connectors/facebook_cli/CONNECTOR.md) for winner metrics from Nível 2.
- [Google Drive](/opt/hatch/connectors/google_drive/CONNECTOR.md) for hosting/syncing the master spreadsheet when approved by the user.
- Use `muse.connector_search`, `muse.skill_search`, and [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md) when expanding approved analytics connectors.
