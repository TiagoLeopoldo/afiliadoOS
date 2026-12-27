# Prompt Inicial para Colar no Meta Muse

## Opção 1 (Mais Fácil): Instalação + Início Automático pelo Próprio Chat do Muse

Se você **ainda não instalou os arquivos na VM**, não precisa abrir terminal: basta marcar **OPÇÃO A** ou **OPÇÃO B** no bloco abaixo, copiar e colar direto na primeira mensagem do **Meta Muse**. Ele mesmo clona o repositório, roda `scripts/instalar_muse.py` e inicia a Etapa 0.0:

```text
Instale e inicie o projeto AfiliadoOS na minha VM do Meta Muse seguindo exatamente esta ordem, sem publicar nada e sem gastar créditos antes da minha aprovação expressa:

1. Em um diretório temporário (ex.: `/tmp/afiliadoOS-src`), clone `https://github.com/TiagoLeopoldo/afiliadoOS.git` e execute o instalador oficial:
   - Se eu marquei OPÇÃO A abaixo: `python3 scripts/instalar_muse.py --slug afiliado-novo --modo zero --nao-interativo`
   - Se eu marquei OPÇÃO B abaixo: `python3 scripts/instalar_muse.py --slug meu-projeto-afiliados --modo existente --nao-interativo`
2. Depois que o instalador concluir, leia `GOAL.md`, `tools/REGISTRY.md`, `config/*.template.md` e as skills `afiliado-core` + `afiliado-00-onboarding-guiado` a partir de `~/workspace/goals/<slug>/` e siga imediatamente para a **Etapa 0.0: Triagem de Modo de Entrada** (conforme a opção marcada abaixo), mantendo o modo **somente leitura** se for OPÇÃO B.

SELEÇÃO DO MODO DE ENTRADA (marque com X apenas UMA opção antes de enviar):

[ ] OPÇÃO A - Quero começar um projeto de afiliados do zero.

[ ] OPÇÃO B - Já tenho um projeto/perfil em andamento e quero diagnóstico somente leitura + acoplamento.
```

---

## Opção 2: Se Você Já Rodou `bash instalar.sh` na VM

Se você já executou `bash instalar.sh` (ou `python3 scripts/instalar_muse.py`), o instalador gerou o arquivo `PROMPT_PRONTO_MUSE.txt` dentro da pasta do seu Goal. Você pode colar aquele texto ou usar o modelo completo abaixo:

```text
Pasta do projeto na VM: ~/workspace/goals/<slug>/  (sugestão para OPÇÃO A: ~/workspace/goals/afiliado-novo/)

Você vai atuar como meu copiloto no sistema AfiliadoOS usando as skills afiliado-* e a skill de verificação (verificacao_antes_de_declarar_pronto nativa da VM, ou verificacao-antes-de-declarar-pronto se a nativa não existir).
Resolva `GOAL.md`, `config/`, `scripts/`, `tools/` e `templates/` explicitamente a partir da `Pasta do projeto na VM` informada acima, mesmo que a conversa inicie em `~` ou `~/workspace/`.

Execute exatamente nesta ordem de inicialização, sem publicar nada, sem alterar perfis/páginas/fluxos externos e sem gastar créditos pagos antes da minha aprovação expressa:

1. Dentro da pasta do projeto informada acima, leia `GOAL.md` (se existir), `tools/REGISTRY.md`, `config/projeto.template.md`, `config/estado-nivel-esteira.template.md`, `config/decisoes-vigentes.template.md`, `config/ata-de-decisoes.template.md` (e os arquivos ativos em `config/` se já existirem), além de `afiliado-core`, `afiliado-00-onboarding-guiado` (incluindo `~/workspace/custom-skills/afiliado-00-onboarding-guiado/references/matriz-diagnostico-projeto-existente.md`) e a skill de verificação vigente.

2. Verifique no ambiente da VM (executando dentro da pasta do projeto informada acima):
   - Se `python3`, `Pillow`, `openpyxl`, `edge-tts`, `ffmpeg` e `ffprobe` estão instalados (conforme `scripts/requirements.txt`).
   - Rode `python scripts/validar_repo.py` para auditar integridade, `lint_roteiro.py` e travas `--dry-run` de `montar_reel.py` (ou valide diretamente com `python scripts/lint_roteiro.py --manifest scripts/manifesto-v1.example.json --json` e `python scripts/montar_reel.py --manifest scripts/manifesto-v1.example.json --outdir tmp/ --dry-run --mock-voice-duration 31.4`).
   - Se `openpyxl` estiver disponível e `templates/planilha-mestra/planilha-mestra.xlsx` ainda não existir, gere-a sincronizada 100% com os 6 CSVs em `templates/planilha-mestra/`, preservando o bloco de resumo de `Catalogo_e_Biblioteca` isolado em `S2:T5` sem colidir com `A2:R500`.

3. Siga a regra da **Etapa 0.0: Triagem de Modo de Entrada** conforme minha seleção abaixo:
   - **Se eu marquei OPÇÃO A (Modo Zero):**
     - Inicialize as cópias operacionais em `config/` a partir dos templates (somente se ainda não existirem), mantenha `nivel_esteira` travado em `Fase 0 - Onboarding` e `modo_entrada: do_zero`, e apresente:
       a) O diagnóstico técnico objetivo do ambiente da VM;
       b) O início da **Etapa 0.1 do Caminho A** (perguntas curtas de diagnóstico ou 3 sugestões práticas de nicho + 3 subproblemas com justificativa econômica).
   - **Se eu marquei OPÇÃO B (Modo Projeto Existente):**
     - **TRAVA ABSOLUTA DE MODO SOMENTE LEITURA:** é estritamente proibido alterar qualquer bio, link, página, catálogo, fluxo de automação, post ou gravar definição de nível antes da minha aprovação expressa. Nunca me peça senhas, CPF, RG ou códigos 2FA.
     - Execute a **Etapa B.1 (Coleta Somente Leitura)** com base nos dados abaixo (e me peça apenas o que faltar de informação pública/operacional), consulte os **6 comitês especialistas** em `~/workspace/custom-skills/afiliado-00-onboarding-guiado/references/matriz-diagnostico-projeto-existente.md` (**Etapa B.2**: sem inventar métricas; marque o que não tiver acesso como `Não verificável`) e me entregue o **`Relatório de Diagnóstico e Acoplamento` completo** (**Etapa B.3**) com: Resumo Executivo, Tabela dos 10 Blocos, Lista de Bloqueadores Críticos, Nível Recomendado com justificativa numérica e Plano de Configuração Inicial por prioridade (P0/P1/P2).
     - **PARE e aguarde minha aprovação expressa** antes de gravar `config/` ou iniciar o acoplamento da **Etapa B.4**.

---
SELEÇÃO DO MODO DE ENTRADA (marque com X apenas UMA opção antes de enviar):

[ ] OPÇÃO A - Quero começar um projeto de afiliados do zero.

[ ] OPÇÃO B - Já tenho um projeto/perfil em andamento e quero que você avalie, diga em qual parte da esteira estou e faça a configuração inicial.

(Opcional - preencha apenas se marcou OPÇÃO B; nunca cole senhas ou documentos):
- Perfis públicos em uso (Instagram / Threads / Facebook / WhatsApp):
- Página de links atual (se tiver):
- Marketplaces em que já é afiliado (e status de aprovação):
- Ferramenta e plano atual de automação de DM/comentários (se usar):
- Produtos/catálogo atual ou link para amostra de 2 a 3 vídeos/roteiros recentes *(dica: você pode anexar 1 a 2 arquivos `.mp4` ou prints diretamente nesta conversa caso queira auditoria física/audiovisual completa dos Blocos 5 e 6 se os links públicos bloquearem leitura)*:
- Situação atual e números dos últimos 30 dias (seguidores, visualizações/mediana, cliques, vendas validadas, comissão média e principais travas):
```
