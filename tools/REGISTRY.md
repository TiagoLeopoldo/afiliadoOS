# Registro Central de Ferramentas e Conectores (AfiliadoOS)

Este documento mapeia todas as ferramentas, conectores nativos do **Meta Muse**, scripts determinísticos locais e alternativas intercambiáveis aprovadas para o projeto. Consulte este registro antes de sugerir novos serviços, APIs ou integrações.

---

## 1. Conectores Nativos da VM do Meta Muse

| Conector / Ferramenta | Caminho ou Chamada no Muse | Uso Oficial na Esteira | Observação / Escopo |
|---|---|---|---|
| **Instagram** | `/opt/hatch/connectors/instagram/CONNECTOR.md` | Leitura somente leitura (Etapa B.1), coleta espaçada (`1h`, `24h`, `72h`, `7d`) e publicação aprovada | Exige `is_ai_generated: true` em Reels gerados por IA |
| **Threads** | `/opt/hatch/connectors/threads/CONNECTOR.md` | Reaproveitamento nativo em texto + link em resposta (Nível 1+) | Sem edição externa antes de aprovação expressa |
| **Facebook** | `/opt/hatch/connectors/facebook_cli/CONNECTOR.md` | Checagem e republicação de Reels vencedores (Nível 2+) | Se vínculo Meta falhar, operar Página independente |
| **Google Drive** | `/opt/hatch/connectors/google_drive/CONNECTOR.md` | Hospedagem e sincronia da Planilha Mestra quando aprovado | Preservar paridade com CSVs e JSON em `templates/planilha-mestra/` |
| **Descoberta Dinâmica** | `muse.connector_search`, `muse.skill_search` | Localizar conectores ou skills adicionais na VM | Usar antes de propor integrações customizadas |
| **Setup de Novos Conectores** | `/opt/muse/skills/custom-connector-setup/SKILL.md` | Configurar API mantida ou servidor MCP quando faltar conector nativo | Exige Ficha RFC e aprovação expressa do operador |

---

## 2. Stack Local Executada na VM (Custo R$ 0)

- **Runtime Python:** Python `3.10+` em ambiente virtual `.venv` (recomendado por compatibilidade PEP 668 sem `root`) ou `--user`.
- **Dependências Python (`scripts/requirements.txt`):**
  - `Pillow` (`>= 10.0.0`): grades densas `4x4`, textos limpos com sombra suave e capas.
  - `openpyxl` (`>= 3.1.0`): geração e sincronia de `templates/planilha-mestra/planilha-mestra.xlsx`.
  - `edge-tts` (`>= 6.1.0`): síntese de voz PT-BR headless gratuita (`pt-BR-AntonioNeural` com `--rate=+0%` calibrado para ~172 PPM, ou `pt-BR-FranciscaNeural`, gerando `.mp3` e `.vtt`).
- **Binários de mídia no `PATH`:** `ffmpeg` e `ffprobe`, além de fontes TrueType Linux (`NotoSans-Bold` / `DejaVuSans-Bold` / `LiberationSans-Bold`).
- **Scripts determinísticos em `scripts/`:**
  - `scripts/lint_roteiro.py`: Portão de Veto Narrativo em código (clichês, dígitos no TTS, preço, fingimento de posse CONAR, termos proibidos, CTA duplo e faixa de palavras).
  - `scripts/qa_denso.py`: extração de frames a cada `0,5s` (grade `4x4` + `qa-checklist-fisica.json`) e extração de `last frame` (`--extract-last-frame`) para continuidade no Google Flow.
  - `scripts/montar_reel.py`: montagem vertical `1080x1920 30fps` H.264/AAC com ducking (`sidechaincompress`), `loudnorm`, capas, `qa-final-denso.jpg`, `relatorio-qa.json` e teste ponta a ponta via `--demo` (`--demo-offline` sem internet).
  - `scripts/validar_repo.py`: auditoria única do repositório (privacidade, `skill.yaml`, Planilha Mestra, referências, página de links, `py_compile`, `lint_roteiro.py` e `--dry-run`).

---

## 3. Ferramentas Externas e Alternativas Intercambiáveis (Política de Custo)

| Função | Padrão Oficial (Orçamento Inicial Zero) | Alternativas Futuras / Intercambiáveis | Trava de Custo e Governança |
|---|---|---|---|
| **Imagem e Vídeo IA** | Google Flow (Nano Banana para folhas/frames + Veo 3.1 Lite 8s, `Number of outputs = 1`, consumindo primeiro os 50 créditos diários gratuitos) | Kling, Seedance, Veo via Vertex AI | Alternativa futura somente no Nível 2+ com Ficha RFC aprovada e rollback |
| **Automação de DM / Comentários** | **Manual no Direct no Nível 1** (custo R$ 0, zero ferramenta adicional, usando `templates-dm-e-bios.md`) | Ferramenta homologada na API oficial da Meta (ex.: ManyChat gratuito/teste no Nível 1) | Plano pago restrito ao **Nível 2+** mediante volume comprovado, aprovação expressa e trava financeira de excedente |
| **Hospedagem da Página de Links** | Cloudflare Pages (gratuito) | Netlify ou Vercel | Se conector não tiver escopo `page.write` no Cloudflare Pages, fazer upload manual do `index.html` no painel |
| **Planilha Mestra** | CSV + JSON locais (`templates/planilha-mestra/`) + `.xlsx` via `openpyxl` | Espelho no Google Sheets via conector Drive | Manter 100% de paridade entre `.xlsx`, os 6 CSVs e `planilha-mestra.json` |

---

## 4. Limitações Conhecidas da Plataforma (Anti-Alucinação)

1. **Canal do WhatsApp (Nível 3):** não possui agendamento automático via conector oficial no Meta Muse; mensagens aprovadas seguem por envio manual assistido pelo operador.
2. **Saldo de créditos do Google Flow:** não existe API pública de consulta de saldo; conferir diretamente na interface autenticada do navegador ou por print enviado pelo operador.
3. **Crons e rotinas agendadas:** arquivos em `templates/crons/` são especificações de referência; nunca basta copiar um `.md` para uma pasta. O agendamento ativo precisa ser criado pelo **agendador nativo do Meta Muse** mediante aprovação expressa.
4. **Instagram Graph API:** exige coleta espaçada por peça (`1h`, `24h`, `72h`, `7d`). Polling contínuo é proibido para proteger limites de conta nova.
