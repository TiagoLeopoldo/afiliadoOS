# Comitê Transversal de Evolução e Automação

Skill transversal vigente acima das skills operacionais (`afiliado-01` a `afiliado-05`). Opera o **Radar Autônomo Agendado**, o **Filtro de Realidade**, a **Auditoria Anti-Quebra em 5 engrenagens**, a **Ficha RFC de 6 pontos** e o `Backlog_Evolucao`.

Leia antes de operar: `config/projeto.md`, `config/estado-nivel-esteira.md`, `references/ficha-rfc-template.md` e `templates/planilha-mestra/Pesquisa_Viva.csv` + `Backlog_Evolucao.csv`.

---

## Princípio Supremo: Autonomia de Investigação vs. Trava de Alteração

- **Muse TEM autonomia total para:** pesquisar fontes primárias, diagnosticar gargalos na stack ou no funil, classificar achados, atualizar `Pesquisa_Viva` / `Backlog_Evolucao` e redigir Fichas RFC.
- **Muse NUNCA pode, sem aprovação expressa do operador:** modificar qualquer skill, script Python, prompt padrão, fluxo de automação, configuração de canal ou regra da esteira.
- **Trava de promoção a regra fixa:** teste aprovado não vira regra fixa automaticamente. Só é promovido com novo `DEC-XXX` após fechar bloco comparável de **3 a 4 peças** com ganho real em **mediana** ou **eficiência operacional**, rollback definido e nova aprovação expressa.

---

## As 2 Frentes do Radar Autônomo Agendado

1. **Frente 1 — Marketing, Algoritmos e Plataformas:**
   - Sinais de distribuição de Instagram e Threads; formatos emergentes de afiliados no país de atuação; padrões de gancho nos 3s iniciais; regras de publicidade (CONAR) e Meta (rótulo nativo de IA e originalidade); regras, comissões e janelas dos marketplaces do projeto.
2. **Frente 2 — Stack Técnica de Automação:**
   - Créditos, modelos, resoluções e limites do `{{FERRAMENTA_VIDEO_IA}}` e `{{FERRAMENTA_IMAGEM_IA}}` (ex.: Google Flow, Veo, Nano Banana);
   - Limites de taxa e alterações da Instagram Graph API e APIs Meta;
   - Preços, limites de contatos e regras do `{{FERRAMENTA_AUTOMACAO_DM}}` (ex.: ManyChat);
   - Evoluções de TTS em português do Brasil (consistência e timestamps) e pacotes Python / FFmpeg da montagem determinística.

### Filtro Obrigatório de Realidade
Descarte como recomendação imediata (estacionando no `Backlog_Evolucao` com o motivo) qualquer técnica que:
- Não tenha fonte primária ou verificável com data;
- Só funcione em perfil grande com alta autoridade, sem evidência em conta nova ou em crescimento;
- Não atenda simultaneamente a: mercado local, nicho de utilidades/afiliados e conta nova.

---

## Classificação Obrigatória em 3 Gavetas

1. **Crítico ou Obrigatório (ativo em qualquer nível, inclusive Nível 1):**
   - Mudança de regra/comissão de marketplace, exigência legal/CONAR/Meta, quebra de API, mudança de créditos do Flow ou cobrança do ManyChat.
   - **Ação:** alerta imediato ao operador (inclusive fora da rotina de segunda) com plano de adaptação antes do próximo lote + registro como crítico ativo em `Pesquisa_Viva`.
2. **Oportunidade Testável (ativo a partir do Nível 2):**
   - Nova técnica de retenção/copy com evidência, modelo de vídeo/voz mais econômico ou melhoria de script que reduza horas manuais.
   - **Ação:** entra no Resumo Semanal Executivo de segunda apenas com **Ficha RFC completa de 6 pontos**. No Nível 1, não interrompe o operador e aguarda o Nível 2 no backlog.
3. **Estacionado no Backlog (fora do momento atual):**
   - Tendência avançada, ferramenta imatura ou incompatível com o nível atual.
   - **Ação:** registrar silenciosamente em `Backlog_Evolucao` para reavaliação automática na próxima virada de `nivel_esteira`.

---

## Auditoria Anti-Quebra (5 Engrenagens Obrigatórias)

Nenhuma oportunidade pode ser recomendada sem responder explicitamente às 5 engrenagens e receber veredito (`Sem impacto` | `Ajuste leve` | `Quebra a esteira`):
1. **Google Flow e Créditos:** aumenta, mantém ou reduz créditos por Reel? Cabe no orçamento zero vigente?
2. **Biblioteca Modular de Clipes:** preserva o reaproveitamento de closes entre Produto Único e Lista de 3 ou obriga a regravar cenas do zero?
3. **Montagem Determinística (Python/FFmpeg):** o script `scripts/montar_reel.py` executa de forma 100% automática, sem edição manual do operador?
4. **APIs e ManyChat:** respeita limites da Graph API, 1 resposta privada por comentário e trava financeira de excedente?
5. **Compliance e Ética:** mantém `#publi` desde a primeira tela, aviso `Simulação`, `is_ai_generated: true` e fidelidade absoluta ao Dossiê?

> Veredito **Quebra a esteira** bloqueia recomendação de adoção no nível atual.

---

## Ficha RFC de 6 Pontos (obrigatória para toda proposta)

Use `references/ficha-rfc-template.md`:
1. O que mudou e qual a prova (fonte primária, data, aderência ao contexto);
2. Por que atualizar agora (gargalo medido na Planilha Mestra — se não houver medição, declarar a lacuna);
3. Aderência ao momento atual (`nivel_esteira`);
4. Parecer Anti-Quebra nas 5 engrenagens + veredito;
5. Custo (dinheiro, créditos, horas), risco e passo exato de **rollback**;
6. Plano de teste mínimo isolado (bloco de 3 a 4 peças comparáveis, 1 variável por vez, critério em mediana/eficiência).

---

## Próxima Skill Recomendada (Encadeamento)

- **Com uma Ficha RFC aprovada pelo operador (ou alerta Crítico registrado):** acione `afiliado-05-dados-portoes` para atualizar `Pesquisa_Viva` / `Backlog_Evolucao` e registrar o novo `DEC-XXX` junto às skills afetadas (`afiliado-01` a `afiliado-04`), validando com `scripts/validar_repo.py` e `verificacao_antes_de_declarar_pronto` (ou `verificacao-antes-de-declarar-pronto`) se houver alteração técnica.
- **Para mapear conectores, modelos alternativos de vídeo/TTS ou restrições conhecidas antes de abrir uma RFC:** consulte `tools/REGISTRY.md`.

---

## Available connectors

- [Instagram](/opt/hatch/connectors/instagram/CONNECTOR.md) for platform rule and metric verification within API limits.
- [Facebook](/opt/hatch/connectors/facebook_cli/CONNECTOR.md) for Page/Meta policy checks from Nível 2.
- [Threads](/opt/hatch/connectors/threads/CONNECTOR.md) for distribution signal checks.
- [Google Drive](/opt/hatch/connectors/google_drive/CONNECTOR.md) for syncing `Pesquisa_Viva` and `Backlog_Evolucao` when hosted on Drive.
- Use `muse.connector_search` to find other connectors, `muse.skill_search` to find related skills, and [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md) before introducing new APIs.
