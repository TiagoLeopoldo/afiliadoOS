# AfiliadoOS: Esteira Semiautomática de Afiliados para Meta Muse

Template completo, genérico, auditado e pronto para rodar na VM Linux do **Meta Muse**, com **dois modos oficiais de entrada**, **orçamento adicional inicial zero** e engenharia determinística em Python + FFmpeg.

> **Aviso de transparência:** o AfiliadoOS é uma infraestrutura operacional e técnica para reduzir retrabalho, manter conformidade publicitária (CONAR/Meta) e controlar métricas reais. Ele **não promete ganhos rápidos nem receita garantida**; resultados dependem de execução consistente, seleção comercial de produtos e leitura disciplinada de dados.

---

## 1. Diferenciais Reais do AfiliadoOS

- **Operação ponta a ponta:** cobre desde escolha de nicho, marca e criação de canais até garimpo comercial, roteiro, geração de mídia, publicação e fechamento financeiro mensal (`Lucro Líquido de Caixa` vs `Eficiência Operacional`).
- **Orçamento inicial zero:** opera sem compra de amostras nos primeiros 60 dias, usa `edge-tts` gratuito e headless em **português do Brasil (PT-BR, `--rate=+0%`)**, prioriza créditos diários gratuitos no Google Flow (**prompts em inglês gerando vídeo sem fala**) e permite entrega de links no Direct **manualmente (R$ 0)** no Nível 1.
- **Dois modos de entrada oficiais:**
  - **Modo 1 - Começar do Zero (Caminho A):** guia passo a passo do zero absoluto até o **Piloto Zero** e o **Nível 1**.
  - **Modo 2 - Projeto Já Existente (Caminho B):** auditoria estritamente **somente leitura** pelos **6 comitês especialistas** (Blocos 1 a 10), identificando nível real, bloqueadores críticos e plano de acoplamento sem apagar o que já funciona.
- **Conformidade CONAR e Meta em código e regra:** `#publi` visível desde `0,0s`, aviso `Simulação`, rótulo nativo `is_ai_generated: true`, zero preço estático em vídeo/legenda/página e veto estrito contra fingimento de compra, posse ou teste físico.
- **QA físico `0,5s` + Linter determinístico em código:** nenhum roteiro chega ao TTS ou gasta créditos sem passar por `scripts/lint_roteiro.py`, e nenhum vídeo é montado sem inspeção de grade densa `4x4` em `scripts/qa_denso.py` e travas de `scripts/montar_reel.py`.

---

## 2. Mapa Visual da Arquitetura (`v1/`)

```text
v1/
├── GOAL.template.md                 # Template do objetivo na VM (~/workspace/goals/<slug>/GOAL.md)
├── instalar.sh                      # Instalador guiado de 1 comando para a VM do Meta Muse
├── PROMPT_INICIAL_MUSE.md           # Prompt pronto para colar no Meta Muse (com ou sem terminal)
├── README.md                        # Manual completo de instalacao, operacao e arquitetura
├── ROADMAP.md                       # Evolucoes planejadas apos v1.1 (evals e visao v2.0)
├── RELATORIO_VALIDACAO_V1.md        # Inventario e evidencia de validacao do repositorio
├── config/                          # Templates de estado, projeto, decisoes vigentes e ata (DEC-XXX)
├── tools/
│   └── REGISTRY.md                  # Registro central de conectores do Muse, stack local e limites
├── skills/                          # 8 skills afiliado-* (schema nativo de 5 chaves) + verificacao
│   ├── afiliado-core/
│   ├── afiliado-00-onboarding-guiado/
│   ├── afiliado-01-comercial-dossie/
│   ├── afiliado-02-roteiro-escala/  # Inclui Batalha de 3 Ganchos + gate de lint_roteiro.py
│   ├── afiliado-03-producao-audiovisual/ # Inclui last frame -> proximo clipe e --demo
│   ├── afiliado-04-distribuicao-conversao/
│   ├── afiliado-05-dados-portoes/
│   ├── afiliado-06-evolucao-automacao/
│   └── verificacao-antes-de-declarar-pronto/
├── scripts/
│   ├── instalar_muse.py             # Instalador automatico (copia Goal, skills, .venv e gera prompt pronto)
│   ├── lint_roteiro.py              # Linter deterministico do Portao de Veto Narrativo (Bloco 4)
│   ├── qa_denso.py                  # Grade 4x4 a cada 0,5s + --extract-last-frame para Start Frame
│   ├── montar_reel.py               # Montador FFmpeg 1080x1920 + ducking + modo --demo e --dry-run
│   ├── validar_repo.py              # Script unico de auditoria completa (6 checks + testes reais)
│   ├── manifesto-v1.example.json    # Exemplo calibrado em 31.75s (PASS em lint e --dry-run)
│   ├── qa-checklist-fisica.example.json
│   └── requirements.txt             # Pillow, openpyxl, edge-tts
├── templates/
│   ├── pagina-links/index.html      # Pagina propria mobile-first (#publi, zero preco estatico)
│   ├── planilha-mestra/             # 6 CSVs sincronizados + planilha-mestra.json
│   └── crons/                       # Especificacoes para cadastro no agendador nativo do Muse
└── .github/workflows/validate.yml   # CI automatica no GitHub (validar_repo + --demo-offline)
```

---

## 3. Fluxo Geral dos Dois Modos

```text
[Etapa 0.0 - Triagem de Entrada (afiliado-00-onboarding-guiado)]
   |
   +--> MODO 1: Comecar do Zero (Caminho A)
   |      0.1 Nicho, subproblemas e meta -> 0.2 Marca e persona IA -> 0.3 Canais
   |      -> 0.4 Afiliados e stack -> 0.5 Pagina de links -> 0.6 Planilha e garimpo
   |      -> 0.7 Piloto Zero e verificacao -> 0.8 Transicao formal (DEC-002) -> Nivel 1
   |
   +--> MODO 2: Projeto Ja Existente (Caminho B)
          B.1 Coleta somente leitura (zero edicoes externas)
          -> B.2 Auditoria dos 10 Blocos pelos 6 Comites (Pronto / Ajuste / Bloqueador / Ausente)
          -> B.3 Relatorio de Diagnostico e Acoplamento + Nivel Recomendado (aguarda seu OK)
          -> B.4 Acoplamento seguro (config/, Planilha Mestra, VM e correcoes uma a uma)
          -> Posicionamento real: Fase 0 (Ajuste de Base) | Nivel 1 | Nivel 2 | Nivel 3
```

---

## 4. O que Roda no Meta Muse vs. o que Roda no GitHub

Para evitar qualquer confusão entre o repositório público e a sua operação privada na VM:

| Ambiente | O que fica e roda lá | O que NÃO deve ficar lá |
|---|---|---|
| **GitHub (Repositório Template / CI)** | Templates (`GOAL.template.md`, `config/*.template.md`), skills `afiliado-*`, scripts Python, `templates/`, `tools/REGISTRY.md` e a CI `.github/workflows/validate.yml` (que roda `validar_repo.py` e `montar_reel.py --demo --demo-offline`). | Nunca suba `config/projeto.md`, `config/ata-de-decisoes.md`, tokens, `.env`, `chat_id`, `device_id`, vídeos `.mp4` ou planilhas reais. O `.gitignore` já protege esses itens. |
| **VM Linux do Meta Muse (Operação Real)** | Seu Goal em `~/workspace/goals/<slug>/` com `GOAL.md`, arquivos ativos em `config/`, planilhas reais, áudio `edge-tts`, `qa_denso.py`, `montar_reel.py`, conectores Instagram/Threads/Facebook/Drive e skills copiadas em `~/workspace/custom-skills/`. | Não duplique a skill nativa `verificacao_antes_de_declarar_pronto` se ela já existir na VM; nunca use caminhos relativos `skills/...` nos crons do Muse. |

---

## 5. Instalação Fácil e Intuitiva no Meta Muse

Você pode instalar o **AfiliadoOS** na VM do Meta Muse de **duas formas** (escolha a mais confortável para você):

### Jeito 1: Sem abrir terminal (direto pelo chat do Meta Muse)
1. Abra uma nova conversa no **Meta Muse**.
2. Copie e cole o **"Prompt de Instalação Automática"** de [`PROMPT_INICIAL_MUSE.md`](./PROMPT_INICIAL_MUSE.md), marcando **OPÇÃO A** (do zero) ou **OPÇÃO B** (projeto existente).
3. O próprio Muse clona o repositório, executa `scripts/instalar_muse.py`, registra as skills sem duplicar `verificacao_antes_de_declarar_pronto`, instala o Python `.venv` e inicia a Etapa 0.0 com você.

### Jeito 2: Em 1 comando no terminal da VM do Meta Muse
1. Na VM Linux do Muse, rode:
   ```bash
   git clone https://github.com/TiagoLeopoldo/afiliadoOS.git
   cd afiliadoOS
   bash instalar.sh
   ```
2. O instalador pergunta apenas se você vai começar **do zero** ou com **projeto já existente** e o nome curto da pasta (sugestão: `afiliado-novo`). Ele faz tudo sozinho:
   - Cria `~/workspace/goals/<slug>/` com `GOAL.md`, `config/`, `scripts/`, `tools/` e `templates/`;
   - Registra as 8 skills `afiliado-*` em `~/workspace/custom-skills/` (sem duplicar `verificacao_antes_de_declarar_pronto` se já existir na VM);
   - Cria `.venv` e instala `Pillow`, `openpyxl`, `edge-tts` e `PyYAML`, verificando `ffmpeg`/`ffprobe`;
   - Roda `scripts/validar_repo.py` e imprime na tela o **Prompt Inicial já preenchido** (salvo também em `PROMPT_PRONTO_MUSE.txt`) para você copiar e colar no Muse.

*(Dica avançada: para instalação não-interativa em 1 linha, use `python3 scripts/instalar_muse.py --slug afiliado-novo --modo zero --nao-interativo`.)*

### Regras rápidas antes de começar
- **Prompts no Google Flow vs. Áudio:** todos os prompts enviados ao Google Flow (Nano Banana e Veo 3.1 Lite) são escritos **em inglês** e proíbem qualquer fala/voz em inglês no vídeo; já a narração é gerada **100% em português do Brasil (PT-BR)** fora do Flow via `edge-tts` (`--rate=+0%`).
- **Se marcou OPÇÃO B (Projeto Existente), tenha em mãos:** links públicos (Instagram, Threads, Facebook, WhatsApp), link da página de links, marketplaces cadastrados, 2 a 3 vídeos/roteiros recentes (pode anexar `.mp4` ou prints no chat) e números dos últimos 30 dias. **Nunca envie senhas, CPF, RG ou códigos 2FA.**
- **Sobre rotinas agendadas (`templates/crons/`):** os arquivos `.template.md` são especificações; para ativar, aprove a criação pelo **agendador nativo do Meta Muse** (copiar `.md` manualmente não agenda tarefas).

---

## 6. Teste Rápido da Esteira em 1 Comando (`--demo` e `validar_repo.py`)

Antes mesmo de criar contas, definir nicho ou gastar créditos no Google Flow, você pode comprovar na sua VM (ou localmente) que toda a engenharia do AfiliadoOS está íntegra e funcional:

1. **Auditoria completa do repositório, linter e travas pré-render (sem precisar de FFmpeg):**
   ```bash
   python scripts/validar_repo.py
   ```
   Valida privacidade/sanitização, os 9 `skill.yaml`, paridade dos 6 CSVs + JSON, referências pós-instalação, página de links, `py_compile`, 8 testes de `lint_roteiro.py` e 6 testes `--dry-run` de `montar_reel.py`.

2. **Render real ponta a ponta em 1 comando (gera vídeo vertical, ducking, capa, QA denso e JSON):**
   ```bash
   python scripts/montar_reel.py --demo --outdir tmp/demo
   ```
   *(Se a VM estiver sem acesso de rede para o `edge-tts`, adicione `--demo-offline` para usar áudio sintético limpo de 31,0s diretamente.)*  
   O comando cria 4 clipes verticais sintéticos de 8s, gera áudio e trilha com ducking (`sidechaincompress` + `loudnorm`), executa `qa_denso.py` + `lint_roteiro.py` e entrega em `tmp/demo/`:
   - `piloto-zero-item-exemplo-v1.mp4` (`1080x1920`, 30 fps, H.264, AAC 48kHz)
   - `piloto-zero-item-exemplo-v1-capa.jpg`
   - `qa-final-denso-p1.jpg` (e páginas seguintes `p2..pN` da grade 4x4 a cada `0,5s`)
   - `relatorio-qa.json`

3. **Testar extração de `last frame` para continuidade no Google Flow:**
   ```bash
   python scripts/qa_denso.py --extract-last-frame tmp/demo/piloto-zero-item-exemplo-v1.mp4 --out tmp/demo/last-frame.png
   ```

---

## 7. Interação Humana vs. Automação do Muse

| Frente Operacional | O que o Meta Muse faz sozinho | O que exige sua ação ou aprovação expressa |
|---|---|---|
| **Onboarding / Diagnóstico** | Lê dados públicos/enviados, aplica matriz dos 6 comitês e gera relatório (somente leitura). | Escolher Modo A ou B, aprovar nicho/marca/persona e aprovar `DEC-001` antes de editar qualquer arquivo ou canal. |
| **Comercial e Catálogo** | Reconferência automática (antes do lote, semanal e no dia do post), Dossiê de 6 Campos e quarentena em exceção. | Aprovar novos lotes de produtos e decidir retorno/substituição em exceções reais. |
| **Roteiro e Linter** | Batalha de 3 Ganchos, revisão crítica, `scripts/lint_roteiro.py`, roteiro final e TTS `edge-tts`. | Checkpoint rápido de 15s no Piloto Zero e Semana 1 antes de gerar clipes. |
| **Vídeo IA (Google Flow)** | Prepara prompts em inglês, extrai `last frame`, roda `qa_denso.py` (`0,5s`) e monta MP4 via `montar_reel.py`. | Gerar/baixar os clipes no Google Flow (se sem automação de browser), aprovar Folha do Personagem e validar Piloto Zero. |
| **Publicação e Página de Links** | Monta Descrição em 2 Dobras, atualiza HTML aprovado e prepara rascunhos. | Aprovar publicação/agendamento de peças e fazer upload manual no Cloudflare Pages se o conector não tiver escopo `page.write`. |
| **Direct (DM) e Comentários** | Fornece variações de resposta pública e templates A/B de DM com `#publi` e etiquetas. | **Nível 1:** responder manualmente no Direct (**custo R$ 0, zero ferramenta adicional**) ou aprovar ferramenta homologada na API oficial Meta (ex.: ManyChat gratuito/teste). **Nível 2+:** plano pago só com volume comprovado, OK expresso e trava de excedente. |
| **Canal do WhatsApp (Nível 3)** | Prepara texto e link rotulado das ofertas campeãs quando houver demanda real. | Envio **manual assistido** pelo operador (não há agendamento automático via conector oficial no Muse). |
| **Métricas, Níveis e RFCs** | Coleta espaçada (`1h`, `24h`, `72h`, `7d`), mediana/quartis, Radar Autônomo e Fichas RFC. | Aprovar mudança de `nivel_esteira` (`DEC-XXX`), crons no agendador nativo e qualquer alteração em skill ou script. |

---

## 8. Links Rápidos da Documentação

- [`PROMPT_INICIAL_MUSE.md`](./PROMPT_INICIAL_MUSE.md) - Prompt copiável para iniciar o Modo Zero ou o Diagnóstico de Projeto Existente no Meta Muse.
- [`tools/REGISTRY.md`](./tools/REGISTRY.md) - Inventário completo de conectores nativos da VM, stack local, alternativas intercambiáveis e limitações conhecidas.
- [`ROADMAP.md`](./ROADMAP.md) - Próximas versões planejadas após a `v1.1` (`evals/` e visão `v2.0`).
- [`RELATORIO_VALIDACAO_V1.md`](./RELATORIO_VALIDACAO_V1.md) - Evidências completas de auditoria, testes automatizados e sanitização.

## 9. Licença

Distribuído sob a licença MIT. Veja [`LICENSE`](./LICENSE).
