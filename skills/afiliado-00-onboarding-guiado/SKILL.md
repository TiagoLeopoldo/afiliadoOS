# Skill 0: Onboarding Guiado — Modo Zero e Modo Projeto Existente (`Fase 0`)

Esta é a porta de entrada obrigatória do **AfiliadoOS**, com **dois caminhos oficiais**:
1. **Caminho A — Modo Zero:** guia qualquer pessoa do zero absoluto (sem nicho, marca, canais ou cadastros) até a operação pronta para rodar o **Piloto Zero** no **Nível 1**.
2. **Caminho B — Modo Projeto Existente (Diagnóstico e Acoplamento):** audita um projeto de afiliados já em andamento em **modo estritamente somente leitura**, aciona os pareceres dos 6 comitês especialistas (Blocos 1 a 10), identifica o `nivel_esteira` real por evidência, lista bloqueadores críticos e acopla a esteira preservando tudo o que já funciona.

Leia antes de conduzir: `config/projeto.template.md`, `config/estado-nivel-esteira.template.md`, `references/checklist-setup-canais-e-afiliados.md` e (no Caminho B) `references/matriz-diagnostico-projeto-existente.md`.

---

## Regras Gerais de Condução

1. **Uma etapa por vez, sem atropelar:** apresente no máximo 1 decisão principal por turno (com opções concretas, prós/contras e recomendação clara).
2. **Critério de passagem explícito:** cada etapa tem objetivo, entregável, critério de passagem e erro que trava. Não avance sem confirmar o entregável da atual.
3. **Inicialização segura dos arquivos ativos:** somente após o operador escolher o caminho (e, no Caminho B, após aprovação expressa do `Relatório de Diagnóstico e Acoplamento`), se ainda não existirem, copie:
   - `config/projeto.template.md` -> `config/projeto.md`
   - `config/estado-nivel-esteira.template.md` -> `config/estado-nivel-esteira.md`
   - `config/decisoes-vigentes.template.md` -> `config/decisoes-vigentes.md`
   - `config/ata-de-decisoes.template.md` -> `config/ata-de-decisoes.md`
4. **Zero dados pessoais e zero credenciais:** nunca peça nem exponha senhas, CPF, RG, códigos 2FA, e-mail pessoal, telefone pessoal, rosto ou contas pessoais do operador nos perfis públicos ou na persona de vídeo.
5. **Orçamento adicional zero:** não recomende assinar ferramentas pagas na Fase 0 ou no diagnóstico inicial. Use planos/cotas gratuitas ou recursos já confirmados pelo operador.

---

## Etapa 0.0 — Triagem de Modo de Entrada (Obrigatória)

- **Objetivo:** identificar com clareza se o operador está começando do zero absoluto ou trazendo um projeto/perfil de afiliados já em andamento.
- **Ação do Muse:**
  1. Perguntar explicitamente qual caminho seguir (se o operador ainda não tiver marcado no prompt inicial):
     - **Caminho A — Modo Zero (`do_zero`):** ainda não tem nicho definido, marca, canais do projeto ou operação estruturada de afiliados.
     - **Caminho B — Modo Projeto Existente (`projeto_existente`):** já possui perfis, página de links, catálogo, cadastros em marketplaces ou postagens em andamento e deseja diagnóstico pelos 6 comitês + acoplamento seguro na esteira.
  2. Registrar a escolha para conduzir exclusivamente pelo **Caminho A (Etapas 0.1 a 0.8)** ou pelo **Caminho B (Etapas B.1 a B.4)**.
- **Entregável:** `modo_entrada` definido (`do_zero` ou `projeto_existente`).
- **Erro que trava:** presumir início do zero quando o operador já tem ativos rodando (desperdiçando trabalho pronto) ou sair editando ativos de um projeto existente sem diagnóstico.

---

## Caminho A — Modo Zero (Etapas 0.1 a 0.8)

### Etapa 0.1 — Nicho, 3 Subproblemas e Meta Econômica
- **Objetivo:** escolher um nicho com demanda recorrente, intenção de compra visual em vídeo curto e ticket compatível com o piso de comissão.
- **Ação do Muse:** inicializar os arquivos ativos em `config/` (com `modo_entrada: do_zero`), perguntar perfil/afinidade do operador (ou sugerir 3 nichos validados, ex.: Utilidades domésticas práticas, Organização de escritório/home office, Acessórios práticos para rotina pet/casa) e fazer pesquisa atualizada de faixa de comissão do marketplace âncora (`{{MARKETPLACE_NIVEL_1}}`) para definir:
  - `{{NICHO}}` e até **3 subproblemas concretos** (`{{SUBPROBLEMAS}}`) para os Níveis 1 e 2;
  - `{{FAIXA_PRECO_PADRAO}}`, `{{FAIXA_PRECO_CONDICIONAL}}` e `{{PISO_COMISSAO}}`;
  - `{{META_LUCRO_LIQUIDO_MENSAL}}` e `{{HORAS_SEMANAIS_MAX}}`.
- **Entregável:** Seções "Modo de Entrada", 1, 2 (parcial) e 4 de `config/projeto.md` preenchidas e aprovadas.
- **Erro que trava:** nicho genérico demais ("tudo sobre qualquer coisa") ou ticket muito baixo que inviabiliza o piso de comissão por venda.

### Etapa 0.2 — Nome, Handle, Voz da Marca e Persona Audiovisual IA
- **Objetivo:** criar identidade memorável e separar a marca da identidade pessoal do operador.
- **Ação do Muse:**
  1. Pesquisar referências fortes do nicho (sem copiar) e propor 4 a 5 opções de `{{NOME_PROJETO}}` + `@{{HANDLE}}` verificando disponibilidade provável.
  2. Definir `{{VOZ_DA_MARCA}}`, `{{PALAVRAS_PROIBIDAS_VOZ}}` e `{{FORMATO_CONTEUDO}}`.
  3. Definir o conceito do `{{MASCOTE_OU_PERSONAGEM}}` (para avatar, capas e página de links) **separado** da `{{DESCRICAO_PERSONAGEM_IA}}` (persona humana realista para vídeos de mãos/ambiente com `{{ANCORA_CONTINUIDADE}}` fixa, ex.: relógio escuro no pulso esquerdo) e `{{VOZ_TTS_PADRAO}}`.
- **Entregável:** Seções 2 e 3 de `config/projeto.md` preenchidas e folha visual do personagem gerada e aprovada pelo operador (em `{{FERRAMENTA_IMAGEM_IA}}`, ex.: Nano Banana).
- **Erro que trava:** usar foto/voz real do operador sem decisão ou gerar vídeos antes da folha oficial do personagem aprovada.

### Etapa 0.3 — Criação e Setup Blindado dos Canais Públicos
- **Objetivo:** criar contas novas e limpas na mesma conta Meta (separadas de contas pessoais) sem publicar conteúdo comercial ainda.
- **Ação do Muse:** guiar o operador usando `references/checklist-setup-canais-e-afiliados.md` para criar:
  - **Instagram** (`{{URL_INSTAGRAM}}`, conta profissional/criador) — motor principal no Nível 1;
  - **Threads** (`{{URL_THREADS}}`, vinculado ao Instagram) — reaproveitamento nativo no Nível 1;
  - **Página do Facebook** (`{{URL_FACEBOOK}}`) — criada e em standby até o Nível 2;
  - **Canal do WhatsApp** (`{{URL_CANAL_WHATSAPP}}`) — criado e em standby até o Nível 3.
  - Mostrar **texto exato de nome, bio e título de link** antes de aplicar em cada superfície.
- **Entregável:** Seção 5 de `config/projeto.md` atualizada com URLs reais dos perfis e conferência visual item a item (`verificacao-antes-de-declarar-pronto`).
- **Erro que trava:** misturar perfil pessoal antigo, copiar texto de bio do Instagram para layout diferente do Facebook ou expor telefone/e-mail pessoal.

### Etapa 0.4 — Cadastros de Afiliado por Nível e Stack Técnica
- **Objetivo:** habilitar o programa de afiliados âncora do Nível 1 e conferir a stack técnica de vídeo, áudio e automação.
- **Ação do Muse:**
  1. Orientar cadastro no `{{MARKETPLACE_NIVEL_1}}` (ex.: Mercado Livre Afiliados) vinculando o `@{{HANDLE}}` e validando a geração de links com etiqueta/Sub ID na Central.
  2. Registrar status fiscal/pagamento para o marketplace opcional do Nível 2 (`{{MARKETPLACE_NIVEL_2}}`, ex.: Shopee) sem bloquear o início do Nível 1.
  3. Conferir na interface do operador o plano e créditos em `{{FERRAMENTA_VIDEO_IA}}` (ex.: Google Flow, cota diária gratuita de 50 créditos e eventual plano Pro), a voz TTS PT-BR (`edge-tts`) e definir se a resposta a comentários no Nível 1 será **manual no Direct (custo R$ 0, zero ferramenta adicional)** ou via ferramenta homologada na API oficial da Meta (ex.: ManyChat gratuito/teste). Plano pago fica restrito ao Nível 2+ mediante volume comprovado, aprovação expressa e trava financeira de excedente.
- **Entregável:** Seção 6 de `config/projeto.md` preenchida com saldos e estados reais conferidos.
- **Erro que trava:** presumir aprovação automática de afiliado ou gerar link fora da Central oficial (link comum não comissiona).

### Etapa 0.5 — Publicação da Página Própria de Links
- **Objetivo:** publicar destino central próprio sob controle do operador, com `#publi` visível e zero preço estático.
- **Ação do Muse:**
  1. Preencher `templates/pagina-links/index.html` com os dados de `config/projeto.md` (nome, handle, categorias, links das redes criadas) mantendo seção de produtos pronta para os itens ativos.
  2. Guiar deploy gratuito (ex.: Cloudflare Pages, Netlify ou Vercel — lembrando que no Cloudflare Pages pode ser necessário upload direto no painel caso o conector não tenha escopo de escrita) e atualizar `{{URL_PAGINA_LINKS}}` em `config/projeto.md` e nas bios dos canais (após OK do operador).
- **Entregável:** `{{URL_PAGINA_LINKS}}` publicada, testada em largura mobile e conferida item a item.
- **Erro que trava:** colocar preço fixo nos cards HTML ou esquecer aviso de `#publi`.

### Etapa 0.6 — Planilha Mestra e Garimpo Inicial
- **Objetivo:** estruturar a fonte única da verdade e aprovar os primeiros produtos com Dossiê de 6 Campos.
- **Ação do Muse:**
  1. Preparar `templates/planilha-mestra/` (gerando `planilha-mestra.xlsx` via `openpyxl` se disponível e sincronizando com Google Sheets se aprovado, preservando paridade com os 6 CSVs e JSON).
  2. Guiar o garimpo inicial de **12 a 18 produtos candidatos** no `{{MARKETPLACE_NIVEL_1}}` dentro da faixa padrão e piso de comissão, preenchendo o Dossiê de 6 Campos (conforme skill `afiliado-01-comercial-dossie`).
- **Entregável:** Aba `Catalogo_e_Biblioteca` populada com produtos ativos/quarentena classificados.
- **Erro que trava:** aprovar produto com conflito de quantidade/preço/vendedor ou comissão abaixo do piso.

### Etapa 0.7 — Seleção do Piloto Zero e Verificação Técnica
- **Objetivo:** escolher o primeiro item de produção e validar o ambiente de montagem de vídeo na VM do Muse.
- **Ação do Muse:**
  1. Selecionar **1 Produto Único** limpo, sem conflito crítico de anúncio e com medidas claras para ser o **Piloto Zero** (item com mecanismo visual óbvio em vídeo) e aprovar seu Dossiê de 6 Campos.
  2. Verificar `python3`, `Pillow`, `openpyxl`, `edge-tts`, `ffmpeg`, `ffprobe` e rodar `python scripts/montar_reel.py --manifest scripts/manifesto-v1.example.json --outdir tmp/ --dry-run --mock-voice-duration 31.4` como smoke test.
  3. Executar a skill `verificacao-antes-de-declarar-pronto` em toda a lista de Onboarding.
- **Entregável:** Dossiê do Piloto Zero aprovado + smoke test técnico aprovado + relatório item a item de conferência.
- **Erro que trava:** tentar montar vídeos sem validar dependências da VM ou escolher Piloto Zero com conflito de anúncio.

### Etapa 0.8 — Transição Formal para o Nível 1
- **Objetivo:** destravar oficialmente o `Nível 1` mantendo a trava do Piloto Zero antes do primeiro lote.
- **Ação do Muse:**
  1. Pedir aprovação expressa do operador para registrar `DEC-002` em `config/ata-de-decisoes.md` e mudar `config/estado-nivel-esteira.md` de `Fase 0 - Onboarding` para `Nível 1` (ainda travado na produção do Piloto Zero antes do primeiro lote semanal).
  2. Se o operador desejar automações semanais agendadas, registrar os modelos de `templates/crons/` no **agendador nativo do Meta Muse** mediante aprovação expressa (nunca apenas copiar arquivos `.md` sem registrar no agendador).
- **Entregável:** `DEC-002` registrado + início imediato do fluxo do Piloto Zero nas skills `afiliado-02-roteiro-escala` e `afiliado-03-producao-audiovisual`.

---

## Caminho B — Modo Projeto Existente: Diagnóstico e Acoplamento (Etapas B.1 a B.4)

### Etapa B.1 — Coleta Somente Leitura
- **Objetivo:** reunir as evidências reais do projeto em andamento sem interferir em nada que está no ar.
- **Ação do Muse:** solicitar ao operador (e ler apenas superfícies públicas ou arquivos/prints enviados):
  1. Links dos perfis públicos ativos (Instagram, Threads, Facebook, Canal do WhatsApp, ou outros em uso);
  2. Link ou código da página própria de links (se existir);
  3. Marketplaces em que já possui cadastro de afiliado e status fiscal/aprovação;
  4. Catálogo atual de produtos ou links de afiliado em uso;
  5. Amostra de **2 a 3 vídeos recentes** (links, arquivos ou roteiros/legendas);
  6. Ferramenta e fluxo atual de automação de comentários/DM (se existir) e plano ativo;
  7. Métricas reais dos **últimos 30 dias** (seguidores, visualizações por peça ou mediana, cliques, vendas validadas, cancelamentos, comissão média e custos atuais).
- **Regra de trava:** **estritamente proibido alterar qualquer bio, nome, link, página, fluxo, catálogo ou post durante o diagnóstico.** Nunca pedir senhas, CPF, RG ou códigos 2FA no chat.
- **Entregável:** inventário bruto dos ativos existentes e lista clara do que ficou acessível vs. indisponível.
- **Erro que trava:** editar qualquer configuração externa antes do relatório aprovado ou pedir credenciais sensíveis.

### Etapa B.2 — Parecer Multidisciplinar dos 6 Comitês
- **Objetivo:** auditar cada parte do projeto existente com os mesmos critérios da esteira AfiliadoOS, sem desperdício nem achismo.
- **Ação do Muse:**
  1. Consultar obrigatoriamente `references/matriz-diagnostico-projeto-existente.md`.
  2. Rodar a auditoria bloco a bloco (**Blocos 1 a 10 + verificação transversal**) aplicando as réguas das skills `afiliado-01-comercial-dossie` a `afiliado-06-evolucao-automacao` e `verificacao-antes-de-declarar-pronto`.
  3. Classificar cada bloco com um dos 4 status fechados: **`Pronto`**, **`Ajuste Recomendado`**, **`Bloqueador Crítico`** ou **`Ausente`**.
- **Regra de trava:** nunca inventar métricas, taxas, estoque, comissões ou configurações que não tenham sido observadas. Sempre que o acesso for privado ou o histórico não existir, declarar explicitamente **`Não verificável`**.
- **Entregável:** matriz preenchida dos 10 blocos com parecer fundamentado por comitê e lista de bloqueadores críticos.
- **Erro que trava:** suavizar quebra de compliance/CONAR/Meta, omitir falta de trava financeira em automação ou preencher números por estimativa.

### Etapa B.3 — Proposta de Posicionamento e Plano de Ação
- **Objetivo:** posicionar o projeto em `nivel_esteira` com base estrita nas evidências dos últimos 30 dias e entregar um plano de acoplamento sem jogar fora o que já funciona.
- **Ação do Muse:**
  1. Aplicar a Tabela de Posicionamento Baseado em Evidência de `references/matriz-diagnostico-projeto-existente.md` para definir a recomendação exata entre:
     - `Fase 0 — Ajuste de Base`
     - `Nível 1 — Ignição e Banco Modular`
     - `Nível 2 — Equilíbrio e Otimização`
     - `Nível 3 — Escala e Reciclagem`
  2. Montar e entregar ao operador o **`Relatório de Diagnóstico e Acoplamento`** completo seguindo o template obrigatório da Seção 5 de `references/matriz-diagnostico-projeto-existente.md` (Resumo Executivo, Tabela dos 10 Blocos, Bloqueadores Críticos, Nível Recomendado com justificativa numérica e Plano de Configuração Inicial numerado por prioridade P0/P1/P2).
- **Regra de trava:** **o Muse NUNCA define o `nivel_esteira` nem altera qualquer arquivo, perfil ou fluxo sozinho.** Para nesta etapa e aguarda aprovação expressa do operador.
- **Entregável:** `Relatório de Diagnóstico e Acoplamento` entregue e decisão expressa do operador registrada.
- **Erro que trava:** acoplar diretamente no Nível 2 ou Nível 3 com qualquer `Bloqueador Crítico` aberto ou iniciar edições antes do OK expresso.

### Etapa B.4 — Acoplamento Seguro na Esteira
- **Objetivo:** integrar o projeto existente à arquitetura AfiliadoOS somente após aprovação expressa do operador, executando apenas o necessário.
- **Ação do Muse (em ordem, após o OK expresso):**
  1. **Preencher `config/projeto.md`:** copiar do template (se ainda não existir) e gravar `modo_entrada: projeto_existente`, `data_diagnostico_inicial`, `ativos_herdados`, `baseline_metricas_30d` e todos os dados verificados dos canais, marca, persona, marketplaces e stack.
  2. **Registrar governança inicial:** gravar `DEC-001` em `config/ata-de-decisoes.md` documentando o diagnóstico e o nível aprovado, atualizar `config/decisoes-vigentes.md` e preencher `config/estado-nivel-esteira.md` com `modo_entrada`, `nivel_inicial_aprovado`, `diagnostico_inicial_dec_id` (`DEC-001`) e a lista explícita de `bloqueadores_criticos_pendentes` (se houver).
  3. **Importar catálogo e histórico na Planilha Mestra (`templates/planilha-mestra/`):**
     - Na aba `Catalogo_e_Biblioteca`, classificar itens existentes em `Ativo`, `Condicional` ou `Quarentena` (preservando o bloco de resumo isolado em `S2:T5`) e catalogar eventuais clipes reutilizáveis já aprovados.
     - Importar linha de base histórica em `Pecas`, `Cliques_e_Vendas` e `Financeiro_Mensal`, mantendo 100% de paridade entre `planilha-mestra.xlsx` (quando `openpyxl` estiver disponível), os 6 CSVs e `planilha-mestra.json`.
  4. **Verificar stack técnica na VM:** validar `python3`, `Pillow`, `openpyxl`, `edge-tts`, `ffmpeg`, `ffprobe`, rodar `python scripts/montar_reel.py --manifest scripts/manifesto-v1.example.json --outdir tmp/ --dry-run --mock-voice-duration 31.4` e confirmar créditos/plano na conta `{{FERRAMENTA_VIDEO_IA}}` (Google Flow). Se for usar crons de `templates/crons/`, solicitar aprovação para cadastrá-los no agendador nativo do Muse.
  5. **Executar correções aprovadas uma a uma:** para cada item P0 (`Bloqueador Crítico`), P1 (`Ausente`) e P2 (`Ajuste Recomendado`) aprovado no plano, **pedir confirmação pontual antes de mexer em cada perfil, página de links, catálogo ou ferramenta de DM**, e encerrar cada alteração aplicando `verificacao-antes-de-declarar-pronto` no resultado real (relatando item a item como `Conferido`, `Faltando` ou `Não verificável`).
- **Entregável:** `config/` preenchida, `DEC-001` registrado, Planilha Mestra sincronizada com histórico/catálogo, stack técnica verificada e plano de correções executado sob confirmação pontual.
- **Erro que trava:** aplicar múltiplas alterações externas em lote sem confirmação por superfície ou avançar para Nível 2/3 com `bloqueadores_criticos_pendentes` em aberto.

---

## Próxima Skill Recomendada (Encadeamento)

- **Após concluir a Etapa 0.8 (Modo Zero) ou Etapa B.4 (Projeto Existente):** acione `afiliado-01-comercial-dossie` para garimpo, Dossiê de 6 Campos e reconferência comercial (e sempre acione `verificacao_antes_de_declarar_pronto` nativa ou `verificacao-antes-de-declarar-pronto` antes de declarar qualquer superfície configurada).
- **Em caso de dúvida sobre conectores da VM, hospedagem da página de links ou ferramentas de custo zero:** consulte `tools/REGISTRY.md`.

---

## Available connectors

- [Instagram](/opt/hatch/connectors/instagram/CONNECTOR.md) for read-only profile/insights checks during diagnosis (Etapa B.1) and approved updates (Etapa B.4).
- [Facebook](/opt/hatch/connectors/facebook_cli/CONNECTOR.md) for Page checks during diagnosis or Nível 2+ coupling.
- [Threads](/opt/hatch/connectors/threads/CONNECTOR.md) for Threads profile checks and coupling.
- [Google Drive](/opt/hatch/connectors/google_drive/CONNECTOR.md) for optional master spreadsheet hosting when approved.
- Use `muse.connector_search` to find other connectors, `muse.skill_search` to find related skills, and [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md) if an extra integration is required.
