# Relatório de Validação Automatizada: AfiliadoOS v1

Data da validação: 27 de dezembro de 2026  
Escopo auditado: **55 arquivos** da estrutura completa dentro de `v1/` (54 arquivos funcionais e documentais + este relatório).

---

## 1. Isolamento, Schema Meta Muse e Integridade da Estrutura

- **Isolamento absoluto:** nenhum arquivo ou pasta fora de `v1/` foi criado, alterado, movido ou apagado.
- **Compatibilidade estrita com Meta Muse (`skill.yaml`):** `9/9` arquivos em `skills/*/skill.yaml` validados com `PyYAML` mantendo exatamente as 5 chaves nativas (`name`, `title`, `description`, `category`, `include_in_prompt` booleano), sem chaves extras.
- **Encadeamento e registro central:** todas as 8 skills `afiliado-*` possuem seção `## Próxima Skill Recomendada (Encadeamento)` no corpo Markdown e referência a `tools/REGISTRY.md`.
- **Resíduos temporários:** `0` pastas `__pycache__` e `0` arquivos temporários dentro de `v1/`.

---

## 2. Saída Real do `scripts/validar_repo.py` (Todos os 6 Checks)

Comando executado na raiz do workspace: `python -B v1/scripts/validar_repo.py` -> **EXIT CODE `0` (`PASS`)**.

```text
[PASS] Check 1 - Privacidade e Sanitizacao
[PASS] Check 2 - Schema skill.yaml (Meta Muse)
[PASS] Check 3 - Planilha Mestra (CSV + JSON)
[PASS] Check 4 - Referencias Pos-Instalacao
[PASS] Check 5 - Pagina de Links (index.html)
[PASS] Check 6 - Compilacao e Testes Automatizados

Resultado final: PASS
```

Detalhamento técnico observado em `validar_repo.py --json`:
- **Check 1 (Privacidade e Sanitização):** `55` arquivos de texto auditados, `0` erros (e `0` hits na varredura adicional local via `--extra-blocked-file` externo com termos pessoais e da marca original).
- **Check 2 (Schema `skill.yaml`):** `9/9` arquivos validados sem chaves desconhecidas.
- **Check 3 (Planilha Mestra):** `6` abas verificadas (`Pecas.csv` = 32 cols, `Catalogo_e_Biblioteca.csv` = 20 cols com `S2:T5` isolado sem colisão, `Cliques_e_Vendas.csv` = 22 cols, `Financeiro_Mensal.csv` = 12 cols, `Pesquisa_Viva.csv` = 9 cols, `Backlog_Evolucao.csv` = 13 cols) com paridade 100% célula a célula frente a `planilha-mestra.json`.
- **Check 4 (Referências Pós-Instalação):** `9` documentos em `templates/crons/` e `skills/*/references/` verificados (`0` caminhos quebrados `skills/...`) e todos os `13` arquivos essenciais presentes.
- **Check 5 (Página de Links `index.html`):** `#publi` presente, `0` preços estáticos (`R$\s*\d+`), `0` imagens base64 embutidas.
- **Check 6 (Compilação e Testes Automatizados):**
  - `py_compile` em diretório temporário (`4/4` scripts `.py` em `scripts/`): `PASS`.
  - `lint_roteiro.py`: `PASS` (`rc=0`, `0` erros, `0` warnings, `word_count=90`, `est_duration_172ppm_s=31.4s`) em `scripts/manifesto-v1.example.json`; `VETO` (`rc=1`) confirmado nos 7 cenários negativos (`cliche`, `digito_solto`, `preco`, `fingimento_posse`, `cta_duplo`, `muito_curto`, `muito_longo`).
  - `montar_reel.py --dry-run`: `PASS` (`rc=0`, `ppm=171.97`, `total_cuts_duration_s=31.75`) em `scripts/manifesto-v1.example.json` com `--mock-voice-duration 31.4`; `VETO` (`rc=1`) confirmado nos 5 cenários negativos (`nivel_acentuado_dynamic_captions`, `anti_truncamento`, `overlay_start_ge_end`, `overlay_end_gt_total`, `price_label`).
  - Nota de ambiente local: nesta máquina Windows de validação, `ffmpeg` e `ffprobe` não estão instalados no `PATH`, portanto a execução completa de `--demo --demo-offline` e `--extract-last-frame` é executada na VM Linux do Meta Muse e na pipeline `.github/workflows/validate.yml` (Ubuntu com `ffmpeg` + `fonts-noto-core`).

---

## 3. Inventário Completo dos 55 Arquivos em `v1/`

1. `.github/workflows/validate.yml`
2. `.gitignore`
3. `GOAL.template.md`
4. `LICENSE`
5. `PROMPT_INICIAL_MUSE.md`
6. `README.md`
7. `RELATORIO_VALIDACAO_V1.md`
8. `ROADMAP.md`
9. `config/ata-de-decisoes.template.md`
10. `config/decisoes-vigentes.template.md`
11. `config/estado-nivel-esteira.template.md`
12. `config/projeto.template.md`
13. `scripts/lint_roteiro.py`
14. `scripts/manifesto-v1.example.json`
15. `scripts/montar_reel.py`
16. `scripts/qa-checklist-fisica.example.json`
17. `scripts/qa_denso.py`
18. `scripts/requirements.txt`
19. `scripts/validar_repo.py`
20. `skills/afiliado-00-onboarding-guiado/SKILL.md`
21. `skills/afiliado-00-onboarding-guiado/references/checklist-setup-canais-e-afiliados.md`
22. `skills/afiliado-00-onboarding-guiado/references/matriz-diagnostico-projeto-existente.md`
23. `skills/afiliado-00-onboarding-guiado/skill.yaml`
24. `skills/afiliado-01-comercial-dossie/SKILL.md`
25. `skills/afiliado-01-comercial-dossie/references/modelo-dossie-6-campos.md`
26. `skills/afiliado-01-comercial-dossie/skill.yaml`
27. `skills/afiliado-02-roteiro-escala/SKILL.md`
28. `skills/afiliado-02-roteiro-escala/references/biblioteca-modular-template.md`
29. `skills/afiliado-02-roteiro-escala/skill.yaml`
30. `skills/afiliado-03-producao-audiovisual/SKILL.md`
31. `skills/afiliado-03-producao-audiovisual/references/guia-prompts-google-flow.md`
32. `skills/afiliado-03-producao-audiovisual/skill.yaml`
33. `skills/afiliado-04-distribuicao-conversao/SKILL.md`
34. `skills/afiliado-04-distribuicao-conversao/references/templates-dm-e-bios.md`
35. `skills/afiliado-04-distribuicao-conversao/skill.yaml`
36. `skills/afiliado-05-dados-portoes/SKILL.md`
37. `skills/afiliado-05-dados-portoes/skill.yaml`
38. `skills/afiliado-06-evolucao-automacao/SKILL.md`
39. `skills/afiliado-06-evolucao-automacao/references/ficha-rfc-template.md`
40. `skills/afiliado-06-evolucao-automacao/skill.yaml`
41. `skills/afiliado-core/SKILL.md`
42. `skills/afiliado-core/skill.yaml`
43. `skills/verificacao-antes-de-declarar-pronto/SKILL.md`
44. `skills/verificacao-antes-de-declarar-pronto/skill.yaml`
45. `templates/crons/esteira-semanal.template.md`
46. `templates/crons/resumo-executivo-segunda.template.md`
47. `templates/pagina-links/index.html`
48. `templates/planilha-mestra/Backlog_Evolucao.csv`
49. `templates/planilha-mestra/Catalogo_e_Biblioteca.csv`
50. `templates/planilha-mestra/Cliques_e_Vendas.csv`
51. `templates/planilha-mestra/Financeiro_Mensal.csv`
52. `templates/planilha-mestra/Pecas.csv`
53. `templates/planilha-mestra/Pesquisa_Viva.csv`
54. `templates/planilha-mestra/planilha-mestra.json`
55. `tools/REGISTRY.md`
