# Biblioteca Modular de Clipes (`{{NOME_PROJETO}}`)

Catálogo de clipes aprovados de mãos operando produto, para recombinação econômica em **Listas de 3** sem desperdiçar créditos no Google Flow. Um clipe só entra como `Aprovado` aqui após passar pelo `scripts/qa_denso.py` (0,5s), pelo `scripts/montar_reel.py` e pela aprovação do operador.

| ID Produto | Produto | Ambiente / Cômodo | Objeção | Ação física gravada | Janela limpa (s) | Origem | Status |
|---|---|---|---|---|---|---|---|
| `{{CODIGO_PILOTO}}` | `{{NOME_PRODUTO_PILOTO}}` | `{{AMBIENTE_PILOTO}}` | `{{OBJECAO_PILOTO}}` | `{{ACAO_FISICA_PILOTO}}` | `0.0-8.0` *(preencher pós QA)* | Piloto Zero | Aguardando produção |

---

## Regras de Operação da Biblioteca Modular

1. **No Nível 1:** toda Lista de 3 deve recombinar exclusivamente clipes com status `Aprovado` nesta tabela, gerando no máximo 1 a 2 clipes novos de abertura/fechamento do ambiente e uma nova narração integrada.
2. **Controle de saturação:** cada produto pode aparecer no máximo **2 vezes em 30 dias** (1 em Produto Único e 1 em Lista de 3 com gancho diferente), salvo campeões validados a partir do Nível 3.
3. **Sincronia:** espelhe esta tabela na aba `Catalogo_e_Biblioteca` da Planilha Mestra (`templates/planilha-mestra/Catalogo_e_Biblioteca.csv`).
