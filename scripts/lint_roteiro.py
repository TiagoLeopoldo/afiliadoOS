#!/usr/bin/env python3
"""Linter deterministico de roteiros (Portao de Veto Narrativo - Bloco 4).

Valida roteiros antes da geracao de audio TTS ou gasto de creditos de video:
- Texto vazio e faixa de palavras por formato (165-180 PPM)
- Cliches genericos de abertura/enrolacao
- Algarismos soltos no texto TTS (exige escrita por extenso)
- Mencao a preco no roteiro
- Fingimento de posse, compra ou teste fisico (CONAR 2026)
- Termos proibidos da marca, travessao e setas horizontais
- CTA unico e claro no terco final (sem CTA duplo/diluido)

Uso:
  python lint_roteiro.py --text "..." --format produto_unico --json
  python lint_roteiro.py --file roteiro.txt --format lista_3
  python lint_roteiro.py --manifest manifesto-v1.example.json --json
"""

import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path

FORMAT_LIMITS = {
    "produto_unico": {
        "min_hard": 65,
        "min_warn": 70,
        "max_warn": 102,
        "max_hard": 115,
    },
    "lista_3": {
        "min_hard": 95,
        "min_warn": 100,
        "max_warn": 145,
        "max_hard": 155,
    },
}

CLICHES = [
    "voce ja passou por isso",
    "olha que incrivel",
    "vai mudar sua vida",
    "mudou minha vida",
    "assista ate o final",
    "fica ate o final",
    "nao acreditei",
    "o melhor produto do mundo",
    "olha esse canto",
    "vem comigo conferir",
    "voce precisa ver isso",
    "sai de cena",
]

POSSESSION_PATTERNS = [
    "eu comprei",
    "eu testei",
    "testei aqui",
    "chegou aqui em casa",
    "uso todo dia",
    "faz meses que uso",
    "unboxing",
    "comprei para testar",
    "na minha casa eu uso",
]

PRICE_PHRASES = [
    "por apenas",
    "custa so",
    "so custa",
    "promocao relampago",
]

ADJECTIVE_REAIS_ALLOWLIST = {
    "medidas",
    "fotos",
    "imagens",
    "limites",
    "fatos",
    "dados",
    "casos",
    "itens",
    "produtos",
    "beneficios",
    "detalhes",
    "resultados",
    "exemplos",
    "motivos",
    "problemas",
    "ganhos",
    "numeros",
    "ambientes",
    "clientes",
    "usuarios",
    "testes",
    "necessidades",
    "dimensoes",
}

FORBIDDEN_CHARS = [
    ("\u2014", "travessao (\u2014)"),
    ("\u2192", "seta horizontal (\u2192)"),
    ("\u2190", "seta horizontal (\u2190)"),
    ("\u2194", "seta horizontal (\u2194)"),
]

COMMENT_CTA_RE = re.compile(r"\b(comenta|comente|escreve|escreva|digita|digite)\b")
SECONDARY_CTA_RE = re.compile(r"\b(salva|salve|curte|curta|segue|siga|compartilha|compartilhe)\b")


def normalize_text(text: str) -> str:
    """Remove acentos, reduz espacos e converte para minusculas."""
    nfkd = unicodedata.normalize("NFKD", text)
    ascii_str = "".join(ch for ch in nfkd if not unicodedata.combining(ch))
    return re.sub(r"\s+", " ", ascii_str).lower().strip()


def count_words(text: str) -> int:
    """Conta palavras do roteiro."""
    return len(re.findall(r"\S+", text.strip()))


def has_price_mention(raw_text: str, norm_text: str) -> str | None:
    """Detecta mencoes a preco sem falso positivo em adjetivos como 'medidas reais'."""
    if re.search(r"r\s*\$", raw_text, re.IGNORECASE):
        return "simbolo 'R$'"
    for phrase in PRICE_PHRASES:
        if re.search(rf"\b{re.escape(phrase)}\b", norm_text):
            return f"expressao '{phrase}'"
    tokens = re.findall(r"[a-z0-9]+", norm_text)
    for idx, tok in enumerate(tokens):
        if tok == "reais":
            prev_tok = tokens[idx - 1] if idx > 0 else ""
            if prev_tok not in ADJECTIVE_REAIS_ALLOWLIST:
                return "termo 'reais'"
    return None


def analyze_script(
    text: str,
    fmt: str = "produto_unico",
    forbidden_terms: list[str] | None = None,
    strict: bool = False,
    cta_field: str | None = None,
) -> dict:
    """Executa todas as regras deterministicas do Portao de Veto Narrativo."""
    errors: list[str] = []
    warnings: list[str] = []

    if fmt not in FORMAT_LIMITS:
        errors.append(f"Formato invalido '{fmt}'. Use 'produto_unico' ou 'lista_3'.")
        fmt_cfg = FORMAT_LIMITS["produto_unico"]
    else:
        fmt_cfg = FORMAT_LIMITS[fmt]

    clean_text = (text or "").strip()
    words = re.findall(r"\S+", clean_text)
    word_count = len(words)

    metrics = {
        "word_count": word_count,
        "est_duration_165ppm_s": round((word_count / 165.0) * 60.0, 2) if word_count else 0.0,
        "est_duration_172ppm_s": round((word_count / 172.0) * 60.0, 2) if word_count else 0.0,
        "est_duration_180ppm_s": round((word_count / 180.0) * 60.0, 2) if word_count else 0.0,
    }

    if not clean_text:
        errors.append("Roteiro vazio: informe o texto da narracao.")
        return {
            "status": "VETO",
            "format": fmt,
            "metrics": metrics,
            "errors": errors,
            "warnings": warnings,
        }

    # 1. Faixa de palavras
    if word_count < fmt_cfg["min_hard"]:
        errors.append(
            f"Roteiro curto demais para '{fmt}': {word_count} palavras (minimo {fmt_cfg['min_hard']})."
        )
    elif word_count > fmt_cfg["max_hard"]:
        errors.append(
            f"Roteiro longo demais para '{fmt}': {word_count} palavras (maximo {fmt_cfg['max_hard']})."
        )
    elif word_count < fmt_cfg["min_warn"]:
        warnings.append(
            f"Roteiro abaixo da zona ideal de '{fmt}': {word_count} palavras (recomendado >= {fmt_cfg['min_warn']})."
        )
    elif word_count > fmt_cfg["max_warn"]:
        warnings.append(
            f"Roteiro acima da zona ideal de '{fmt}': {word_count} palavras (recomendado <= {fmt_cfg['max_warn']})."
        )

    norm_text = normalize_text(clean_text)

    # 2. Cliches genericos
    for cliche in CLICHES:
        if re.search(rf"\b{re.escape(cliche)}\b", norm_text):
            errors.append(f"Cliche de abertura/enrolacao detectado: '{cliche}'.")

    # 3. Algarismos soltos no texto TTS
    digit_matches = re.findall(r"\d+", clean_text)
    if digit_matches:
        errors.append(
            f"Algarismos soltos detectados no texto TTS ({', '.join(digit_matches)}): escreva todos os numeros, medidas e codigos por extenso."
        )

    # 4. Preco no roteiro
    price_hit = has_price_mention(clean_text, norm_text)
    if price_hit:
        errors.append(f"Mencao a preco detectada ({price_hit}): preco nunca entra no roteiro.")

    # 5. Fingimento de posse, compra ou teste fisico (CONAR 2026)
    for pat in POSSESSION_PATTERNS:
        if re.search(rf"\b{re.escape(pat)}\b", norm_text):
            errors.append(f"Fingimento de posse/compra/teste fisico detectado ('{pat}'): proibido pelo compliance CONAR.")

    # 6. Formatacao vedada (travessao e setas horizontais)
    scan_targets = [("narration_text", clean_text)]
    if cta_field:
        scan_targets.append(("cta", cta_field))

    for field_name, field_val in scan_targets:
        for ch, desc in FORBIDDEN_CHARS:
            if ch in field_val:
                errors.append(f"Formatacao vedada em '{field_name}': {desc} nao permitido.")

    # 7. Termos proibidos configurados pela marca
    for term in forbidden_terms or []:
        clean_term = str(term).strip()
        if not clean_term:
            continue
        norm_term = normalize_text(clean_term)
        if not norm_term:
            continue
        for field_name, field_val in scan_targets:
            if re.search(rf"\b{re.escape(norm_term)}\b", normalize_text(field_val)):
                errors.append(f"Termo proibido '{clean_term}' detectado em '{field_name}'.")

    # 8. CTA unico e presente no terco final (ultimos 35% das palavras)
    tail_start = int(word_count * 0.65)
    tail_text = normalize_text(" ".join(words[tail_start:]))
    has_comment_cta = bool(COMMENT_CTA_RE.search(tail_text))
    has_secondary_cta = bool(SECONDARY_CTA_RE.search(tail_text))

    if not has_comment_cta:
        errors.append(
            "Ausencia de CTA claro de comentario no terco final (use 'comenta', 'comente', 'escreve', 'escreva', 'digita' ou 'digite')."
        )
    elif has_secondary_cta:
        errors.append("CTA diluido: mantenha apenas 1 acao clara no fecho.")

    if cta_field is not None:
        cta_clean = str(cta_field).strip()
        if not cta_clean:
            errors.append("Campo 'cta' do manifesto esta vazio.")
        else:
            cta_price = has_price_mention(cta_clean, normalize_text(cta_clean))
            if cta_price:
                errors.append(f"Mencao a preco detectada no campo 'cta' ({cta_price}).")

    if strict and warnings:
        errors.extend([f"[strict] {w}" for w in warnings])
        warnings = []

    status = "PASS" if not errors else "VETO"
    return {
        "status": status,
        "format": fmt,
        "metrics": metrics,
        "errors": errors,
        "warnings": warnings,
    }


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Linter deterministico de roteiros (Portao de Veto Narrativo - Bloco 4)."
    )
    src_group = parser.add_mutually_exclusive_group(required=True)
    src_group.add_argument("--text", help="Texto direto do roteiro.")
    src_group.add_argument("--file", help="Caminho para arquivo .txt com o roteiro.")
    src_group.add_argument("--manifest", help="Caminho para manifesto JSON v1.")

    parser.add_argument(
        "--format",
        choices=["produto_unico", "lista_3"],
        default=None,
        help="Formato do roteiro (padrao: 'produto_unico', ou valor de 'format' no manifesto).",
    )
    parser.add_argument(
        "--forbidden-terms",
        default="",
        help="Lista opcional de termos proibidos separados por virgula.",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Converte warnings de faixa de palavras em erros.",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        dest="as_json",
        help="Imprime resultado completo estruturado em JSON.",
    )
    args = parser.parse_args()

    cli_terms = [t.strip() for t in args.forbidden_terms.split(",") if t.strip()]
    cta_field = None
    manifest_terms: list[str] = []

    if args.text is not None:
        text = args.text
        fmt = args.format or "produto_unico"
    elif args.file is not None:
        file_path = Path(args.file)
        if not file_path.exists():
            raise SystemExit(f"Erro: arquivo nao encontrado: {file_path}")
        text = file_path.read_text(encoding="utf-8")
        fmt = args.format or "produto_unico"
    else:
        manifest_path = Path(args.manifest)
        if not manifest_path.exists():
            raise SystemExit(f"Erro: manifesto nao encontrado: {manifest_path}")
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        text = manifest.get("narration_text", "")
        fmt = args.format or manifest.get("format", "produto_unico")
        manifest_terms = [str(t) for t in manifest.get("forbidden_terms", [])]
        cta_field = manifest.get("cta", "")

    all_terms = manifest_terms + cli_terms
    result = analyze_script(
        text=text,
        fmt=fmt,
        forbidden_terms=all_terms,
        strict=args.strict,
        cta_field=cta_field,
    )

    if args.as_json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        m = result["metrics"]
        print(
            f"[{result['status']}] formato={result['format']} | palavras={m['word_count']} | "
            f"est_172ppm={m['est_duration_172ppm_s']}s"
        )
        for err in result["errors"]:
            print(f"  ERRO: {err}")
        for warn in result["warnings"]:
            print(f"  AVISO: {warn}")

    sys.exit(0 if result["status"] == "PASS" else 1)


if __name__ == "__main__":
    main()
