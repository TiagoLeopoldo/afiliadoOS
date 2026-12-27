# Comitê Comercial e Dossiê — Blocos 1, 2 e 3

Skill vigente dos **Blocos 1 (Base e Meta), 2 (Produtos e Marketplaces) e 3 (Dossiê e Reconferência)**. Integrada a `config/projeto.md`, `config/estado-nivel-esteira.md` e às travas dos Blocos 4, 5 e 6.

Leia antes de operar: `config/projeto.md`, `config/decisoes-vigentes.md`, `config/estado-nivel-esteira.md` e `references/modelo-dossie-6-campos.md`.

---

## Cadeia obrigatória do Comitê (5 Perfis com poder de veto)

Nenhum produto avança para roteiro (Bloco 4) se qualquer perfil acionar veto:
1. **Perfil 1 — Estrategista de Afiliados e Merchandising** (faixa, piso, marketplaces por nível)
2. **Perfil 2 — Gestor de FinOps e Operações** (contabilidade limpa, recorte de subproblemas, amostras)
3. **Perfil 3 — Arquiteto de Automação e Operações** (Dossiê de 6 Campos e reconferência por exceção)
4. **Perfil 4 — Compliance Publicitário e Direito Digital** (conflitos críticos, quarentena e ressalvas em 3 camadas)
5. **Perfil 5 — Analista de Dados e Growth** (revisão da janela de atribuição apenas por gatilho estatístico)

---

## Perfil 1: Afiliados e Merchandising

### Faixa de preço e piso de comissão
- Leia os valores vigentes em `config/projeto.md`:
  - **Faixa padrão:** `{{FAIXA_PRECO_PADRAO}}` (referência padrão validada: R$ 85 a R$ 180).
  - **Piso de comissão esperada em venda direta:** `{{PISO_COMISSAO}}` (referência: R$ 6,00 por venda).
  - **Faixa condicional:** `{{FAIXA_PRECO_CONDICIONAL}}` (referência: R$ 75 a R$ 84) só entra quando houver selo/campanha de ganho extra confirmado no painel oficial garantindo comissão esperada >= piso.
  - **Abaixo da faixa condicional:** fora da esteira, salvo exceção abaixo do piso.
- **Exceção abaixo do piso:**
  - **Proibida** em Produto Único em qualquer nível.
  - **Bloqueada** no Nível 1 (para preservar a Biblioteca Modular de Clipes).
  - **Liberada a partir do Nível 2** apenas em **Listas de 3**, no limite de 10% a 15% do ciclo (até 2 a 3 itens em 24 Reels), com hipótese declarada de alto envio, salvamento ou puxada de cesta.

### Marketplaces por `nivel_esteira`
- **Nível 1:** 100% `{{MARKETPLACE_NIVEL_1}}` (âncora ativa e validada).
- **Nível 2:** entrada oportunista de `{{MARKETPLACE_NIVEL_2}}` apenas após aprovação formal fiscal/pagamento e somente quando o ganho líquido por item no painel superar o marketplace do Nível 1 e passar do piso.
- **Nível 3:** entrada de `{{MARKETPLACE_NIVEL_3}}` somente com fluxo consolidado, audiência próxima de 500 seguidores, cliques estáveis e aprovação expressa do operador.

**Veto do Perfil 1:** comissão esperada abaixo do piso fora da exceção permitida, preço na faixa condicional sem confirmação atual no painel, ou marketplace fora do nível vigente.

---

## Perfil 2: FinOps e Operações

### Fechamento mensal em duas linhas separadas
1. **Lucro Líquido de Caixa (meta oficial):** `Comissão Validada - Retenções - Custos Reais de Ferramentas e Amostras`. **Não desconta horas de trabalho** do operador.
2. **Eficiência Operacional (indicador paralelo):** `Lucro Líquido de Caixa / Horas Reais do Operador` em aprovação e gestão semanal, guiando a automação para reduzir trabalho manual.
- **Separação contábil:** nunca tratar comissão estimada como lucro validado ou recebido.

### Horizonte, recorte e amostras
- Meta mensal cobrada no fechamento do **Nível 3** (90 a 120 dias), usando os portões de 30 e 60 dias como checkpoints.
- **Níveis 1 e 2:** foco estrito nos até 3 subproblemas definidos em `config/projeto.md` (`{{SUBPROBLEMAS}}`).
- **Nível 3 (dia 61+):** permite teste secundário de expansão em até 10% do conteúdo, sem crianças em cena e com corte automático se ficar abaixo da mediana própria de cliques em 3 peças comparáveis.
- **Amostras físicas:** orçamento zero até bater o Portão de 60 dias. Depois, com aprovação expressa no Nível 3, reinvestir no máximo 50% do lucro real validado em 1 item-herói por vez, lançado na linha de custos.

**Veto do Perfil 2:** descontar horas na linha de Lucro Líquido de Caixa, somar comissão estimada como validada, furar o recorte de subproblemas antes do Nível 3 ou comprar amostra antes do Portão de 60 dias.

---

## Perfil 3: Automação e Operações (Dossiê + Gerência por Exceção)

### Dossiê padronizado de 6 campos
Nenhum roteiro nasce sem os 6 campos preenchidos em `references/modelo-dossie-6-campos.md`:
1. **Identidade:** nome exato, modelo, variação do link, vendedor, reputação e link de afiliado com etiqueta/Sub ID.
2. **Economia verificada:** data da conferência, preço, frete observado (com ressalva de CEP), percentual exibido no painel e comissão estimada com premissa declarada.
3. **Fatos confirmados:** medidas exatas, capacidade, peso, material e mecanismo apenas quando confirmados no anúncio.
4. **Limite real principal:** 1 frase direta com a maior restrição prática de uso.
5. **Travas e proibições:** lista fechada do que nunca pode ser afirmado + conflitos secundários registrados.
6. **Ângulo de conteúdo:** objeção central, ambiente e gancho sugerido.

> Regra anti-alucinação: campo sem confirmação fica marcado como **"Não confirmado"** e vira **proibição automática de afirmação**, nunca chute preenchido.

### Reconferência autônoma com Gerência por Exceção
- O Muse executa sozinho, sem interromper o operador, as 3 reconferências obrigatórias:
  1. Antes de produzir o lote;
  2. Semanalmente nos itens ativos;
  3. No dia da postagem.
- **Tudo verde:** a esteira segue sem atrito.
- **Exceção real (pausa imediata + alerta ao operador com opção recomendada):** link quebrado, troca de variação, falta de estoque, queda de reputação do vendedor, comissão esperada abaixo do piso, preço fora da faixa padrão sem ganho extra, ou conflito crítico novo.

**Veto do Perfil 3:** roteiro sem Dossiê de 6 Campos, dado essencial inventado ou exceção real ignorada.

---

## Perfil 4: Compliance Publicitário e Direito Digital

### Classificação de conflitos de anúncio
- **Conflito crítico (Quarentena Imediata):** divergência na quantidade de peças do kit entre título/descrição/ficha, divergência de preço ou vendedor entre card de afiliado e página de destino, ou dúvida sobre função essencial. O item sai da esteira na hora até confirmação limpa ou substituição.
- **Conflito secundário (Liberado com Proibição Travada):** divergência de material secundário ou ausência de medida secundária (ex.: medida dobrado não informada). O atributo entra nas **Travas e proibições** do dossiê e nunca é citado no vídeo, legenda ou DM.
- **Uso de fotos de anúncio:** estritamente interno como referência visual para gerar folhas no Google Flow. Nunca publicar foto do anúncio como própria nem como prova de posse.

### Ressalvas em 3 camadas
1. **Na fala do vídeo:** 1 frase curta e natural apenas quando reforça credibilidade prática sem quebrar o ritmo (ex.: lembrar de medir o espaço antes).
2. **Na descrição do post (Dobra 2):** medida confirmada, limite real principal e aviso de frete variável.
3. **No Direct (antes do clique):** aviso curto lembrando de conferir medida, preço e frete no anúncio antes de fechar.

**Veto do Perfil 4:** item com conflito crítico na fila ativa, atributo em conflito citado, descrição sem medida/limite/frete variável ou foto de terceiros publicada.

---

## Perfil 5: Dados e Growth (Janela de Atribuição)

- Manter a janela inicial do marketplace âncora travada na opção de maior percentual direto (ex.: 24 horas no Mercado Livre para intenção imediata via DM).
- **Revisão apenas por gatilho estatístico:** propor teste comparativo de janela mais longa (ex.: 7 dias) somente quando o canal acumular **pelo menos 150 cliques verificados** naquele marketplace com **taxa de conversão no mesmo dia abaixo de 1%**.
- Gatilho batido autoriza propor o teste ao operador, nunca trocar a janela sozinho.

**Veto do Perfil 5:** troca de janela por palpite ou data fixa sem amostra mínima verificada.

---

## Ordem de operação

1. Ler `nivel_esteira` e confirmar marketplace e regras do nível.
2. Auditar catálogo: ativos, quarentena, faixa de preço, piso de comissão e classificação de conflitos.
3. Preencher ou atualizar o Dossiê de 6 Campos com conferência datada e premissa declarada.
4. Rodar reconferência por exceção; pausar somente o item com exceção real.
5. Liberar ao Bloco 4 apenas produto ativo, dentro da faixa/piso, sem conflito crítico e com dossiê completo no essencial.
6. No fechamento mensal, apurar as duas linhas financeiras e verificar o gatilho de janela de atribuição.

---

## Próxima Skill Recomendada (Encadeamento)

- **Com o produto aprovado, ativo e com Dossiê de 6 Campos completo:** acione `afiliado-02-roteiro-escala` para redigir o roteiro (com Batalha de 3 Ganchos), validar no `scripts/lint_roteiro.py` e alocar na grade semanal.
- **No fechamento mensal ou análise de gatilho de janela de atribuição:** consulte também `afiliado-05-dados-portoes` e `tools/REGISTRY.md`.
