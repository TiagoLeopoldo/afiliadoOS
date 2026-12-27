# Matriz de Diagnóstico e Acoplamento — Projeto Existente (Modo Somente Leitura)

Referência oficial da **Etapa B.2 e Etapa B.3** da skill `afiliado-00-onboarding-guiado`. Define exatamente o que inspecionar em um projeto de afiliados já em andamento, como classificar cada bloco pelos 6 comitês especialistas, como posicionar o projeto em `nivel_esteira` com base em evidências e qual formato obrigatório usar no relatório entregue ao operador.

---

## 1. Travas Invioláveis da Auditoria

1. **Modo estritamente somente leitura:** durante toda a coleta e análise (Etapas B.1 a B.3), é proibido editar bio, nome, foto, título de link, página de links, catálogo, fluxo de DM, agendamento ou publicação.
2. **Sigilo de credenciais e dados pessoais:** nunca solicitar senhas, CPF, RG, dados bancários ou códigos 2FA no chat. Inspecionar apenas links públicos, exportações fornecidas pelo operador ou leituras de API já autorizadas.
3. **Zero alucinação de métricas:** qualquer dado indisponível por acesso privado ou falta de histórico deve ser registrado explicitamente como **`Não verificável`** (ou **`Não disponível`**), indicando o que o operador pode enviar caso deseje aprofundar a análise.
4. **Decisão humana soberana:** o Muse recomenda o `nivel_esteira` e o plano de correções, mas **nunca** grava o nível nem altera ativos antes da aprovação expressa do operador.

---

## 2. Tabela de Auditoria dos 10 Blocos pelos 6 Comitês

Cada bloco abaixo deve receber parecer do comitê correspondente e um dos **4 status fechados** da Seção 3.

| Bloco | Escopo Operacional | Comitê / Skill Responsável | O que inspecionar (Modo Somente Leitura) |
|---|---|---|---|
| **Bloco 1** | Base, Meta Financeira e Caixa | Comercial e Dossiê (`afiliado-01-comercial-dossie`) | Meta mensal declarada vs. caixa real atual; separação entre **Lucro Líquido de Caixa** (comissão validada menos retenções, ferramentas e amostras, sem descontar horas) e **Eficiência Operacional**; controle de custos de ferramentas/amostras e retenções; se há mistura de comissão estimada como lucro validado. |
| **Bloco 2** | Produtos, Faixa de Preço e Marketplaces | Comercial e Dossiê (`afiliado-01-comercial-dossie`) | Faixa de preço praticada vs. padrão e condicional (`{{FAIXA_PRECO_PADRAO}}` / `{{FAIXA_PRECO_CONDICIONAL}}`); piso de comissão esperada por venda (`{{PISO_COMISSAO}}`); status real de aprovação nos marketplaces por nível (`{{MARKETPLACE_NIVEL_1}}`, `{{MARKETPLACE_NIVEL_2}}`, `{{MARKETPLACE_NIVEL_3}}`); presença de itens abaixo do piso em Produto Único (proibido). |
| **Bloco 3** | Dossiê, Links de Afiliado e Quarentena | Comercial e Dossiê (`afiliado-01-comercial-dossie`) | Validade dos links de afiliado na Central oficial (abrem produto e variação exatos sem link quebrado); existência de Dossiê de 6 Campos (ou lacunas críticas de medidas e limites); conflitos críticos de anúncio (divergência de quantidade de peças, preço ou vendedor entre card e destino -> **quarentena imediata**). |
| **Bloco 4** | Nicho, Roteiro, Biblioteca Modular e Escala | Roteiro e Escala (`afiliado-02-roteiro-escala`) | Clareza do nicho e foco em até 3 subproblemas nos Níveis 1-2; qualidade narrativa de 2 a 3 vídeos/roteiros recentes pela régua do **Portão de Veto Narrativo** (gancho 3s, oralidade natural e números por extenso para TTS, sincronia cena-a-fala 1-3s, benefício antes do limite, CTA único); proporção Produto Único vs. Lista; existência de Biblioteca Modular de clipes reutilizáveis; saturação de produtos (teto 2 aparições em 30d; estoque ativo vs. inédito). |
| **Bloco 5** | Persona IA, Fidelidade e Geração Visual | Produção Audiovisual (`afiliado-03-producao-audiovisual`) | Consistência de persona/formato e separação da identidade pessoal do operador; âncora fixa de continuidade nos closes; ausência de artefatos físicos em vídeos de IA (mãos/dedos, interpenetração, metamorfose de subpeças); fidelidade visual exata ao produto do anúncio (proibido objeto genérico); status da conta `{{FERRAMENTA_VIDEO_IA}}` (Google Flow) e saldo de créditos diários gratuitos vs. mensais. |
| **Bloco 6** | Edição, Compliance CONAR/Meta e QA | Produção Audiovisual (`afiliado-03-producao-audiovisual`) | Conformidade CONAR e Meta: `#publi` visível desde `0,0s` quando houver link, aviso `Simulação` quando gerado por IA, ativação do rótulo nativo de IA (`is_ai_generated: true`), zero fingimento de compra/posse/teste físico, ausência de preço na tela, narração na faixa `165 a 180 PPM` e padrão técnico (`1080x1920`, `30 fps`, áudio limpo). |
| **Bloco 7** | Pacote de Publicação e Página de Links | Distribuição e Conversão (`afiliado-04-distribuicao-conversao`) | Auditoria da página própria de links (`{{URL_PAGINA_LINKS}}`): presença de `#publi` visível, **zero preço estático**, aviso de variação por CEP/região e funcionamento de todos os links em largura mobile; auditoria de legendas/descrições (Descrição em 2 Dobras, limite real, frete variável, máx 5 hashtags) e comentário fixado sem preço. |
| **Bloco 8** | Cadência, Horários e Estoque de Segurança | Distribuição e Conversão (`afiliado-04-distribuicao-conversao`) | Cadência semanal atual vs. nível (4 Reels/sem no Nível 1; 6 Reels/sem no Nível 2+); regularidade real das últimas 2 a 4 semanas; horários alinhados a `{{TIMEZONE}}`; peças prontas em standby (mínimo 4 no Nível 1 e 6 no Nível 2+). |
| **Bloco 9** | Canais, Bios e Automação de Comentário/DM | Distribuição e Conversão (`afiliado-04-distribuicao-conversao`) | Auditoria visual das bios, foto, nome, título exibido de link e encaixe de texto em cada superfície (Instagram Profissional, Threads, Facebook, WhatsApp); foco de canais por nível (sem dispersar energia antes da hora); automação de DM/comentários (API oficial Meta, 1 resposta privada por comentário, janela 24h, sem condicionar link a seguir/curtir, rodízio de 3 respostas públicas e **trava financeira de excedente** no painel caso use plano pago do ManyChat). |
| **Bloco 10** | Planilha Mestra, Rastreamento e Portões | Dados e Portões (`afiliado-05-dados-portoes`) | Existência de planilha/fonte única da verdade (sem colisão de ranges e com conciliação financeira); rastreamento por etiqueta/Sub ID (`[CANAL]_[ID_REEL]_[PRODUTO]`); método de coleta respeitando limites da Instagram Graph API (janelas `1h`, `24h`, `72h`, `7d`, sem polling contínuo); comparação dos números reais dos últimos 30 dias (mediana de views, cliques, vendas validadas, cancelamentos, EPC) contra os Portões de 30, 60 e 90 dias. |
| **Transversal** | Stack na VM, Riscos de Quebra e Conferência Real | Evolução e Stack (`afiliado-06-evolucao-automacao`) + `verificacao-antes-de-declarar-pronto` | Dependências técnicas na VM do Muse (`python3`, `Pillow`, `openpyxl`, `ffmpeg`, `ffprobe`, fontes PT-BR, execução de `scripts/montar_reel.py` e `scripts/qa_denso.py`); riscos de quebra da automação atual (vínculo Instagram/Facebook, permissões de hospedagem da página de links, registro de crons nativos no Muse); pendências críticas de plataforma/marketplace. |

---

## 3. Classificação Obrigatória por Bloco (4 Status Fechados)

Cada um dos 10 blocos (e a verificação transversal) deve receber exatamente **um** dos quatro status abaixo:

| Status | Critério Objetivo | Destino no Plano de Acoplamento |
|---|---|---|
| **`Pronto`** | Atende integralmente à régua da esteira AfiliadoOS naquele bloco, com evidência conferida e zero risco de quebra ou compliance. | **Manter intacto.** Não refazer o que já funciona; apenas documentar em `config/projeto.md` e integrar à esteira. |
| **`Ajuste Recomendado`** | A estrutura existe e opera, mas está abaixo do padrão ótimo (ex.: gancho fraco nos 3s, falta de Descrição em 2 Dobras, ausência de etiquetas padronizadas ou falta de Biblioteca Modular). | Entra no **plano incremental** (P1/P2) após resolver bloqueadores críticos, sem parar a conta à toa. |
| **`Bloqueador Crítico`** | Risco imediato de banimento/restrição de conta, perda severa de alcance, quebra de compliance CONAR 2026 ou regras Meta (`#publi` ausente, rótulo nativo de IA desligado, fingimento de posse/teste, foto de anúncio publicada), risco financeiro sem trava de excedente no ManyChat, preço estático em página/legenda, link de afiliado quebrado ou produto em conflito crítico de anúncio. | **Prioridade P0 obrigatória.** Deve ser corrigido antes de publicar novos lotes ou escalar de nível. Bloqueia qualquer avanço para Nível 2 ou Nível 3 enquanto permanecer aberto. |
| **`Ausente`** | O ativo ou processo ainda não existe (ex.: sem página própria de links, sem planilha mestra, sem conta ManyChat, sem folha oficial de persona IA ou sem Dossiê de 6 Campos). | Construído do zero apenas naquilo que falta para o `nivel_esteira` recomendado (P1). |

---

## 4. Posicionamento Baseado em Evidência (`nivel_esteira`)

O Muse recomenda um único `nivel_esteira` inicial com base estrita nas evidências coletadas dos últimos 30 dias e na existência ou não de bloqueadores críticos:

| `nivel_esteira` Recomendado | Condição Objetiva Baseada em Evidência | Como o Muse Opera o Acoplamento |
|---|---|---|
| **`Fase 0 - Ajuste de Base`** | Falta pelo menos 1 link de afiliado válido em marketplace ativo, **OU** há pelo menos 1 `Bloqueador Crítico` de compliance/segurança que impede operação segura imediata, **OU** ainda não existe formato/piloto minimamente validado. | Pula tudo que já estiver **`Pronto`** e executa um plano cirúrgico focado apenas nos itens **`Bloqueador Crítico`** e **`Ausente`** essenciais para destravar o Piloto Zero ou a primeira semana limpa. |
| **`Nível 1 - Ignição e Banco Modular`** | Canais principais (Instagram/Threads), página de links e pelo menos 1 marketplace estão limpos e sem `Bloqueador Crítico` aberto (ou com correção P0 imediata antes do próximo post), mas ainda falta Biblioteca Modular de Clipes, cadência estruturada de 4 Reels/semana ou os números dos últimos 30 dias ainda não atingiram o Portão de 30 dias. | Aproveita canais, produtos aprovados e persona já existentes, implanta Dossiê de 6 Campos + Portão de Veto + QA 0,5s + Planilha Mestra e inicia/estabiliza cadência de **4 Reels/semana** abastecendo a Biblioteca Modular. |
| **`Nível 2 - Equilíbrio e Otimização`** | Conta comprova em dados reais dos últimos 30 dias patamar equivalente ou superior ao **Portão de 30 dias** (volume equivalente a ~20 Reels acumulados, mediana >= 400 visualizações ou 3 Reels > 2 mil, 120 a 150+ cliques reais e **pelo menos 1 venda validada**, com consistência de entrega) **E zero Bloqueadores Críticos abertos**. | Acopla os ativos históricos na Planilha Mestra, organiza Biblioteca Modular com os clipes aproveitáveis e libera cadência de **6 Reels/semana** (ou cadência leve proporcional com OK do operador), Facebook para vencedores e testes de 1 variável por quinzena. |
| **`Nível 3 - Escala e Reciclagem`** | Conta comprova em dados reais dos últimos 30 dias patamar equivalente ou superior ao **Portão de 60 dias** (vendas validadas recorrentes >= 10/mês, cliques >= 750/mês, comissão média >= piso de `{{PISO_COMISSAO}}`, taxa de cancelamento < 10%, consistência operacional) **E zero Bloqueadores Críticos abertos**. | Preserva máquina atual intacta, acopla governança de dados, reciclagem de campeões, expansão controlada (até 10%), eventual WhatsApp com demanda real e Radar Autônomo completo rumo ao Portão de 90 dias. |

> **Trava de Segurança:** se os números baterem Nível 2 ou Nível 3, **mas existir qualquer `Bloqueador Crítico` aberto** (ex.: falta de `#publi`, falta de `is_ai_generated`, ManyChat sem trava de excedente, preço estático publicado ou conflito crítico de catálogo), o relatório **proíbe** acoplamento direto no Nível 2/3 e recomenda corrigir os bloqueadores primeiro (`Fase 0 - Ajuste de Base` ou retenção no `Nível 1` até zerar a lista de bloqueadores).

---

## 5. Template Obrigatório do `Relatório de Diagnóstico e Acoplamento`

Entregue sempre nesta estrutura exata na Etapa B.3:

```markdown
# Relatório de Diagnóstico e Acoplamento — {{NOME_PROJETO}}

**Data do diagnóstico:** YYYY-MM-DD  
**Modo de inspeção:** Somente leitura (nenhum ativo externo ou arquivo foi alterado)

---

## 1. Resumo Executivo
- **O que já funciona e será preservado:** [listar ativos classificados como `Pronto`]
- **Principais gargalos identificados:** [resumo objetivo de 2 a 4 linhas]
- **Lacunas de leitura (`Não verificável`):** [listar exatamente o que não foi possível auditar por falta de acesso ou histórico]

---

## 2. Auditoria dos 10 Blocos pelos 6 Comitês

| Bloco | Comitê Responsável | Status | Parecer Objetivo e Evidência Observada |
|---|---|---|---|
| Bloco 1 — Base, Meta e Caixa | Comercial (`afiliado-01`) | `Pronto` \| `Ajuste Recomendado` \| `Bloqueador Crítico` \| `Ausente` | [evidência real ou `Não verificável`] |
| Bloco 2 — Produtos e Marketplaces | Comercial (`afiliado-01`) | ... | ... |
| Bloco 3 — Dossiê, Links e Quarentena | Comercial (`afiliado-01`) | ... | ... |
| Bloco 4 — Nicho, Roteiro e Biblioteca | Roteiro (`afiliado-02`) | ... | ... |
| Bloco 5 — Persona IA e Geração | Audiovisual (`afiliado-03`) | ... | ... |
| Bloco 6 — Edição, CONAR/Meta e QA | Audiovisual (`afiliado-03`) | ... | ... |
| Bloco 7 — Pacotes e Página de Links | Distribuição (`afiliado-04`) | ... | ... |
| Bloco 8 — Cadência e Estoque | Distribuição (`afiliado-04`) | ... | ... |
| Bloco 9 — Canais, Bios e DM | Distribuição (`afiliado-04`) | ... | ... |
| Bloco 10 — Planilha, Tags e Portões | Dados (`afiliado-05`) | ... | ... |
| Transversal — Stack VM e Quebras | Evolução (`afiliado-06`) | ... | ... |

---

## 3. Lista de Bloqueadores Críticos (Resolução Obrigatória Antes de Escalar)
*(Se não houver nenhum, registrar explicitamente: "Nenhum bloqueador crítico detectado nos itens verificáveis.")*
1. **[Bloco X] Nome curto do bloqueador**
   - **Risco:** [banimento / alcance / compliance CONAR-Meta / cobrança inesperada / perda de comissão]
   - **Evidência:** [o que foi visto na superfície/material]
   - **Correção exata proposta:** [o que precisa ser ajustado após sua aprovação]

---

## 4. Nível Recomendado na Esteira (`nivel_esteira`)
- **Recomendação:** `[Fase 0 - Ajuste de Base | Nível 1 - Ignição e Banco Modular | Nível 2 - Equilíbrio e Otimização | Nível 3 - Escala e Reciclagem]`
- **Justificativa numérica e documental (últimos 30 dias):**
  - Reels analisados / publicados 30d: [valor ou `Não verificável`]
  - Mediana de visualizações: [valor ou `Não verificável`]
  - Cliques reais 30d: [valor ou `Não verificável`]
  - Vendas validadas 30d e comissão média: [valor ou `Não verificável`]
  - Bloqueadores críticos abertos: [quantidade]
  - Conclusão contra os portões da esteira: [por que encaixa neste nível]

---

## 5. Plano de Configuração Inicial (Por Prioridade)

### Prioridade P0 — Bloqueadores Críticos (antes de novas postagens/escala)
1. [Ação pontual + canal/ferramenta + precisa do seu OK para aplicar]

### Prioridade P1 — Acoplamento Base (`config/`, Planilha Mestra e Itens `Ausente`)
2. Preencher `config/projeto.md`, `config/estado-nivel-esteira.md`, `config/decisoes-vigentes.md` e registrar `DEC-001` na ata.
3. Importar catálogo (separando `Ativo`, `Condicional` e `Quarentena`) e linha de base histórica em `templates/planilha-mestra/`.
4. [Itens `Ausente` essenciais para o nível recomendado]

### Prioridade P2 — Otimizações Incrementais (`Ajuste Recomendado`)
5. [Melhorias de retenção, Biblioteca Modular, etiquetas, descrição 2 dobras etc.]

---

**Aguardando sua aprovação expressa:**
Você aprova este posicionamento em **[nível recomendado]** e autoriza iniciar o acoplamento seguro da esteira seguindo as prioridades acima? (Se quiser ajustar algum ponto ou enviar dados marcados como `Não verificável`, me avise antes de eu gravar os arquivos.)
```
