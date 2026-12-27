# Ata de Decisões (`{{NOME_PROJETO}}`)

- **Versão atual da ata:** 1.0
- **Data de criação:** `{{DATA_INICIO}}`
- **Entradas registradas:** `DEC-001`

> Síntese imutável e versionada das decisões do projeto.
> **Regra de registro:** nunca apague nem reescreva uma decisão antiga para fingir que ela sempre foi a atual. Quando algo mudar, crie uma nova entrada sequencial (`DEC-002`, `DEC-003`...) ao fim deste arquivo, indicando qual decisão ela substitui, e atualize `config/decisoes-vigentes.md` e a skill afetada na mesma conversa.

## Modelo padrão de nova entrada

```markdown
## DEC-XXX — Título curto da decisão
- **Data:** YYYY-MM-DD
- **Status:** vigente | substituida | rejeitada | proposta_pendente
- **Origem:** Decisão do operador | Proposta do Muse aprovada | Ajuste por gatilho
- **Decisão:** Descrição clara e objetiva do que foi decidido.
- **Motivo:** Razão prática ou dado verificado que embasou a decisão.
- **Substitui:** Nenhuma | DEC-YYY
- **Impacto:** O que muda na operação a partir desta decisão.
- **Atualizar:** Arquivos de config, skills ou scripts afetados.
```

---

## Registro histórico

## DEC-001 — Inicialização da arquitetura AfiliadoOS em Fase 0 (Onboarding)
- **Data:** `{{DATA_INICIO}}`
- **Status:** vigente
- **Origem:** Instalação do repositório template AfiliadoOS
- **Decisão:** Inicializar a operação exclusivamente em `Fase 0 - Onboarding`, com `nivel_esteira` travado antes do Nível 1, subordinando toda produção de roteiros, vídeos, publicações, gastos, alterações de perfil e mudanças de regras à aprovação expressa de `{{NOME_OPERADOR}}`.
- **Motivo:** Garantir que o operador construa nicho, marca, canais públicos, cadastros de afiliado, página de links, planilha mestra e Piloto Zero com zero improviso, zero vazamento de dados pessoais e zero gasto prematuro de créditos.
- **Substitui:** Nenhuma
- **Impacto:** Ativa a skill `afiliado-00-onboarding-guiado` como porta de entrada obrigatória antes da liberação de produção em lote ou agendamento.
- **Atualizar:** `config/estado-nivel-esteira.md`, `config/projeto.md`, `config/decisoes-vigentes.md`.
