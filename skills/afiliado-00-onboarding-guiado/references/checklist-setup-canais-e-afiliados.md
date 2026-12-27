# Checklist de Setup de Canais e Afiliados (Fase 0)

Use este checklist durante as **Etapas 3, 4 e 5** do Onboarding Guiado (`afiliado-00-onboarding-guiado`). Nunca aplique texto em perfil público sem mostrar antes o texto exato, o canal e o campo para OK do operador.

---

## Parte A — Canais Públicos (Conta Meta Separada)

### 1. Instagram (`@{{HANDLE}}`) — Ativo no Nível 1
- [ ] Conta criada com e-mail exclusivo do projeto (nunca e-mail/telefone pessoal visível no perfil público).
- [ ] Tipo de conta alterado para **Profissional (Criador de Conteúdo ou Empresa)** para liberar insights e API oficial de comentários/DM.
- [ ] Foto de perfil com o mascote/identidade visual da marca (`{{MASCOTE_OU_PERSONAGEM}}`), legível em miniatura circular.
- [ ] Nome do perfil: `{{NOME_PROJETO}} | {{NICHO_CURTO}}`
- [ ] Bio (3 linhas, adaptada ao layout do Instagram, sem preço e sem termos proibidos):
  - Linha 1: gancho curto da marca
  - Linha 2: promessa prática com critério (ex.: medida real e limite antes de comprar)
  - Linha 3: `👇 Links dos achados aqui` (ou chamada equivalente para o link da bio)
- [ ] Link da bio apontando para `{{URL_PAGINA_LINKS}}` com título atrativo (não endereço cru).
- [ ] Conferência visual em celular (quebra de linha, link clicável e foto nítida).

### 2. Threads (`@{{HANDLE}}`) — Ativo no Nível 1
- [ ] Perfil ativado e importado do Instagram oficial do projeto.
- [ ] Foto, nome, bio e link sincronizados apontando para `{{URL_PAGINA_LINKS}}`.
- [ ] Conferência ao vivo do redirecionamento do link no app/web.

### 3. Página do Facebook (`{{NOME_PROJETO}}`) — Standby no Nível 1, Ativa no Nível 2+
- [ ] Página criada separada de perfis pessoais.
- [ ] Foto de perfil e foto de capa alinhadas ao posicionamento completo do nicho.
- [ ] Bio curta própria para o layout do Facebook (sem copiar a linha final "👇 Links aqui" do Instagram).
- [ ] Links configurados com títulos claros (`Ver achados e canais` para `{{URL_PAGINA_LINKS}}`).
- [ ] Se houver erro ou restrição técnica ao vincular Página ao Instagram: tentar no máximo 1 vez com diagnóstico; se persistir, adotar **Plano B independente** (publicar manualmente ou agendar direto na Página apenas os Reels vencedores a partir do Nível 2).

### 4. Canal do WhatsApp (`{{NOME_PROJETO}}`) — Standby nos Níveis 1 e 2, Ativo no Nível 3
- [ ] Canal criado como canal público de broadcast (sem convidar contatos pessoais).
- [ ] Foto do mascote/marca e descrição clara informando publicidade/afiliados e `{{URL_PAGINA_LINKS}}`.
- [ ] Mensagem/imagem de boas-vindas publicada apenas após aprovação do operador.

---

## Parte B — Programas de Afiliados por Nível

### Nível 1: Marketplace Âncora (`{{MARKETPLACE_NIVEL_1}}`, ex.: Mercado Livre Afiliados)
- [ ] Cadastro realizado e aprovado no programa de afiliados.
- [ ] Perfil do projeto cadastrado no painel com `@{{HANDLE}}` como rede principal e link da página própria informado.
- [ ] Teste de geração de link curto/etiquetado na Central de Afiliados:
  - Regra: link válido nasce do **card/gerador oficial** na Central e precisa abrir exatamente o produto e variação corretos.
  - Padrão de etiqueta para peças publicadas: `[CANAL]_[ID_REEL]_[PRODUTO]` (ex.: `IG_R001_ITEM1`).
- [ ] Conferência das regras vigentes de percentual por categoria, teto de comissão por compra e janela de atribuição no painel oficial (data registrada).

### Nível 2 (Preparação sem travar Nível 1): Marketplace Secundário (`{{MARKETPLACE_NIVEL_2}}`, ex.: Shopee)
- [ ] Cadastro enviado com dados fiscais e de recebimento corretos.
- [ ] Rede principal `@{{HANDLE}}` verificada no portal.
- [ ] Entrada na esteira somente após aprovação fiscal formal E comprovação no painel de que a comissão supera o marketplace do Nível 1 e o piso mínimo.

### Nível 3 (Futuro): Marketplace Terciário (`{{MARKETPLACE_NIVEL_3}}`, ex.: Amazon)
- [ ] Solicitar somente quando houver fluxo estável de cliques e audiência próxima de 500 seguidores orgânicos para garantir o requisito mínimo de vendas qualificadas no prazo inicial.

---

## Parte C — Entrega no Direct (Manual ou Automação) e Stack Técnica

- [ ] No Nível 1, escolher entre **resposta manual no Direct (custo zero, zero ferramenta extra)** ou conta criada no `{{FERRAMENTA_AUTOMACAO_DM}}` (ex.: ManyChat) via API oficial da Meta (nunca usar robôs não oficiais ou entrega de senha).
- [ ] Se optar por ferramenta no Nível 1: usar apenas plano gratuito ou período de teste gratuito; testar fluxo completo com perfil separado de teste antes de ligar no primeiro post.
- [ ] Regra Meta: 1 resposta privada por comentário, janela de 24h após interação do usuário, nunca condicionar envio de link a seguir ou curtir.
- [ ] Conferência de acesso ao `{{FERRAMENTA_VIDEO_IA}}` (ex.: Google Flow), cota diária gratuita de 50 créditos confirmada na interface e rota TTS PT-BR (`edge-tts`) conferida.
