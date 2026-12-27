#!/usr/bin/env python3
"""Validador unico e deterministico do repositorio AfiliadoOS.

Executa 6 checks obrigatorios e retorna exit code 0 apenas com 100% PASS:
1. Privacidade e sanitizacao (0 vazamentos, 0 caminhos hardcoded em .py)
2. Schema skill.yaml (exatamente as 5 chaves nativas do Meta Muse)
3. Planilha Mestra (contagem exata de colunas, S2:T5 sem colisao, paridade 100% CSV vs JSON)
4. Referencias pos-instalacao (sem caminhos quebrados skills/... e arquivos essenciais presentes)
5. Pagina de links index.html (#publi, sem preco estatico, sem base64 pesado)
6. Compilacao py_compile em tempdir + testes reais em subprocesso de lint_roteiro.py e montar_reel.py --dry-run

Uso:
  python scripts/validar_repo.py
  python scripts/validar_repo.py --json
  python scripts/validar_repo.py --extra-blocked-file /caminho/externo/termos.txt
"""

import argparse
import copy
import csv
import json
import py_compile
import re
import subprocess
import sys
import tempfile
from pathlib import Path

try:
    import yaml
except ImportError:
    yaml = None

REPO_ROOT = Path(__file__).resolve().parent.parent

SKIP_DIRS = {".git", "__pycache__", ".venv", "venv", "node_modules", "tmp"}
TEXT_EXTS = {
    ".md",
    ".py",
    ".json",
    ".yaml",
    ".yml",
    ".csv",
    ".html",
    ".txt",
    ".sh",
    ".gitignore",
}

EXPECTED_SKILL_KEYS = {"name", "title", "description", "category", "include_in_prompt"}

EXPECTED_CSV_COLS = {
    "Pecas.csv": 32,
    "Catalogo_e_Biblioteca.csv": 20,
    "Cliques_e_Vendas.csv": 22,
    "Financeiro_Mensal.csv": 12,
    "Pesquisa_Viva.csv": 9,
    "Backlog_Evolucao.csv": 13,
}

REQUIRED_FILES = [
    "README.md",
    "PROMPT_INICIAL_MUSE.md",
    "GOAL.template.md",
    "ROADMAP.md",
    "instalar.sh",
    "tools/REGISTRY.md",
    "templates/pagina-links/index.html",
    "scripts/instalar_muse.py",
    "scripts/lint_roteiro.py",
    "scripts/qa_denso.py",
    "scripts/montar_reel.py",
    "scripts/validar_repo.py",
    "scripts/manifesto-v1.example.json",
    "scripts/qa-checklist-fisica.example.json",
    ".github/workflows/validate.yml",
]

ALLOWED_PUBLIC_REPO_URLS = (
    "https://github.com/tiagoleopoldo/afiliadoos",
)

EMAIL_RE = re.compile(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}")
CPF_RE = re.compile(r"\b\d{3}\.\d{3}\.\d{3}-\d{2}\b")
UNCLOSED_PLACEHOLDER_RE = re.compile(r"\{\{[^}\n]*$")
BROKEN_SKILL_REF_RE = re.compile(r"(?<![a-zA-Z0-9_/-])skills/")
STATIC_PRICE_RE = re.compile(r"R\$\s*\d+", re.IGNORECASE)
BASE64_IMG_RE = re.compile(r"data:image/", re.IGNORECASE)

GENERIC_SENSITIVE_PATTERNS = [
    ("url_externa_ou_encurtador", re.compile(r"https?://[a-z0-9.-]+\.[a-z]{2,6}/\S+", re.IGNORECASE)),
    ("prefixo_id_interno_nao_padrao", re.compile(r"\b(?!DEC-|RFC-|UTF-|ISO-)[A-Z]{3}-\d+\b")),
    ("caminho_local_windows_users", re.compile(r"C:(?:/|\\)Users(?:/|\\)", re.IGNORECASE)),
    ("caminho_local_home_absoluto", re.compile(r"/home/[a-zA-Z0-9._-]+/", re.IGNORECASE)),
]


def is_text_file(path: Path) -> bool:
    """Identifica arquivos de texto auditaveis pelo validador."""
    if path.name in {"LICENSE", ".gitignore"}:
        return True
    return path.suffix.lower() in TEXT_EXTS


def iter_repo_files() -> list[Path]:
    """Lista todos os arquivos da arvore do repositorio ignorando pastas transitorias."""
    files: list[Path] = []
    for p in sorted(REPO_ROOT.rglob("*")):
        if not p.is_file():
            continue
        rel_parts = set(p.relative_to(REPO_ROOT).parts[:-1])
        if rel_parts & SKIP_DIRS:
            continue
        files.append(p)
    return files


def check_privacy(extra_blocked_file: Path | None = None) -> dict:
    """Check 1: Privacidade, sanitizacao e zero caminhos hardcoded."""
    errors: list[str] = []
    extra_terms: list[str] = []

    if extra_blocked_file:
        if not extra_blocked_file.exists():
            errors.append(f"Arquivo --extra-blocked-file nao encontrado: {extra_blocked_file}")
        else:
            for line in extra_blocked_file.read_text(encoding="utf-8").splitlines():
                clean = line.strip()
                if clean and not clean.startswith("#"):
                    extra_terms.append(clean)

    scanned = 0
    for fpath in iter_repo_files():
        if extra_blocked_file and fpath.resolve() == extra_blocked_file.resolve():
            continue
        if not is_text_file(fpath):
            continue
        scanned += 1
        rel = fpath.relative_to(REPO_ROOT).as_posix()
        txt = fpath.read_text(encoding="utf-8", errors="replace")

        for match in EMAIL_RE.finditer(txt):
            email_val = match.group(0).lower()
            if not email_val.endswith(("@example.com", "@example.org", "@example.net")):
                errors.append(f"[{rel}] Email real detectado: {email_val}")

        if CPF_RE.search(txt):
            errors.append(f"[{rel}] Padrao de CPF detectado.")

        for pat_name, pat in GENERIC_SENSITIVE_PATTERNS:
            for match in pat.finditer(txt):
                # Evitar falso positivo na propria definicao do regex dentro de validar_repo.py
                if fpath.resolve() == Path(__file__).resolve():
                    continue
                val_lower = match.group(0).lower()
                if pat_name == "url_externa_ou_encurtador" and any(
                    val_lower.startswith(allowed) for allowed in ALLOWED_PUBLIC_REPO_URLS
                ):
                    continue
                errors.append(f"[{rel}] Padrao sensivel '{pat_name}' detectado.")
                break

        for line_no, line in enumerate(txt.splitlines(), 1):
            if UNCLOSED_PLACEHOLDER_RE.search(line):
                braces = chr(123) * 2
                errors.append(f"[{rel}:{line_no}] Placeholder '{braces}' nao fechado na linha.")

        if extra_terms:
            lower_txt = txt.lower()
            for term in extra_terms:
                if term.lower() in lower_txt:
                    errors.append(f"[{rel}] Termo bloqueado externo detectado: '{term}'.")

    return {
        "name": "Check 1 - Privacidade e Sanitizacao",
        "passed": len(errors) == 0,
        "files_scanned": scanned,
        "errors": errors,
    }


def check_skill_yaml() -> dict:
    """Check 2: Valida schema exato de 5 chaves nativas em todos os skills/*/skill.yaml."""
    errors: list[str] = []
    yaml_files = sorted((REPO_ROOT / "skills").glob("*/skill.yaml"))
    if not yaml_files:
        errors.append("Nenhum skill.yaml encontrado em skills/*/skill.yaml.")

    for yf in yaml_files:
        rel = yf.relative_to(REPO_ROOT).as_posix()
        raw = yf.read_text(encoding="utf-8")
        if yaml is not None:
            data = yaml.safe_load(raw)
        else:
            errors.append(f"[{rel}] PyYAML nao instalado para validar YAML estritamente.")
            continue

        if not isinstance(data, dict):
            errors.append(f"[{rel}] Conteudo YAML nao e um mapeamento.")
            continue

        keys = set(data.keys())
        if keys != EXPECTED_SKILL_KEYS:
            errors.append(
                f"[{rel}] Chaves invalidas: encontrado={sorted(keys)}, esperado={sorted(EXPECTED_SKILL_KEYS)}."
            )
        if not isinstance(data.get("include_in_prompt"), bool):
            errors.append(f"[{rel}] 'include_in_prompt' precisa ser booleano.")
        for str_key in ("name", "title", "description", "category"):
            val = data.get(str_key)
            if not isinstance(val, str) or not val.strip():
                errors.append(f"[{rel}] '{str_key}' precisa ser string nao vazia.")

    return {
        "name": "Check 2 - Schema skill.yaml (Meta Muse)",
        "passed": len(errors) == 0,
        "checked_files": len(yaml_files),
        "errors": errors,
    }


def check_spreadsheet() -> dict:
    """Check 3: Valida os 6 CSVs, ausencia de colisao em S2:T5 e paridade 100% com planilha-mestra.json."""
    errors: list[str] = []
    pm_dir = REPO_ROOT / "templates" / "planilha-mestra"
    json_path = pm_dir / "planilha-mestra.json"

    if not json_path.exists():
        errors.append("planilha-mestra.json nao encontrado.")
        return {
            "name": "Check 3 - Planilha Mestra (CSV + JSON)",
            "passed": False,
            "errors": errors,
        }

    pm_json = json.loads(json_path.read_text(encoding="utf-8"))

    for csv_name, expected_cols in EXPECTED_CSV_COLS.items():
        sheet_key = Path(csv_name).stem
        csv_path = pm_dir / csv_name
        if not csv_path.exists():
            errors.append(f"CSV ausente: {csv_name}")
            continue

        with csv_path.open("r", encoding="utf-8", newline="") as fh:
            rows = list(csv.reader(fh))

        if not rows:
            errors.append(f"{csv_name} esta vazio.")
            continue

        for r_idx, row in enumerate(rows, 1):
            if len(row) != expected_cols:
                errors.append(
                    f"{csv_name} linha {r_idx}: {len(row)} colunas (esperado {expected_cols})."
                )

        if csv_name == "Catalogo_e_Biblioteca.csv":
            # S2:T5 -> linhas 2..5 (1-indexed), colunas indices 18 e 19
            for r_idx, row in enumerate(rows, 1):
                if r_idx >= 6 and (row[18].strip() or row[19].strip()):
                    errors.append(
                        f"Catalogo_e_Biblioteca.csv linha {r_idx}: colisao nas colunas S/T fora de S2:T5."
                    )
            for r_idx in (2, 3, 4, 5):
                if r_idx <= len(rows):
                    row = rows[r_idx - 1]
                    if not row[18].strip() or not row[19].strip():
                        errors.append(
                            f"Catalogo_e_Biblioteca.csv S{r_idx}:T{r_idx} incompleto."
                        )

        json_rows = pm_json.get(sheet_key)
        if json_rows is None:
            errors.append(f"Aba '{sheet_key}' ausente em planilha-mestra.json.")
            continue

        if len(rows) != len(json_rows):
            errors.append(
                f"Paridade quebrada em '{sheet_key}': CSV tem {len(rows)} linhas, JSON tem {len(json_rows)}."
            )
            continue

        for r_idx, (c_row, j_row) in enumerate(zip(rows, json_rows), 1):
            j_norm = ["" if v is None else str(v) for v in j_row]
            if c_row != j_norm:
                errors.append(
                    f"Divergencia celula a celula em '{sheet_key}' linha {r_idx}."
                )
                break

    return {
        "name": "Check 3 - Planilha Mestra (CSV + JSON)",
        "passed": len(errors) == 0,
        "sheets_checked": len(EXPECTED_CSV_COLS),
        "errors": errors,
    }


def check_references() -> dict:
    """Check 4: Valida caminhos em crons/references e existencia dos arquivos essenciais."""
    errors: list[str] = []

    for rel in REQUIRED_FILES:
        if not (REPO_ROOT / rel).exists():
            errors.append(f"Arquivo essencial ausente: {rel}")

    targets = list((REPO_ROOT / "templates" / "crons").glob("*.md"))
    targets.extend((REPO_ROOT / "skills").glob("*/references/*.md"))

    for md_path in sorted(targets):
        rel = md_path.relative_to(REPO_ROOT).as_posix()
        txt = md_path.read_text(encoding="utf-8")
        if BROKEN_SKILL_REF_RE.search(txt):
            errors.append(f"[{rel}] Caminho relativo quebrado 'skills/...' detectado.")

    return {
        "name": "Check 4 - Referencias Pos-Instalacao",
        "passed": len(errors) == 0,
        "checked_docs": len(targets),
        "errors": errors,
    }


def check_links_page() -> dict:
    """Check 5: Valida templates/pagina-links/index.html."""
    errors: list[str] = []
    html_path = REPO_ROOT / "templates" / "pagina-links" / "index.html"
    if not html_path.exists():
        errors.append("templates/pagina-links/index.html nao encontrado.")
    else:
        html = html_path.read_text(encoding="utf-8")
        if "#publi" not in html.lower():
            errors.append("index.html nao contem '#publi'.")
        if STATIC_PRICE_RE.search(html):
            errors.append("index.html contem preco estatico (R$ + numero).")
        if BASE64_IMG_RE.search(html):
            errors.append("index.html contem imagem base64 embutida.")

    return {
        "name": "Check 5 - Pagina de Links (index.html)",
        "passed": len(errors) == 0,
        "errors": errors,
    }


def run_subproc(cmd: list[str], cwd: Path) -> subprocess.CompletedProcess[str]:
    """Executa subprocesso Python sem gerar __pycache__ (-B)."""
    return subprocess.run(
        [sys.executable, "-B", *cmd],
        cwd=str(cwd),
        capture_output=True,
        text=True,
    )


def check_code_and_tests() -> dict:
    """Check 6: py_compile em tempdir + testes reais em subprocesso de lint_roteiro e montar_reel --dry-run."""
    errors: list[str] = []
    scripts_dir = REPO_ROOT / "scripts"
    py_files = sorted(scripts_dir.glob("*.py"))

    with tempfile.TemporaryDirectory() as tmpdir:
        tmp = Path(tmpdir)

        # 6a. py_compile isolado no tempdir
        for pyf in py_files:
            try:
                py_compile.compile(str(pyf), cfile=str(tmp / f"{pyf.stem}.pyc"), doraise=True)
            except py_compile.PyCompileError as exc:
                errors.append(f"py_compile falhou em {pyf.name}: {exc}")

        # 6b. Testes de lint_roteiro.py
        res_pass = run_subproc(
            ["scripts/lint_roteiro.py", "--manifest", "scripts/manifesto-v1.example.json", "--json"],
            REPO_ROOT,
        )
        if res_pass.returncode != 0:
            errors.append(f"lint_roteiro.py falhou no manifesto exemplo (rc={res_pass.returncode}): {res_pass.stdout} {res_pass.stderr}")
        else:
            parsed = json.loads(res_pass.stdout)
            if parsed.get("status") != "PASS" or parsed.get("errors"):
                errors.append(f"lint_roteiro.py nao retornou PASS limpo: {parsed}")

        base_valid_text = (
            "Se a sua bancada da cozinha vive molhada perto da pia e falta espaco seco para apoiar louca, "
            "repara nessa troca pratica. Esse escorredor dobravel de aco inox abre em segundos sobre a cuba, "
            "escorre a agua direto dentro da pia sem molhar o granito e enrola compacto quando voce guarda na gaveta. "
            "Antes de pedir, so confere a largura interna da sua cuba: ele mede quarenta e cinco por trinta centimetros. "
            "Se cabe ai na sua cozinha, comenta ESCORREDOR que eu envio o link."
        )

        lint_veto_cases = [
            ("cliche", "Voce ja passou por isso na cozinha? " + base_valid_text),
            ("digito_solto", base_valid_text.replace("quarenta e cinco", "45")),
            ("preco", base_valid_text.replace("essa troca pratica", "essa troca por apenas cinquenta reais")),
            ("fingimento_posse", "Eu comprei e testei aqui na cozinha. " + base_valid_text),
            ("cta_duplo", base_valid_text.replace("comenta ESCORREDOR que eu envio o link.", "comenta ESCORREDOR e salva esse video agora.")),
            ("muito_curto", "Texto curto demais para rodar e sem estrutura suficiente, comenta ITEM que envio."),
            ("muito_longo", (base_valid_text + " ") * 2),
        ]

        for case_name, case_text in lint_veto_cases:
            res_veto = run_subproc(
                ["scripts/lint_roteiro.py", "--text", case_text, "--format", "produto_unico", "--json"],
                REPO_ROOT,
            )
            if res_veto.returncode != 1:
                errors.append(f"lint_roteiro.py deveria vetar '{case_name}' (rc=1), retornou rc={res_veto.returncode}.")

        # 6c. Testes de montar_reel.py --dry-run
        dry_pass = run_subproc(
            [
                "scripts/montar_reel.py",
                "--manifest",
                "scripts/manifesto-v1.example.json",
                "--outdir",
                str(tmp / "dry_pass"),
                "--dry-run",
                "--mock-voice-duration",
                "31.4",
            ],
            REPO_ROOT,
        )
        if dry_pass.returncode != 0:
            errors.append(f"montar_reel.py --dry-run falhou no exemplo (rc={dry_pass.returncode}): {dry_pass.stderr}")

        base_manifest = json.loads((scripts_dir / "manifesto-v1.example.json").read_text(encoding="utf-8"))
        # Criar copia com caminhos relativos absolutos/locais no tempdir para mutacoes
        qa_copy = tmp / "qa-checklist.json"
        qa_copy.write_text((scripts_dir / "qa-checklist-fisica.example.json").read_text(encoding="utf-8"), encoding="utf-8")

        def run_mutated_dry(case_label: str, mutator, voice_dur: float = 31.4) -> None:
            m = copy.deepcopy(base_manifest)
            m["qa_checklist_path"] = str(qa_copy)
            mutator(m)
            m_path = tmp / f"manifest_{case_label}.json"
            m_path.write_text(json.dumps(m, ensure_ascii=False, indent=2), encoding="utf-8")
            res = run_subproc(
                [
                    "scripts/montar_reel.py",
                    "--manifest",
                    str(m_path),
                    "--outdir",
                    str(tmp / f"out_{case_label}"),
                    "--dry-run",
                    "--mock-voice-duration",
                    str(voice_dur),
                ],
                REPO_ROOT,
            )
            if res.returncode != 1:
                errors.append(f"montar_reel.py --dry-run deveria vetar '{case_label}' (rc=1), retornou rc={res.returncode}.")

        run_mutated_dry(
            "nivel_acentuado_dynamic_captions",
            lambda m: m.update({"nivel_esteira": "Nível 1", "dynamic_captions": True}),
        )
        run_mutated_dry(
            "anti_truncamento",
            lambda m: None,
            voice_dur=33.0,
        )
        run_mutated_dry(
            "overlay_start_ge_end",
            lambda m: m["overlays"][0].update({"start": 25.0, "end": 24.0}),
        )
        run_mutated_dry(
            "overlay_end_gt_total",
            lambda m: m["overlays"][0].update({"start": 20.0, "end": 35.0}),
        )
        run_mutated_dry(
            "price_label",
            lambda m: m.update({"price_label": "R$ 99,90"}),
        )

        # 6d. Teste de fumaca do instalador guiado (instalar_muse.py)
        inst_ws = tmp / "muse_ws"
        inst_res = run_subproc(
            [
                "scripts/instalar_muse.py",
                "--slug",
                "smoke-zero",
                "--modo",
                "zero",
                "--workspace",
                str(inst_ws),
                "--nao-interativo",
                "--pular-venv",
                "--pular-validacao",
            ],
            REPO_ROOT,
        )
        if inst_res.returncode != 0:
            errors.append(f"instalar_muse.py falhou (rc={inst_res.returncode}): {inst_res.stdout} {inst_res.stderr}")
        else:
            for expected in (
                inst_ws / "goals" / "smoke-zero" / "GOAL.md",
                inst_ws / "goals" / "smoke-zero" / "PROMPT_PRONTO_MUSE.txt",
                inst_ws / "custom-skills" / "afiliado-core" / "SKILL.md",
                inst_ws / "custom-skills" / "verificacao-antes-de-declarar-pronto" / "SKILL.md",
            ):
                if not expected.exists():
                    errors.append(f"instalar_muse.py nao gerou arquivo esperado: {expected.name}")

    return {
        "name": "Check 6 - Compilacao e Testes Automatizados",
        "passed": len(errors) == 0,
        "py_files_compiled": len(py_files),
        "errors": errors,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Validador completo do repositorio AfiliadoOS.")
    parser.add_argument("--json", action="store_true", dest="as_json", help="Imprime relatorio completo em JSON.")
    parser.add_argument(
        "--extra-blocked-file",
        default=None,
        help="Arquivo externo opcional com termos sensiveis (1 por linha) para varredura extra.",
    )
    args = parser.parse_args()

    extra_file = Path(args.extra_blocked_file).resolve() if args.extra_blocked_file else None

    checks = [
        check_privacy(extra_file),
        check_skill_yaml(),
        check_spreadsheet(),
        check_references(),
        check_links_page(),
        check_code_and_tests(),
    ]

    all_passed = all(c["passed"] for c in checks)
    report = {
        "status": "PASS" if all_passed else "FAIL",
        "repo_root": str(REPO_ROOT),
        "checks": checks,
    }

    if args.as_json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        for chk in checks:
            tag = "PASS" if chk["passed"] else "FAIL"
            print(f"[{tag}] {chk['name']}")
            for err in chk["errors"]:
                print(f"       - {err}")
        print(f"\nResultado final: {report['status']}")

    sys.exit(0 if all_passed else 1)


if __name__ == "__main__":
    main()
