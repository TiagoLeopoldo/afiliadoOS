#!/usr/bin/env python3
"""Instalador guiado e idempotente do AfiliadoOS para a VM Linux do Meta Muse.

Uso interativo (recomendado):
  python3 scripts/instalar_muse.py

Uso nao-interativo:
  python3 scripts/instalar_muse.py --slug afiliado-novo --modo zero --nao-interativo
  python3 scripts/instalar_muse.py --slug meu-projeto --modo existente --nao-interativo
"""

import argparse
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent

PROJECT_DIRS = ("config", "scripts", "tools", "templates")
AFILIADO_SKILLS = (
    "afiliado-core",
    "afiliado-00-onboarding-guiado",
    "afiliado-01-comercial-dossie",
    "afiliado-02-roteiro-escala",
    "afiliado-03-producao-audiovisual",
    "afiliado-04-distribuicao-conversao",
    "afiliado-05-dados-portoes",
    "afiliado-06-evolucao-automacao",
)


def sanitize_slug(raw: str) -> str:
    """Converte entrada livre em slug seguro de pasta."""
    cleaned = re.sub(r"[^a-zA-Z0-9_-]+", "-", raw.strip().lower()).strip("-_")
    return cleaned or "afiliado-novo"


def ask_inputs(args: argparse.Namespace) -> tuple[str, str]:
    """Coleta slug e modo de entrada de forma simples."""
    if args.nao_interativo:
        slug = sanitize_slug(args.slug or "afiliado-novo")
        modo = args.modo or "zero"
        return slug, modo

    print("\n=== Instalador AfiliadoOS para Meta Muse ===\n")
    print("Escolha o seu momento atual:")
    print("  1) Comecar um projeto de afiliados DO ZERO (recomendado se ainda nao tem perfil/nicho)")
    print("  2) Ja tenho um projeto/perfil em andamento (Diagnostico + Acoplamento)\n")

    modo = args.modo
    if not modo:
        while True:
            resp = input("Digite 1 ou 2 [1]: ").strip() or "1"
            if resp in {"1", "zero"}:
                modo = "zero"
                break
            if resp in {"2", "existente"}:
                modo = "existente"
                break
            print("Opcao invalida. Digite 1 ou 2.")

    default_slug = args.slug or ("afiliado-novo" if modo == "zero" else "meu-projeto-afiliados")
    raw_slug = input(f"Nome curto da pasta do projeto na VM [{default_slug}]: ").strip() or default_slug
    return sanitize_slug(raw_slug), modo


def copy_project_files(goal_dir: Path, slug: str, modo: str) -> None:
    """Copia GOAL.md e pastas do projeto para ~/workspace/goals/<slug>/ sem sobrescrever config ativa."""
    goal_dir.mkdir(parents=True, exist_ok=True)

    for folder in PROJECT_DIRS:
        src = REPO_ROOT / folder
        dst = goal_dir / folder
        if src.exists():
            shutil.copytree(src, dst, dirs_exist_ok=True)

    goal_md = goal_dir / "GOAL.md"
    if not goal_md.exists():
        template_txt = (REPO_ROOT / "GOAL.template.md").read_text(encoding="utf-8")
        goal_txt = template_txt.replace("{{SLUG_PROJETO}}", slug)
        if modo == "zero":
            goal_txt = (
                goal_txt.replace("{{NOME_PROJETO}}", "A definir na Fase 0")
                .replace("@{{HANDLE}}", "A definir na Fase 0")
                .replace("{{NICHO}}", "A definir na Fase 0")
            )
        goal_md.write_text(goal_txt, encoding="utf-8")
        print(f"[OK] Criado GOAL.md em {goal_md}")
    else:
        print(f"[OK] GOAL.md ja existe em {goal_md} (preservado)")


def install_skills(skills_root: Path) -> None:
    """Registra as skills afiliado-* em ~/workspace/custom-skills/ sem duplicar verificacao nativa."""
    skills_root.mkdir(parents=True, exist_ok=True)

    for sk in AFILIADO_SKILLS:
        src = REPO_ROOT / "skills" / sk
        dst = skills_root / sk
        shutil.copytree(src, dst, dirs_exist_ok=True)
    print(f"[OK] {len(AFILIADO_SKILLS)} skills afiliado-* registradas em {skills_root}")

    native_verify = skills_root / "verificacao_antes_de_declarar_pronto"
    custom_verify = skills_root / "verificacao-antes-de-declarar-pronto"
    if native_verify.exists():
        print("[OK] Skill nativa 'verificacao_antes_de_declarar_pronto' ja existe na VM (nao duplicada).")
    else:
        shutil.copytree(REPO_ROOT / "skills" / "verificacao-antes-de-declarar-pronto", custom_verify, dirs_exist_ok=True)
        print(f"[OK] Skill de verificacao instalada em {custom_verify}")


def setup_python_env(goal_dir: Path, skip_venv: bool) -> str:
    """Prepara .venv e instala requirements.txt; retorna caminho do executavel Python."""
    req_file = goal_dir / "scripts" / "requirements.txt"
    if skip_venv:
        return sys.executable

    venv_dir = goal_dir / ".venv"
    venv_python = venv_dir / ("Scripts/python.exe" if os.name == "nt" else "bin/python")

    try:
        if not venv_python.exists():
            print(f"[..] Criando ambiente virtual em {venv_dir}...")
            subprocess.run([sys.executable, "-m", "venv", str(venv_dir)], check=True)
        print("[..] Instalando dependencias (Pillow, openpyxl, edge-tts, PyYAML)...")
        subprocess.run(
            [str(venv_python), "-m", "pip", "install", "-q", "-r", str(req_file), "pyyaml"],
            check=True,
        )
        print("[OK] Ambiente virtual .venv pronto.")
        return str(venv_python)
    except subprocess.SubprocessError:
        print("[AVISO] Falha ao criar .venv; tentando pip install --user...")
        try:
            subprocess.run(
                [sys.executable, "-m", "pip", "install", "--user", "-q", "-r", str(req_file), "pyyaml"],
                check=True,
            )
            print("[OK] Dependencias instaladas com --user.")
        except subprocess.SubprocessError:
            print("[AVISO] Nao foi possivel instalar pacotes via pip automaticamente. Rode manualmente:")
            print(f"        pip install --user -r {req_file} pyyaml")
        return sys.executable


def check_media_bins() -> None:
    """Verifica disponibilidade de ffmpeg e ffprobe no PATH."""
    missing = [b for b in ("ffmpeg", "ffprobe") if not shutil.which(b)]
    if missing:
        print(f"[AVISO] Binarios ausentes no PATH: {', '.join(missing)}. Instale ffmpeg antes de montar videos.")
    else:
        print("[OK] ffmpeg e ffprobe encontrados no PATH.")


def build_ready_prompt(slug: str, modo: str) -> str:
    """Gera o prompt inicial ja preenchido para colar no Meta Muse."""
    opt_a = "X" if modo == "zero" else " "
    opt_b = "X" if modo == "existente" else " "
    return (
        f"Pasta do projeto na VM: ~/workspace/goals/{slug}/\n\n"
        "Você vai atuar como meu copiloto no sistema AfiliadoOS usando as skills afiliado-* e a skill de verificação "
        "(verificacao_antes_de_declarar_pronto nativa da VM, ou verificacao-antes-de-declarar-pronto se a nativa não existir).\n"
        "Resolva `GOAL.md`, `config/`, `scripts/`, `tools/` e `templates/` explicitamente a partir da `Pasta do projeto na VM` "
        "informada acima, mesmo que a conversa inicie em `~` ou `~/workspace/`.\n\n"
        "Execute a inicialização oficial (ler `GOAL.md`, `tools/REGISTRY.md`, `config/`, validar a VM com `python scripts/validar_repo.py` "
        "e seguir a Etapa 0.0 de `afiliado-00-onboarding-guiado`) sem publicar nada e sem gastar créditos antes da minha aprovação expressa.\n\n"
        "SELEÇÃO DO MODO DE ENTRADA:\n"
        f"[{opt_a}] OPÇÃO A - Quero começar um projeto de afiliados do zero.\n"
        f"[{opt_b}] OPÇÃO B - Já tenho um projeto/perfil em andamento e quero diagnóstico somente leitura + acoplamento.\n"
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Instalador guiado do AfiliadoOS para Meta Muse.")
    parser.add_argument("--slug", default=None, help="Slug da pasta do projeto em ~/workspace/goals/<slug>/")
    parser.add_argument("--modo", choices=["zero", "existente"], default=None, help="Modo de entrada: zero ou existente.")
    parser.add_argument("--workspace", default=None, help="Caminho base do workspace do Muse (padrao: ~/workspace).")
    parser.add_argument("--nao-interativo", action="store_true", help="Executa sem perguntas interativas.")
    parser.add_argument("--pular-venv", action="store_true", help="Nao cria .venv nem executa pip.")
    parser.add_argument("--pular-validacao", action="store_true", help="Pula re-execucao de validar_repo.py ao final.")
    parser.add_argument("--testar-demo", action="store_true", help="Roda render sintetico --demo-offline ao final.")
    args = parser.parse_args()

    slug, modo = ask_inputs(args)
    ws_root = Path(args.workspace).expanduser() if args.workspace else (Path.home() / "workspace")
    goal_dir = ws_root / "goals" / slug
    skills_root = ws_root / "custom-skills"

    print(f"\n[..] Instalando Goal em: {goal_dir}")
    print(f"[..] Registrando skills em: {skills_root}")

    copy_project_files(goal_dir, slug, modo)
    install_skills(skills_root)
    py_bin = setup_python_env(goal_dir, skip_venv=args.pular_venv)
    check_media_bins()

    if not args.pular_validacao:
        print("[..] Validando integridade da instalacao...")
        val_res = subprocess.run([py_bin, "-B", str(goal_dir / "scripts" / "validar_repo.py")], cwd=str(goal_dir))
        if val_res.returncode != 0:
            print("[AVISO] validar_repo.py reportou alertas/erros acima. Confira as dependencias antes de produzir.")

    if args.testar_demo:
        print("[..] Executando teste ponta a ponta --demo-offline...")
        subprocess.run(
            [py_bin, "-B", str(goal_dir / "scripts" / "montar_reel.py"), "--demo", "--demo-offline", "--outdir", str(goal_dir / "tmp" / "demo")],
            cwd=str(goal_dir),
            check=False,
        )

    prompt_text = build_ready_prompt(slug, modo)
    prompt_out = goal_dir / "PROMPT_PRONTO_MUSE.txt"
    prompt_out.write_text(prompt_text, encoding="utf-8")

    print("\n" + "=" * 64)
    print("INSTALACAO CONCLUIDA! Cole o texto abaixo no chat do Meta Muse:")
    print(f"(Tambem salvo em: {prompt_out})")
    print("=" * 64)
    print(prompt_text)
    print("=" * 64)


if __name__ == "__main__":
    main()
