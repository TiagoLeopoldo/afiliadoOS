# Ficha Central do Projeto (`{{NOME_PROJETO}}`)

> Arquivo template. Durante a **Fase 0** (Caminho A — Onboarding do Zero, ou Caminho B — Acoplamento de Projeto Existente após aprovação do diagnóstico), o Meta Muse copia este arquivo para `config/projeto.md` e preenche cada campo com você após sua aprovação expressa. Nunca invente dados não confirmados.

---

## Modo de Entrada e Ativos Herdados

- **modo_entrada:** `{{MODO_ENTRADA}}` *(valores válidos: `do_zero` | `projeto_existente`)*
- **data_diagnostico_inicial:** `{{DATA_DIAGNOSTICO}}` *(data do diagnóstico/acoplamento no padrão `YYYY-MM-DD`, ou `Não aplicável - início do zero`)*
- **ativos_herdados:** `{{ATIVOS_HERDADOS}}` *(resumo objetivo do que já existia antes da esteira: perfis, página de links, marketplaces, catálogo inicial e automação de DM; ou `Nenhum - início do zero`)*
- **baseline_metricas_30d:** `{{BASELINE_METRICAS_30D}}` *(seguidores, mediana de visualizações, cliques, vendas validadas e comissão média dos últimos 30 dias; usar `Não verificável` para campos sem leitura disponível, ou `Não aplicável - início do zero`)*

---

## 1. Operador e Governança

- **Operador responsável:** `{{NOME_OPERADOR}}`
- **Fuso horário oficial:** `{{TIMEZONE}}` *(padrão recomendado: `America/Sao_Paulo`)*
- **Moeda de operação:** `{{MOEDA}}` *(ex.: `BRL` / `R$`)*
- **Meta de Lucro Líquido de Caixa mensal (Nível 3, 90 a 120 dias):** `{{META_LUCRO_LIQUIDO_MENSAL}}` *(ex.: acima de R$ 500/mês, sem descontar horas de trabalho)*
- **Meta de Comissão Validada mensal:** `{{META_COMISSAO_VALIDADA_MENSAL}}` *(ex.: R$ 650/mês)*
- **Orçamento adicional inicial (ferramentas e amostras):** `{{ORCAMENTO_INICIAL}}` *(padrão recomendado: zero nos primeiros 60 dias)*
- **Limite semanal de horas do operador:** `{{HORAS_SEMANAIS_MAX}}` *(ex.: 10 a 12 horas/semana em aprovação e gestão)*

## 2. Marca, Nicho e Posicionamento

- **Nome oficial do projeto:** `{{NOME_PROJETO}}` | **Slug do Goal no Muse:** `{{SLUG_PROJETO}}` *(ex.: `meu-projeto-afiliados`, usado em `~/workspace/goals/{{SLUG_PROJETO}}/`)*
- **Iniciais da marca (avatar fallback na página de links):** `{{INICIAIS_MARCA}}` *(ex.: `AP`)*
- **Handle / usuário padrão:** `@{{HANDLE}}`
- **Nicho principal:** `{{NICHO}}` | **Nicho curto (para título de perfil/bio):** `{{NICHO_CURTO}}` *(ex.: `Casa e utilidades`)*
- **Emojis oficiais de bio:** `{{EMOJI_MARCA}}` *(marca)* | `{{EMOJI_NICHO}}` *(nicho)*
- **Tagline curta (bio e meta description):** `{{TAGLINE_CURTA}}`
- **Promessa prática com limite (bio e página de links):** `{{PROMESSA_PRATICA_COM_LIMITE}}` *(ex.: `Achados práticos com medida real e limite antes de comprar`)*
- **Subproblemas iniciais (máximo 3 no Nível 1 e Nível 2):** `{{SUBPROBLEMAS}}`
  - **Subproblema 1:** `{{SUBPROBLEMA_1}}` *(ex.: Cozinha compacta)*
  - **Subproblema 2:** `{{SUBPROBLEMA_2}}` *(ex.: Organização com problema concreto)*
  - **Subproblema 3:** `{{SUBPROBLEMA_3}}` *(ex.: Lavanderia)*
- **Público-alvo validado:** `{{PUBLICO_ALVO}}` *(quem resolve aquele problema e tem intenção de compra; nunca inventar demografia sem fonte)*
- **Voz da marca (termos aprovados):** `{{VOZ_DA_MARCA}}` *(ex.: "achado", "achados", linguagem direta e prática)*
- **Termos proibidos na voz da marca:** `{{PALAVRAS_PROIBIDAS_VOZ}}` *(termos rejeitados pelo operador, travessões em copy e setas horizontais)*
- **Nome do formato principal de roteiro:** `{{FORMATO_CONTEUDO}}` *(ex.: Trocas Práticas)*
- **Fórmula de título padrão:** `{{FORMULA_TITULO_UNICO}}` *(ex.: "A troca que resolve...")* e `{{FORMULA_TITULO_LISTA}}` *(ex.: "3 trocas para...")*

> **Nota sobre placeholders de exemplo de produto e Piloto Zero:** os tokens `{{CODIGO_PILOTO}}`, `{{NOME_PRODUTO_PILOTO}}`, `{{AMBIENTE_PILOTO}}`, `{{OBJECAO_PILOTO}}`, `{{ACAO_FISICA_PILOTO}}` (usados em `templates/planilha-mestra/` e `biblioteca-modular-template.md`) e `{{EXEMPLO_PRODUTO_NOME}}`, `{{EXEMPLO_PRODUTO_RESUMO}}`, `{{EXEMPLO_PRODUTO_LINK_AFILIADO}}` (usados em `templates/pagina-links/index.html`) são placeholders de exemplo substituídos diretamente pelo produto aprovado na Etapa 0.6/0.7 (Modo Zero) ou no acoplamento do catálogo existente (Etapa B.4).

## 3. Identidade Visual e Persona Audiovisual (IA)

- **Mascote ou identidade gráfica de marca:** `{{MASCOTE_OU_PERSONAGEM}}` *(usado apenas em avatares, capas e assinatura visual, separado do personagem de vídeo)*
- **Persona oficial dos vídeos (desvinculada da imagem pessoal do operador):** `{{DESCRICAO_PERSONAGEM_IA}}` *(ex.: homem/mulher adulto(a) brasileiro(a) ~30-35 anos, roupas neutras, mãos limpas sem tatuagens complexas)*
- **Âncora visual fixa de continuidade nos closes:** `{{ANCORA_CONTINUIDADE}}` *(ex.: relógio de pulseira escura no pulso esquerdo)*
- **Voz sintética TTS fixa (áudio-primeiro):** `{{VOZ_TTS_PADRAO}}` *(faixa obrigatória: 165 a 180 palavras por minuto; nunca clonar voz real do operador)*
- **Cenário padrão:** `{{CENARIO_PADRAO}}` *(ex.: ambiente doméstico brasileiro claro, limpo, luz natural, vertical 9:16)*
- **Restrição de elenco:** `{{RESTRICAO_ELENCO}}` *(padrão: zero crianças ou familiares sem decisão expressa no Nível 3)*

## 4. Marketplaces e Regras Econômicas

- **Marketplace âncora (Nível 1):** `{{MARKETPLACE_NIVEL_1}}` *(ex.: Mercado Livre)*
- **Marketplace secundário (Nível 2, condicional):** `{{MARKETPLACE_NIVEL_2}}` *(ex.: Shopee, somente após aprovação fiscal e superando o Nível 1 no painel)*
- **Marketplace terciário (Nível 3, condicional):** `{{MARKETPLACE_NIVEL_3}}` *(ex.: Amazon, somente com fluxo consolidado e aprovação expressa)*
- **Faixa de preço padrão:** `{{FAIXA_PRECO_PADRAO}}` *(ex.: R$ 85 a R$ 180)*
- **Faixa condicional (com selo de ganho extra confirmado):** `{{FAIXA_PRECO_CONDICIONAL}}` *(ex.: R$ 75 a R$ 84)*
- **Piso de comissão esperada (venda direta):** `{{PISO_COMISSAO}}` *(ex.: R$ 6,00 por venda)*
- **Janela de atribuição padrão:** `{{JANELA_ATRIBUICAO_PADRAO}}` *(ex.: 24h; revisão apenas por gatilho estatístico de >= 150 cliques e conversão no mesmo dia < 1%)*

## 5. Canais Oficiais e Automação de DM

- **Página própria de links:** `{{URL_PAGINA_LINKS}}`
- **Instagram (Nível 1+):** `{{URL_INSTAGRAM}}`
- **Threads (Nível 1+):** `{{URL_THREADS}}`
- **Facebook Página (standby Nível 1, vencedores Nível 2+):** `{{URL_FACEBOOK}}`
- **Canal do WhatsApp (standby Nível 1-2, demanda real Nível 3):** `{{URL_CANAL_WHATSAPP}}`
- **Ferramenta oficial de automação de DM (opcional no Nível 1):** `{{FERRAMENTA_AUTOMACAO_DM}}` *(no Nível 1, pode operar com resposta manual no Direct a custo R$ 0 e zero ferramenta adicional, ou via ferramenta homologada na API oficial da Meta como ManyChat gratuito/teste; plano pago restrito ao Nível 2+ mediante volume comprovado, aprovação expressa e trava financeira de excedente)*

## 6. Stack Técnica de Produção e Dados

- **Motor de geração de imagem (folhas e frames):** `{{FERRAMENTA_IMAGEM_IA}}` *(ex.: Nano Banana no Google Flow)*
- **Motor de geração de vídeo (clipes brutos 8s):** `{{FERRAMENTA_VIDEO_IA}}` *(ex.: Veo 3.1 Lite, Number of outputs = 1)*
- **Plano e cota de créditos confirmada:** `{{PLANO_VIDEO_IA}}` | **Créditos diários gratuitos:** `{{CREDITOS_DIARIOS_GRATUITOS}}` | **Créditos mensais do plano:** `{{CREDITOS_MENSAIS_PLANO}}`
- **Planilha Mestra (Google Sheets ou local):** `{{URL_PLANILHA_MESTRA}}` *(espelhada em `templates/planilha-mestra/`)*
- **IDs de entrega de crons (preencher localmente sem subir ao GitHub):** `{{CHAT_ID_ENTREGA}}` | `{{DEVICE_ID}}`
