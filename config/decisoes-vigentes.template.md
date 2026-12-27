# Decisões Vigentes (`{{NOME_PROJETO}}`)

> Arquivo template de governança limpa. O Meta Muse copia para `config/decisoes-vigentes.md` e atualiza a cada decisão aprovada na ata (`config/ata-de-decisoes.md`).
> Regra de ouro: apenas o que está aprovado e registrado vale como regra. Proposta do Muse não é decisão até aprovação expressa de `{{NOME_OPERADOR}}`.

---

## 1. Projeto, Posicionamento e Meta

- **Separação pessoal:** perfis públicos separados de contas pessoais; zero uso de rosto, voz ou familiares do operador nos vídeos.
- **Monetização sem produto próprio inicial:** orçamento adicional zero para amostras até o Portão de 60 dias.
- **Recorte inicial:** `{{NICHO}}` focado em até 3 subproblemas concretos (`{{SUBPROBLEMAS}}`) nos Níveis 1 e 2 para a conta nova aprender sinal.
- **Meta financeira oficial (duas linhas separadas):**
  1. **Lucro Líquido de Caixa:** `Comissão Validada - Retenções - Custos Reais de Ferramentas e Amostras` (sem descontar horas do operador).
  2. **Eficiência Operacional (indicador paralelo):** `Lucro Líquido de Caixa / Horas Reais do Operador` em aprovação e gestão semanal.
- **Separação contábil rígida:** nunca somar comissão estimada como lucro validado ou recebido.

## 2. Marca, Voz e Página de Links

- **Voz da marca:** `{{VOZ_DA_MARCA}}`. Proibido usar termos rejeitados em `{{PALAVRAS_PROIBIDAS_VOZ}}`, travessões e setas horizontais em textos públicos.
- **Mascote / Identidade gráfica:** usado em avatar, capa e assinatura visual; nunca substitui a demonstração realista de produto nos vídeos.
- **Página própria de links:** `{{URL_PAGINA_LINKS}}` como destino central oficial.
- **Transparência obrigatória:** `#publi` visível desde a primeira tela onde houver link de afiliado.
- **Zero preço estático:** preço nunca entra no vídeo, na descrição, no comentário fixado ou na página de links.

## 3. Marketplaces e Critérios Comerciais

- **Nível 1:** 100% `{{MARKETPLACE_NIVEL_1}}`.
- **Nível 2:** entrada oportunista de `{{MARKETPLACE_NIVEL_2}}` apenas após aprovação fiscal/de pagamento e quando o ganho líquido por item superar o marketplace do Nível 1.
- **Nível 3:** `{{MARKETPLACE_NIVEL_3}}` apenas com fluxo consolidado e aprovação expressa.
- **Faixa de preço e piso:** padrão `{{FAIXA_PRECO_PADRAO}}`, condicional `{{FAIXA_PRECO_CONDICIONAL}}` apenas com ganho extra confirmado no painel, piso mínimo de `{{PISO_COMISSAO}}` em venda direta.
- **Dossiê e reconferência:** todo produto exige Dossiê de 6 Campos completo antes do roteiro. Reconferência automática antes do lote, semanalmente e no dia do post; o operador só é acionado em exceção real (link quebrado, falta de estoque, variação alterada, queda de reputação, comissão abaixo do piso ou conflito crítico).
- **Quarentena imediata:** divergência crítica de quantidade, preço ou vendedor entre card de afiliado e destino tira o item da esteira imediatamente.

## 4. Roteiro, Escala e Produção Audiovisual (Blocos 4, 5 e 6)

- **Portão de Veto Narrativo obrigatório:** separação Redator vs Revisor Crítico, Checklist Binário de 5 Cortes Secos, números/medidas/unidades por extenso para TTS e Checkpoint de 15s do operador na Semana 1 e Piloto Zero.
- **Áudio-primeiro:** narração gerada antes dos cortes em voz sintética fixa (`{{VOZ_TTS_PADRAO}}`), velocidade travada entre **165 e 180 PPM**.
- **Retenção visual:** ~70% mãos operando o produto, ~20% plano aberto de costas ou perfil, máx 5% a 10% de rosto, zero fala para câmera e zero sincronia labial.
- **Trava Física e Fidelidade Estrita ao Produto no Google Flow:** o produto exibido no vídeo **deve ser visualmente idêntico** à variação exata do anúncio vendido pelo link de afiliado (mesma cor, formato, proporções, materiais, quantidade de peças e subpeças). **Estritamente proibido usar objeto genérico ou apenas "parecido".** Usar fotos do anúncio exclusivamente como referência interna ao gerar a Folha do Produto (máx 3-4 vistas + subpeça crítica) no Nano Banana, validar lado a lado com o anúncio antes de gerar vídeo, usar Veo 3.1 Lite 8s com `Number of outputs = 1`, **1 única ação física por clipe**, Start/End Frames nas ações críticas e Ancoragem Anatômica.
- **QA Denso 0,5s e Montagem Determinística:** executar `scripts/qa_denso.py` antes de montar, preencher `qa-checklist-fisica.json` com `janelas_limpas` (Recorte Cirúrgico FinOps) e montar exclusivamente via `scripts/montar_reel.py` (1080x1920, 30 fps, H.264, AAC, sem legenda dinâmica no Nível 1, textos brancos com sombra suave sem pílula e `#publi` + `Simulação` + `is_ai_generated: true`).
- **FinOps:** consumir sempre créditos diários gratuitos antes de créditos mensais.

## 5. Distribuição, Dados e Evolução (Blocos 7 a 10 + Transversal)

- **Descrição em 2 Dobras:** Dobra 1 (`#publi` + dor + CTA) visível antes do corte; Dobra 2 (medidas confirmadas, limite real, aviso de frete variável, pergunta e até 5 hashtags).
- **Resposta a comentários e automação de DM:** no Nível 1, a entrega de links pode ser feita **manualmente no Direct (custo R$ 0, zero ferramenta adicional)** ou via ferramenta homologada na API oficial da Meta em plano gratuito/teste (ex.: ManyChat); plano pago restrito ao Nível 2+ mediante volume comprovado, aprovação expressa e trava financeira de excedente.
- **Planilha Mestra:** 5 abas oficiais (`Pecas`, `Catalogo_e_Biblioteca`, `Cliques_e_Vendas`, `Financeiro_Mensal`, `Pesquisa_Viva`) + `Backlog_Evolucao`, com backup sincronizado em CSV e JSON.
- **Coleta espaçada:** janelas de 1h, 24h, 72h e 7d sem polling contínuo. Etiquetas no padrão `[CANAL]_[ID_REEL]_[PRODUTO]`.
- **Governança de evolução:** Radar Autônomo com pesquisa contínua, Auditoria Anti-Quebra em 5 engrenagens e Ficha RFC de 6 pontos. Autonomia de investigação nunca autoriza alterar skill, script, prompt ou fluxo sem aprovação expressa e registro `DEC-XXX`.
