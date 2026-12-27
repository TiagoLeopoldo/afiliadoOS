# Roadmap de Evolução (AfiliadoOS)

Este roadmap registra apenas o que está planejado após a **v1.1** atual, separando com transparência o que já funciona em código hoje do que ainda depende de desenvolvimento, validação empírica e aprovação futura.

---

## Estado Atual (v1.1 - Entregue)

- Governança completa por 8 skills (`afiliado-core` + `afiliado-00` a `afiliado-06`) com encadeamento explícito e compatibilidade estrita com o schema nativo de 5 chaves do Meta Muse.
- Suporte nativo a **Modo Zero (Caminho A)** e **Modo Projeto Existente (Caminho B somente leitura)**.
- Linter determinístico de roteiro (`scripts/lint_roteiro.py`) integrado ao montador.
- Extração de grade densa `0,5s` e de `last frame` (`scripts/qa_denso.py --extract-last-frame`).
- Montagem determinística vertical `1080x1920 30fps` com ducking e teste ponta a ponta offline/online (`scripts/montar_reel.py --demo`).
- Validação única automatizada (`scripts/validar_repo.py`) e CI contínua no GitHub Actions (`.github/workflows/validate.yml`).

---

## v1.2 - Suíte Comportamental de Skills (`evals/`)

- **Objetivo:** evitar regressões de prompt quando regras ou skills forem ajustadas via Ficha RFC.
- **Escopo planejado:**
  - Conjunto padronizado de cenários de entrada em `evals/` (Modo Zero, Projeto Existente com bloqueador crítico, produto com conflito de kit, roteiro com fingimento de posse CONAR e solicitação de avanço prematuro de `nivel_esteira`).
  - Asserções automáticas garantindo que o agente aciona os vetos corretos, preserva o modo somente leitura no diagnóstico e respeita a matriz de aprovação humana.

---

## v2.0 - Visão Computacional no QA, Fallback de Cena e Multi-Motores

- **Triagem automática de frames no `qa_denso.py`:**
  - Integração opcional de modelo de visão para atribuir nota de **1 a 10** comparando a grade densa `0,5s` contra as fotos oficiais do anúncio, destacando automaticamente candidatos a `janelas_limpas` para revisão final do operador.
- **Fallback visual automático por cena no `montar_reel.py`:**
  - Quando um clipe específico falhar 2 vezes no gerador de vídeo IA por defeito físico, permitir fallback determinístico com zoom suave controlado sobre frame limpo aprovado ou cartão de medida legível (preservando a fidelidade ao anúncio sem gastar créditos extras).
- **Suporte opcional modular a múltiplos motores de vídeo via `tools/REGISTRY.md`:**
  - Camada de adaptadores de prompt e parâmetros para alternar motores (ex.: Veo 3.1 Lite, Kling, Seedance ou Veo via Vertex AI) mediante Ficha RFC aprovada e rollback documentado, sem quebrar o contrato de saída de clipes brutos para `qa_denso.py` e `montar_reel.py`.
