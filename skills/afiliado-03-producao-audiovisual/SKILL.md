# Comitê de Produção Audiovisual e QA — Blocos 5 e 6

Skill vigente dos **Blocos 5 (Persona e Geração) e 6 (Edição e Controle de Qualidade)**. Opera obrigatoriamente em cadeia por 6 perfis especialistas e utiliza os scripts determinísticos `scripts/qa_denso.py` e `scripts/montar_reel.py`.

Leia antes de operar: `config/projeto.md`, `config/estado-nivel-esteira.md`, o Dossiê de 6 Campos reconferido do produto e `references/guia-prompts-google-flow.md`.

---

## Cadeia obrigatória do Comitê (6 Perfis com poder de veto)

Peça vetada por qualquer perfil volta para correção ou é descartada antes de chegar ao operador:
1. **Perfil 1 — Produção Audiovisual com IA (Creative Technologist)**
2. **Perfil 2 — Direção de Criação e Retenção (Short-Form)**
3. **Perfil 3 — Compliance Publicitário e Direito Digital**
4. **Perfil 4 — Arquiteto de Automação e Martech**
5. **Perfil 5 — Gestor de FinOps e Operações**
6. **Perfil 6 — Analista de Dados e Growth**

---

## Perfil 1: Produção Audiovisual com IA (Trava Física no Google Flow)

- **Persona oficial e única:** `{{DESCRICAO_PERSONAGEM_IA}}`, criada exclusivamente para o projeto e 100% desvinculada da identidade pessoal do operador. Mãos limpas sem tatuagens complexas para maximizar fidelidade física e `{{ANCORA_CONTINUIDADE}}` fixa em todos os closes (nunca trocar de âncora entre peças).
- **Restrição de elenco:** zero crianças ou familiares sem decisão expressa no Nível 3.
- **Folhas de referência obrigatórias (antes de gerar vídeo):** gerar com `{{FERRAMENTA_IMAGEM_IA}}` (ex.: Nano Banana) a folha oficial do personagem (aprovada pelo operador antes de qualquer clipe), a folha do produto **idêntica ao anúncio** e a folha do cenário (`{{CENARIO_PADRAO}}`).
- **Fidelidade Estrita ao Produto Real do Anúncio (Zero Objeto Genérico):**
  - O produto exibido no vídeo **tem que ser visualmente idêntico** ao produto e à variação exata do link de afiliado no Dossiê de 6 Campos (mesmo design, cor exata, proporção, material, quantidade de compartimentos/andares, formato de alças e subpeças). **É estritamente proibido gerar ou aprovar um objeto genérico ou apenas "parecido".**
  - Para gerar a **Folha do Produto** no Nano Banana, **anexar obrigatoriamente as imagens reais do anúncio oficial** (uso estritamente interno como referência visual, nunca publicadas) e comparar visualmente a folha gerada lado a lado com o anúncio antes de gerar qualquer Start/End Frame ou clipe de vídeo. Se divergir em cor, formato, detalhe ou número de peças, regenerar a Folha do Produto até ficar fiel.
- **Folha de Produto + Subpeça Crítica:** limitar a **no máximo 3 ou 4 vistas grandes e nítidas** (evitando 6 miniaturas pequenas), especificando material rígido vs. flexível e gerando close dedicado de qualquer subpeça móvel/pequena (válvula, tampa, trava, dobradiça) com cláusula no prompt proibindo que suma ou se desconecte.
- **Protocolo de vídeo (`{{FERRAMENTA_VIDEO_IA}}`):**
  - Motor padrão: **Veo 3.1 Lite**, clipes de **8 segundos**, **`Number of outputs = 1`**. Conferir custo e saldo atual de créditos diretamente na interface do Google Flow (via navegador autenticado ou print enviado pelo operador, pois não existe API pública de saldo de créditos) antes de gerar.
  - **Trava de 1 Ação Física por Clipe:** estritamente proibido agrupar múltiplas ações no mesmo clipe de 8s. Cada clipe foca em **1 única ação física lenta e previsível**.
  - **Ancoragem Anatômica e Anti-Interpenetração:** especificar em inglês exatamente onde cada dedo segura (ex.: *"both hands gripping only the outer rigid side handles, fingers strictly outside the solid walls, zero clipping or pass-through"*). Proibido dobrar/comprimir recipiente com objetos dentro; trena sempre apoiada fisicamente nas extremidades sobre piso ou bancada.
  - **Start Frame e End Frame:** obrigatórios em imagem para ações críticas (abrir, encaixar, dobrar, destampar, puxar) travando a geometria exata.
  - **Continuidade Visual `last frame -> próximo clipe`:** quando dois clipes consecutivos precisarem de continuidade exata de personagem, iluminação ou posição do objeto, extrair o último frame limpo do Clipe N com:
    ```bash
    python scripts/qa_denso.py --extract-last-frame <clipeN.mp4> --at <t_limpo> --out start_clipeN1.png
    ```
    (omita `--at` para capturar automaticamente o último frame estável) e use o PNG gerado como `Start Frame` do Clipe N+1 no Google Flow.
  - **Múltiplos ângulos reais contra *product drift*:** sempre que o anúncio oficial oferecer mais de um ângulo (frente, lateral, detalhe de alça/trava), anexe múltiplos ângulos reais como referência interna ao gerar a Folha do Produto no Nano Banana.
  - **Idioma e mapeamento (Regra Estrita):** **todos os prompts do Google Flow (Nano Banana e Veo 3.1 Lite) DEVEM ser escritos em INGLÊS**, mapeando explicitamente `reference image 1` = personagem e `reference image 2` = produto. Para o Veo 3.1 Lite, **proíba expressamente qualquer fala ou voz em inglês** (`no spoken words, no English voice, no dialogue, no narration, no talking to camera, no lip sync, subtle natural room ambience only`).
  - **Termos estritamente proibidos nos prompts:** `cinematic`, `4K`, `studio lighting`, `commercial`, `luxury`, `hyper-detailed`, `masterpiece`, `talking head`, `lip sync`.
  - **Upscale:** clipes 720p recebem upscale limpo (`lanczos`) na edição para **1080x1920**.

---

## Perfil 2: Direção de Criação e Retenção

- **Proporção de tela:** ~70% close ou plano médio das mãos operando o produto; ~20% plano aberto de costas ou perfil mostrando escala; máximo 5% a 10% de rosto na abertura ou fechamento. Proibido falar para a câmera e proibido sincronia labial.
- **Regra áudio-primeiro (100% em PORTUGUÊS DO BRASIL):** o áudio/narração final **nunca** é gerado dentro do Google Flow (que recebe prompts em inglês e gera apenas vídeo sem fala). Gere a narração completa em **português do Brasil (PT-BR)** fora do vídeo antes dos cortes, usando voz sintética fixa (`{{VOZ_TTS_PADRAO}}`, sem clonar voz do operador). Na VM Linux do Muse, a rota gratuita e headless padrão é **`edge-tts`** usando `pt-BR-AntonioNeural` com **`--rate=+0%`** como configuração calibrada oficial (~172 PPM, dentro da faixa obrigatória **165 a 180 PPM**), ou `pt-BR-FranciscaNeural`, gerando `.mp3` e legendas/timestamps `.vtt`. Na montagem, `scripts/montar_reel.py` descarta automaticamente qualquer áudio original dos clipes brutos do Flow (`a=0`) e aplica apenas a narração em português + trilha instrumental.
- **Teste oficial de fumaça da VM:** para validar `ffmpeg`, `ffprobe`, Pillow, `qa_denso.py`, `lint_roteiro.py`, ducking e render vertical antes da primeira peça real, execute `python scripts/montar_reel.py --demo --outdir tmp/demo` (use `--demo-offline` se a VM estiver sem rede externa). Consulte `tools/REGISTRY.md` para detalhes de binários e conectores.
- **Ritmo:** cortes secos de **1,0 a 3,0 segundos** sincronizados aos timestamps reais da narração + música instrumental baixa com ducking automático. Primeira pessoa apenas de demonstração ("olha como encaixa"), nunca de posse ou compra.

---

## Perfil 3: Compliance Publicitário e Direito Digital

- `#publi` e aviso `Simulação` visíveis desde `0,0s` nos cantos superiores.
- **Rótulo nativo de IA obrigatório:** ativar a marcação nativa de conteúdo gerado por IA na plataforma (`is_ai_generated: true` via Instagram Graph API). O texto `Simulação` não substitui o rótulo nativo.
- **Fidelidade absoluta ao Dossiê de 6 Campos:** não exagerar capacidade, carga ou resistência; não afirmar atributo em conflito; proibido fingir compra, posse, entrega, unboxing, teste ou uso contínuo. Preço nunca entra no vídeo.

---

## Perfil 4: Arquitetura Determinística, QA Denso 0,5s e Rejeição Automática

### Arquitetura em 3 etapas desacopladas
1. **Orquestração (Muse):** lê Dossiê reconferido -> aprova roteiro no Portão de Veto Narrativo -> gera narração TTS + timestamps -> gera prompts e folhas/frames.
2. **Fábrica de Clipes (Google Flow):** gera apenas clipes brutos mudos de 8s.
3. **Montagem Determinística por Código (`scripts/`):**
   - **Passo A — QA Denso (`scripts/qa_denso.py`):** rodar em cada clipe bruto de 8s para extrair **1 frame a cada 0,5s (16 quadros com timestamp queimado)** em grade `4x4` e gerar/atualizar `qa-checklist-fisica.json`.
   - **Passo B — Inspeção Física Obrigatória:** preencher para cada clipe em `qa-checklist-fisica.json`:
     - `produto_identico_ao_anuncio` (`true/false`): o objeto no vídeo é visualmente idêntico à variação exata do anúncio no Dossiê (cor, design, proporção, peças), sem parecer objeto genérico?
     - `subpeca_estavel` (`true/false`): alguma subpeça sumiu, surgiu do nada ou mudou de forma?
     - `sem_interpenetracao_mao` (`true/false`): alguma mão, dedo ou trena atravessou parede sólida?
     - `escala_e_material_fieis` (`true/false`): houve deformação de escala ou material?
     - `ancora_continuidade_ok` (`true/false`): a âncora fixa de continuidade permaneceu intacta?
     - `aprovado_para_corte` (`true/false`) e `janelas_limpas` (`[[t_in, t_out], ...]`).
   - **Passo C — Montagem (`scripts/montar_reel.py`):** valida travas pré-render (`approved_roteiro`, `qa_fisica_aprovado`, zero preço, zero termos proibidos, `#publi`, `Simulação`, `is_ai_generated: true`, PPM 165-180, cortes 1-3s dentro das `janelas_limpas`), renderiza textos brancos simples com sombra suave (zero pílula, zero contorno grosso) nas zonas seguras, exporta **MP4 1080x1920, 30 fps, H.264, AAC, áudio normalizado (-16 LUFS)** e gera capa de quadro real, `qa-final-denso.jpg` e `relatorio-qa.json`.

### Checklist de Rejeição Automática (descartar antes de mostrar ao operador)
Rejeite e refaça automaticamente se houver: **objeto genérico ou visualmente diferente do produto real do anúncio**; mão/dedo deformado ou interpenetração; produto deformado ou metamorfose; perda da âncora visual; criança/família fora de regra; texto gerado dentro da IA ou coberto pela UI; ausência de `#publi`, `Simulação` ou `is_ai_generated: true`; voz dessincronizada ou música alta; borda preta ou marca d'água de terceiro; fala para câmera / lip sync; fingimento de posse/compra/teste.

---

## Perfil 5: FinOps e Operações

- Orçamento adicional zero. **Consumir primeiro os créditos diários gratuitos** (que não acumulam) para banco de cenas de ambiente e folhas de referência; reservar créditos mensais pagos para lotes aprovados.
- **Recorte Cirúrgico FinOps:** se um clipe de 8s tiver defeito físico apenas em parte da duração (ex.: após 4,5s), mas possuir intervalo 100% limpo de 1,5s a 3,0s, registre apenas esse intervalo em `janelas_limpas` no `qa-checklist-fisica.json` e aproveite o trecho limpo sem gastar créditos regenerando o clipe inteiro.

---

## Perfil 6: Trava do Piloto Zero

- Nenhuma variável de teste e nenhum lote semanal podem iniciar antes da aprovação expressa do **Piloto Zero** (1 Produto Único de 25 a 35s, edição limpa sem legenda dinâmica, música baixa sob a voz).

---

## Próxima Skill Recomendada (Encadeamento)

- **Após gerar o MP4 final, capa, `qa-final-denso.jpg` e `relatorio-qa.json`:** execute a skill de verificação (`verificacao_antes_de_declarar_pronto` nativa ou `verificacao-antes-de-declarar-pronto`) para assistir/conferir a peça real item a item e, em seguida, acione `afiliado-04-distribuicao-conversao` para montar o pacote de publicação, Descrição em 2 Dobras e automação/entrega de DM.
- **Em caso de dúvida sobre motor de vídeo, TTS ou limitações de conectores:** consulte `tools/REGISTRY.md`.

---

## Available connectors

- [Instagram](/opt/hatch/connectors/instagram/CONNECTOR.md) for reference checks on published reels and `is_ai_generated: true` support.
- Use `muse.connector_search` and `muse.skill_search` (or [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md)) for additional media/storage integrations when needed.
