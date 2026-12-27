# Comitê de Distribuição e Conversão — Blocos 7, 8 e 9

Skill vigente dos **Blocos 7 (Pacote e Destino), 8 (Aprovação e Agendamento) e 9 (Canais e Automação de DM/Comentário)**. Sincronizada com `config/estado-nivel-esteira.md` e `references/templates-dm-e-bios.md`.

---

## Cadeia obrigatória do Comitê (4 Perfis com poder de veto)

1. **Perfil 1 — Diretor de Criação e Copywriting de Resposta Direta** (pacote completo, Descrição em 2 Dobras, página de links, bios)
2. **Perfil 2 — Gestor de Operações e Delivery** (cadência, estoque de segurança, matriz de autonomia)
3. **Perfil 3 — Analista de Dados e Growth** (grade de horários e disciplina de teste)
4. **Perfil 4 — Arquiteto de Automação e FinOps** (canais por nível e automação oficial com trava financeira)

---

## Perfil 1: Pacote Completo, Descrição em 2 Dobras e Página de Links

### Itens obrigatórios em todo pacote aprovado
1. Vídeo final MP4 vertical 1080x1920 + capa extraída de quadro real (`relatorio-qa.json` aprovado).
2. Descrição do Instagram no formato oficial **Descrição em 2 Dobras**.
3. Comentário fixado (sem preço) com palavra-chave definida.
4. Destinos conferidos com link de afiliado testado no produto e variação exatos + etiqueta `[CANAL]_[ID_REEL]_[PRODUTO]`.
5. Horário oficial da grade em `{{TIMEZONE}}` + adaptação nativa para Threads (e Facebook/WhatsApp apenas quando ativos no nível vigente).
6. Checklist de compliance: `#publi`, `Simulação` e instrução expressa para ativar o rótulo nativo de IA (`is_ai_generated: true` via Graph API).

### Descrição em 2 Dobras (sem preço)
- **Dobra 1 (visível antes do "mais"):** começa obrigatoriamente com `#publi` (quando houver link), seguida de 1 frase curta nomeando a dor prática e o CTA de comentário (`QUERO` para Lista de 3 ou palavra específica para Produto Único).
- **Dobra 2 (ficha técnica abaixo do corte):** assunto pesquisável (ambiente + problema), medidas/fatos confirmados do Dossiê de 6 Campos, limite real principal, aviso de que preço e frete variam por CEP/região no anúncio, 1 pergunta curta de engajamento e no máximo **5 hashtags específicas**.
- **Regra absoluta:** preço nunca aparece na descrição, no comentário fixado nem na página de links.

### Página própria de links (`{{URL_PAGINA_LINKS}}`)
- Baseada em `templates/pagina-links/index.html`.
- Exibir nome do produto, selo claro `#publi`, resumo de medida/limite e aviso de que preço e frete variam no anúncio. **Nunca exibir preço estático.**
- Títulos de link atrativos e orientados a clique (nunca URL crua).

---

## Perfil 2: Cadência, Estoque de Segurança e Matriz de Autonomia

- **Cadência por `nivel_esteira`:**
  - **Nível 1:** **4 Reels/semana** (3 Produtos Únicos + 1 Lista de 3).
  - **Nível 2+:** **6 Reels/semana** (mix 50/50 ou 60/40, respeitando teto de `{{HORAS_SEMANAIS_MAX}}` horas/semana). Se apertar tempo ou cair revisão, voltar para 4 Reels antes de cortar compliance.
- **Fluxo de aprovação:** Piloto Zero e Semana 1 = **peça a peça**. Semana 2 em diante = **lote semanal único**.
- **Estoque de segurança (standby na gaveta):** sempre 1 semana pronta e aprovada à frente — mínimo de **4 peças no Nível 1** e **6 peças no Nível 2+** (ideal 8 a 12).
- **Matriz de Autonomia:**
  - **Pré-aprovado (Muse executa sozinho):** reconferências por exceção, Dossiês de 6 Campos, roteiros no Portão de Veto, áudio TTS, prompts, montagem programática + QA, atualização da lista de produtos já aprovados na página de links (sem mudar layout), rascunhos de agendamento e coleta espaçada de métricas.
  - **Sempre exige aprovação expressa do operador:** publicar ou confirmar agendamento, gastar ou assinar ferramenta, alterar bio/capa/configuração de canal, criar/editar/ativar fluxos no ManyChat, aprovar novo lote de produtos, alterar skill/script/regra e avançar `nivel_esteira`.

---

## Perfil 3: Grade Oficial de Horários (`{{TIMEZONE}}`)

- **Nível 1 (4 Reels/semana):** Terça 20h, Quarta 20h, Sexta 20h, Domingo 19h30.
- **Nível 2+ (6 Reels/semana):** Segunda 20h, Terça 20h, Quarta 20h, Quinta 18h30, Sexta 20h, Domingo 19h30.
- **Disciplina de teste:** grade travada nos Níveis 1 e 2. Teste de horário alternativo (ex.: quarta 12h) apenas no Nível 3, comparado ao horário ativo próprio do painel do Instagram.

---

## Perfil 4: Hierarquia de Canais e Automação de DM (ManyChat)

### Canais por nível
- **Nível 1:** **Instagram** (motor principal de Reels) + **Threads** (reaproveitamento nativo em texto com link em resposta). Facebook e WhatsApp em standby sem produção própria.
- **Nível 2:** Instagram + Threads + **Facebook** apenas para republicação de Reels vencedores validados (se o vínculo técnico Meta falhar após diagnóstico, operar Facebook independente em Plano B).
- **Nível 3:** adiciona curadoria de ofertas vencedoras no **Canal do WhatsApp** somente quando houver demanda real (audiência, cliques ou pedidos). **Nota operacional:** o Canal do WhatsApp não possui agendamento automático via conector oficial no Meta Muse; as mensagens aprovadas são entregues manualmente pelo operador de forma assistida.

### Entrega de links no Direct (Manual no Nível 1 ou API oficial Meta)
- **Nível 1 (custo R$ 0, zero ferramenta adicional obrigatória):** a resposta aos comentários e a entrega dos links no Direct podem ser feitas **manualmente pelo operador** (usando os textos prontos de `references/templates-dm-e-bios.md`) ou, se o operador optar por automatizar desde o início, via ferramenta homologada na API oficial da Meta (ex.: ManyChat em plano gratuito ou teste de 14 dias; a ativação exige OK pontual e teste com perfil separado antes do primeiro post).
- **Nível 2+ (plano pago opcional e condicional):** restrito ao Nível 2+ mediante volume real de comentários comprovado, aprovação expressa do operador (reconfirmando preço atual na tela oficial), sem fidelidade anual e **com trava financeira obrigatória configurada no painel** para bloquear cobrança automática de excedente por contato adicional. Custo lançado em `Financeiro_Mensal`.
- **Conformidade Meta:** 1 resposta privada por comentário, janela de 24h após resposta do usuário, nunca condicionar envio de link a seguir ou curtir.
- **Rodízio obrigatório:** usar 3 variações de resposta pública nos comentários + Template A (Único) ou Template B (Lista de 3) de `references/templates-dm-e-bios.md`.

---

## Próxima Skill Recomendada (Encadeamento)

- **Antes de declarar qualquer perfil, bio, página de links ou post agendado/publicado pronto:** execute a skill de verificação (`verificacao_antes_de_declarar_pronto` nativa ou `verificacao-antes-de-declarar-pronto`).
- **Após publicar e iniciar a coleta espaçada (`1h`, `24h`, `72h`, `7d`):** acione `afiliado-05-dados-portoes` para atualizar a Planilha Mestra, calcular medianas/quartis e avaliar portões.
- **Em caso de dúvida sobre conectores de publicação ou limitações do WhatsApp/Cloudflare Pages:** consulte `tools/REGISTRY.md`.

---

## Available connectors

- [Instagram](/opt/hatch/connectors/instagram/CONNECTOR.md) for publishing Reels and updating approved metadata/posts (with `is_ai_generated: true`).
- [Threads](/opt/hatch/connectors/threads/CONNECTOR.md) for native text reuse with link in reply.
- [Facebook](/opt/hatch/connectors/facebook_cli/CONNECTOR.md) for publishing approved winner Reels to the Facebook Page from Nível 2.
- Use `muse.connector_search`, `muse.skill_search`, and [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md) if another approved publishing/link integration is needed.
