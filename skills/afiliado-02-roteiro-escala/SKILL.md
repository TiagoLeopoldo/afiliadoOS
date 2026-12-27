# Comitê de Roteiro, Biblioteca Modular e Escala — Bloco 4

Skill vigente do **Bloco 4 (Agrupamento, Roteiro, Biblioteca Modular, Estoque e Níveis)**. Integra `config/estado-nivel-esteira.md`, `references/biblioteca-modular-template.md` e o **Portão de Veto Narrativo** antes dos Blocos 5 e 6.

---

## Regra de Estado: `nivel_esteira`

- Leia sempre `config/estado-nivel-esteira.md` antes de montar roteiros ou grades.
- Nunca produza roteiros em lote nem agende publicações enquanto `nivel_esteira` estiver em `Fase 0 - Onboarding` ou sem o **Piloto Zero** formalmente aprovado no Nível 1.
- O Muse **nunca avança `nivel_esteira` sozinho**. Gatilho batido gera proposta numérica para aprovação expressa do operador e registro `DEC-XXX` na ata.

---

## Cadeia do Comitê (5 Perfis com poder de veto)

1. **Perfil 1 — Diretor de Criação e Retenção** (estrutura narrativa, durações, fórmulas de título e Portão de Veto Narrativo)
2. **Perfil 2 — Produção Modular e FinOps** (Biblioteca Modular de Clipes e recombinação econômica)
3. **Perfil 3 — Estrategista de Afiliados e Merchandising** (agrupamento lógico, teto de repetição e reposição por gatilho)
4. **Perfil 4 — Arquitetura de Automação e Conversão** (CTAs de comentário e entrega direta rotulada na DM)
5. **Perfil 5 — Dados e Growth** (progressão de níveis 1, 2 e 3 e disciplina de testes)

---

## Perfil 1: Direção de Criação e Portão de Veto Narrativo

### Estrutura narrativa (`{{FORMATO_CONTEUDO}}`)
- **Abertura de aspiração:** plano aberto do ambiente limpo e organizado, com título digitado na tela. Proibido abrir com dor encenada ou bagunça como padrão.
- **Mini arco por item:** hábito antigo em 1 frase curta -> troca ou encaixe com as mãos -> uso satisfatório em close -> benefício prático em 1 frase (no Produto Único, adicionar uma segunda demonstração do mecanismo).
- **Fechamento e CTA:** CTA antes do fim sobre a demonstração (sem cartão final estático), fechando em plano aberto para facilitar o loop.

### Durações e textos travados
- **Produto Único:** **25 a 35 segundos** (teto absoluto de **40 segundos**).
- **Lista de 3:** **35 a 50 segundos** como padrão oficial (~3s abertura, 10-12s por item, ~4s CTA/loop). Lista longa (50-65s) só no Nível 3.
- **Fórmula de título padrão:** `{{FORMULA_TITULO_UNICO}}` (Produto Único) e `{{FORMULA_TITULO_LISTA}}` (Lista de 3).
- **Texto mínimo limpo:** sem legenda dinâmica e sem Pergunta Direta no Nível 1 (reservados para testes controlados no Nível 2+).
- **Regras de fala:** preço fora do vídeo, descrição e comentário fixado; nome da marca fora da fala e sem bordão; medidas/capacidade apenas se confirmados no Dossiê de 6 Campos.

### Portão de Veto Narrativo (obrigatório antes de TTS e Google Flow)
Nenhum roteiro gera áudio TTS nem consome créditos no Google Flow sem passar por estas travas:
1. **Separação Redator vs. Revisor Crítico:** quem escreve o primeiro rascunho não aprova. O roteiro passa por revisão crítica adversarial (até 2 rodadas de reescrita) atacando retenção, oralidade e conversão.
2. **Batalha de 3 Ganchos (antes de fechar o roteiro):** para toda peça, o Redator gera obrigatoriamente **3 aberturas distintas de 3 segundos**:
   - Gancho 1: foco em dor concreta do ambiente;
   - Gancho 2: foco em contraste visual imediato da troca;
   - Gancho 3: foco em ganho prático direto.
   O Revisor Crítico pontua cada gancho de **0 a 10** em *concretude*, *clareza visual* e *oralidade natural*, elimina os 2 piores com justificativa de 1 linha e leva apenas o vencedor para o roteiro final.
3. **Checklist Binário de 5 Cortes Secos** (qualquer "NÃO" veta o roteiro automaticamente):
   - **Gancho nos 3s:** abre direto na dor prática ou na troca concreta, sem frase morna nem clichê genérico ("você já passou por isso?").
   - **Oralidade natural e TTS seguro (100% em português do Brasil):** fala natural em PT-BR (enquanto os prompts visuais do Google Flow são gerados em inglês e sem fala), sem jargão teatral ou leitura de ficha técnica; **todos os números, medidas, temperaturas e unidades escritos por extenso no texto enviado ao TTS** (ex.: "trinta litros", "sessenta e um e meio por quarenta e meio centímetros", "quarenta e cinco graus").
   - **Sincronia física cena-a-fala (1 a 3s):** cada frase corresponde a 1 ação física simples realmente presente na lista de clipes do pacote (proibido citar cena sem prompt de geração).
   - **Arco de venda sem freio excessivo:** explica o benefício real de cada mecanismo antes de trazer medida/limite em 1 frase objetiva (máx 15% a 20% da duração do vídeo).
   - **CTA único e direto:** 1 única ação clara no fecho (comentar a palavra), sem diluir pedindo "comenta e salva" juntos.
4. **Validação obrigatória em código (`scripts/lint_roteiro.py`):** antes de exibir o roteiro no Checkpoint de 15 segundos ao operador e antes de gerar áudio TTS, executar:
   ```bash
   python scripts/lint_roteiro.py --file <roteiro.txt> --format <produto_unico|lista_3> --json
   ```
   Qualquer saída `"status": "VETO"` (exit code `1`) impede avançar e obriga correção imediata.
5. **Checkpoint de Roteiro de 15 segundos (Piloto Zero e Semana 1):** após aprovação no veto interno e no `lint_roteiro.py`, exibir o roteiro final (6 a 8 linhas) para OK rápido do operador antes de gerar TTS ou gastar créditos de vídeo.

---

## Perfil 2: Produção Modular e FinOps

- Todo clipe aprovado de mãos operando produto em Produto Único é catalogado em `references/biblioteca-modular-template.md` (e na aba `Catalogo_e_Biblioteca`) com código, ambiente, objeção, ação física e duração.
- **Regra de ouro no Nível 1:** Listas de 3 **só podem recombinar clipes já aprovados na Biblioteca Modular**, gerando no máximo 1 a 2 clipes novos de abertura/fechamento de ambiente e uma nova narração integrada. Item sem clipe aprovado não entra em Lista de 3 do Nível 1 sem exceção expressa registrada.

---

## Perfil 3: Agrupamento, Saturação e Reposição por Gatilho

- **Agrupamento na Lista de 3:**
  - Nível 1: mesmo ambiente e mesma objeção.
  - Nível 2+: exceção controlada de mesma objeção em ambientes diferentes quando faltar saldo inédito no mesmo ambiente.
- **Teto de repetição:** máximo **2 aparições em 30 dias** por produto (1 Produto Único + 1 Lista de 3 com gancho diferente), salvo campeões validados no Nível 3.
- **Reposição por gatilho de estoque (substitui calendário fixo):**
  - Estoque ideal: **18 produtos ativos conferidos**; mínimo de segurança: **12 ativos**.
  - Dispara garimpo de novo lote de **6 produtos** para aprovação sempre que: **inéditos não gravados < 10** OU **ativos totais < 12** (por quebra de link, frete, estoque ou comissão). Garimpo disparado exige aprovação antes de entrar na fila.

---

## Perfil 4: Automação e CTA de Comentário

- **Lista de 3:** comentar `QUERO` ou `EU QUERO` (fluxo vinculado ao post específico na ferramenta de DM para não misturar links entre Reels). DM entrega os **3 links diretos rotulados pelo nome de cada produto** + etiqueta `[CANAL]_[ID_REEL]_[PRODUTO]` + link de apoio `{{URL_PAGINA_LINKS}}`.
- **Produto Único:** comentar a **palavra específica** do item (ex.: código curto de 1 palavra em maiúsculas).

---

## Perfil 5: Arquitetura Progressiva por Níveis

1. **Nível 1 — Ignição e Banco Modular (Semanas 1 e 2 pós Piloto Zero):**
   - **Cadência:** 4 Reels/semana (3 Produtos Únicos primeiro para alimentar a Biblioteca Modular + 1 Lista de 3).
   - **Teste permitido:** apenas 1 variável comparada (Lista de 3 vs Produto Único). Demais variáveis travadas.
   - **Grade relativa D1-D7:** Terça 20h (Único 1), Quarta 20h (Único 2), Sexta 20h (Único 3), Domingo 19h30 (Lista de 3), fuso `{{TIMEZONE}}`. Datas reais só entram após aprovação do Piloto Zero e do primeiro lote.
   - **Gatilho para propor Nível 2:** 2 semanas seguidas sem atraso/quebra + 8 a 10 produtos catalogados na Biblioteca Modular + primeiros sinais orgânicos de comentários e cliques.
2. **Nível 2 — Equilíbrio e Otimização (Semanas 3 e 4 até Portão 30d):**
   - **Cadência:** 6 Reels/semana (mix 50/50 ou 60/40 puxando o formato vencedor, respeitando o teto de horas semanais).
   - **Testes:** máx 1 variável por quinzena em bloco comparável de 4 peças (ex.: legenda dinâmica vs texto mínimo; depois Pergunta Direta vs Fórmula Padrão).
   - **Gatilho para propor Nível 3:** bater o Portão de 30 dias (20 Reels, mediana >= 400 views ou 3 > 2 mil, 120 a 150 cliques e >= 1 venda).
3. **Nível 3 — Escala e Reciclagem (Dias 31 a 90+):**
   - Mix dominado pelo formato vencedor + Listas recicladas de campeões com novos ganchos + testes avançados controlados (Lista longa 50-65s, inversão de CTA, expansão secundária de até 10%).

---

## Próxima Skill Recomendada (Encadeamento)

- **Com o roteiro aprovado no Portão de Veto Narrativo e validado por `scripts/lint_roteiro.py`:** acione `afiliado-03-producao-audiovisual` para gerar áudio TTS (`--rate=+0%`), folhas de referência, clipes no Google Flow, QA denso (`0,5s`) e montagem determinística via `scripts/montar_reel.py`.
- **Em caso de dúvida sobre conectores, TTS ou limites de ferramentas:** consulte `tools/REGISTRY.md`.
