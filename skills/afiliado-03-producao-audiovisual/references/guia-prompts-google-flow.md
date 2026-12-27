# Guia de Engenharia de Prompts para Google Flow (Nano Banana + Veo 3.1 Lite)

Use este guia em conjunto com `~/workspace/custom-skills/afiliado-03-producao-audiovisual/SKILL.md`.

> **Regra de Idioma Separado (Obrigatória):**
> 1. **Prompts enviados ao Google Flow (imagem e vídeo):** **100% em INGLÊS**, com cláusula explícita proibindo qualquer fala ou diálogo em inglês no vídeo (`no spoken words, no English voice, no dialogue, no narration`).
> 2. **Áudio / Narração do Reel:** gerado **100% em PORTUGUÊS DO BRASIL (PT-BR)** fora do Google Flow via `edge-tts` (`pt-BR-AntonioNeural` ou `pt-BR-FranciscaNeural`, `--rate=+0%`). O `montar_reel.py` descarta automaticamente a faixa de áudio dos clipes brutos do Flow.

---

## 1. Regras Invioláveis de Prompt

- **Produto idêntico ao anúncio (Zero Objeto Genérico):** antes de gerar qualquer clipe de vídeo, anexe múltiplos ângulos reais da variação exata do anúncio (salvos apenas como referência interna no Dossiê) ao gerar a **Folha do Produto** no Nano Banana para reduzir *product drift* em objetos complexos. Confira lado a lado se cor, formato, proporções, encaixes, número de peças/níveis e subpeças estão 100% fiéis ao produto vendido pelo link. Se parecer genérico, regenere a Folha do Produto antes de prosseguir.
- **Continuidade Visual `last frame -> próximo clipe`:** quando dois clipes consecutivos precisarem de continuidade exata de personagem, iluminação ou posição do produto, extraia o último frame limpo do Clipe N com `python scripts/qa_denso.py --extract-last-frame <clipeN.mp4> --at <t_limpo> --out start_clipeN1.png` e anexe o PNG gerado como `Start Frame` do Clipe N+1 no Google Flow.
- **Mapeamento fixo de referências:** `reference image 1` = folha oficial aprovada do personagem; `reference image 2` = folha oficial do produto (idêntica ao anúncio).
- **Termos estritamente proibidos:** `cinematic`, `4K`, `studio lighting`, `commercial`, `luxury`, `hyper-detailed`, `masterpiece`, `talking head`, `lip sync`.
- **Estética obrigatória:** luz natural doméstica, câmera fixa ou apoiada, enquadramento vertical `9:16`, textura realista de bom smartphone (`natural home light, realistic good smartphone photo texture, fixed camera`).
- **Trava de 1 ação física por clipe (8s):** nunca peça 2 ou 3 ações seguidas no mesmo clipe.

---

## 2. Templates Prontos para Copiar e Adaptar

### Template A — Folha do Personagem Original (Nano Banana, `Outputs = 1`)
> Clean character reference sheet on plain neutral background, vertical 9:16 layout showing one original Brazilian adult person (~32 years old, approachable everyday neighbor look, short neat hair, clean-shaven or neat short beard, plain neutral streetwear t-shirt without logos, neutral pants/shorts, simple sneakers), clean hands without tattoos, wearing a fixed dark-strap wristwatch on the left wrist as continuity anchor. Panels: front neutral standing, back/three-quarter view, and close-up of both clean hands showing the dark-strap watch on left wrist. No text, no watermarks, natural daylight, realistic smartphone photo texture.

### Template B — Folha do Produto Idêntico ao Anúncio + Subpeça Crítica (Nano Banana, máx 3-4 vistas + fotos reais anexadas como referência)
> Strictly reproduce the exact product shown in the attached official listing photos (identical geometry, exact color shade, exact handle shape, exact number of tiers/compartments, never substitute with a generic version). Clean product reference sheet with exactly 3 large sharp panels of [EXACT PRODUCT DESCRIPTION AND MATERIAL: e.g. rigid matte polypropylene frame vs flexible TPE folds] on a plain light background: panel 1 three-quarter view open/assembled; panel 2 folded/closed or alternative angle maintaining exact proportions; panel 3 dedicated macro close-up of the critical moving sub-part [e.g. tethered drain plug / hinge / lock latch]. No text, no watermarks, natural home light, realistic good smartphone photo texture.

### Template C — Folha do Cenário (Nano Banana, `Outputs = 1`)
> Clean reference sheet of one small bright Brazilian [ROOM: kitchen / laundry / home office] with realistic residential finishes, window with natural daylight, organized surfaces and an unobstructed clear area for product demonstration, showing wide view and surface close view, no people, no children, no text, realistic good smartphone photo texture.

### Template D — Start Frame e End Frame para Ação Crítica (Nano Banana)
- **Start Frame:**
  > Vertical 9:16 close-up in the bright Brazilian [ROOM] (reference image 1 person, reference image 2 product) showing clean hands with dark-strap watch on the left wrist positioned at [EXACT CONTACT POINT, e.g. outer rigid side handles, fingers strictly outside solid walls], product in initial state [folded/closed], natural daylight, realistic smartphone photo, no text.
- **End Frame:**
  > Exact same camera angle, lighting, hands, dark-strap watch on left wrist and [ROOM], now with the [PRODUCT] in final state [fully open/latched], hands still gripping only the outer rigid parts with zero finger clipping or pass-through, critical sub-part clearly attached and intact, no text.

### Template E — Clipe de Vídeo (Veo 3.1 Lite, 8s, `Number of outputs = 1`, em INGLÊS e sem fala)
- **Plano Aberto (Abertura / Fechamento para Loop):**
  > Reference image 1 is the person, reference image 2 is the exact [PRODUCT]. Wide vertical 9:16 shot of the bright clean Brazilian [ROOM], the person seen from behind and side wearing neutral streetwear and dark-strap watch on left wrist calmly places the [PRODUCT] into the clear area and steps back leaving space, fixed camera, natural home light, realistic good smartphone photo texture, no spoken words, no English voice, no dialogue, no narration, subtle natural room ambience only, no talking to camera, no text, 8 seconds.
- **Close de Mãos (1 Ação Física Lenta):**
  > Reference image 1 is the person, reference image 2 is the exact [PRODUCT]. Single slow predictable physical action: close-up of clean hands with dark-strap watch on the left wrist performing [SINGLE ACTION], both hands gripping only [EXACT RIGID POINTS], fingers strictly outside the solid walls, zero clipping or pass-through, [SUB-PART] clearly intact and attached, fixed camera, natural home light, realistic good smartphone photo texture, no spoken words, no English voice, no dialogue, no narration, subtle natural room ambience only, no talking to camera, no text, 8 seconds.
