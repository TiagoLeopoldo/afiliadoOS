#!/usr/bin/env python3
"""Gerador de QA denso (1 frame a cada 0,5s) e checklist de fisica para clipes de IA.

Uso:
  python qa_denso.py --input clipes/ --outdir qa/
  python qa_denso.py --input clip1.mp4 --outdir qa/ --fps 2.0
  python qa_denso.py --extract-last-frame clip1.mp4 --out start_clip2.png
  python qa_denso.py --extract-last-frame clip1.mp4 --at 6.5 --out start_clip2.png
"""

import argparse
import json
import math
import shutil
import subprocess
import tempfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont


def find_font_path(custom_font: str | None = None) -> str | None:
    """Localiza fonte legivel em Linux, macOS ou Windows sem caminhos rigidos unicos."""
    if custom_font and Path(custom_font).exists():
        return custom_font
    candidates = [
        "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf",
        "/usr/share/fonts/truetype/noto/NotoSans-SemiBold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
        "C:/Windows/Fonts/arialbd.ttf",
        "C:/Windows/Fonts/segoeuib.ttf",
        "C:/Windows/Fonts/calibrib.ttf",
        "C:/Windows/Fonts/arial.ttf",
    ]
    for path in candidates:
        if Path(path).exists():
            return path
    return None


def load_font(font_path: str | None, size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    """Carrega fonte TrueType ou usa fallback padrao do Pillow preservando o tamanho quando suportado."""
    if font_path:
        try:
            return ImageFont.truetype(font_path, size)
        except OSError:
            pass
    try:
        return ImageFont.load_default(size=size)
    except TypeError:
        return ImageFont.load_default()


def check_bin(name: str) -> str:
    """Garante que o executavel (ffmpeg/ffprobe) existe no PATH."""
    resolved = shutil.which(name)
    if not resolved:
        raise SystemExit(f"Erro: '{name}' nao encontrado no PATH do sistema.")
    return resolved


def probe_duration(video_path: Path, ffprobe_bin: str) -> float:
    """Retorna a duracao exata do video em segundos via ffprobe."""
    cmd = [
        ffprobe_bin,
        "-v",
        "error",
        "-show_entries",
        "format=duration",
        "-of",
        "default=noprint_wrappers=1:nokey=1",
        str(video_path),
    ]
    out = subprocess.check_output(cmd, text=True).strip()
    return float(out)


def extract_dense_qa(
    video_path: Path,
    outdir: Path,
    fps: float = 2.0,
    cols: int = 4,
    rows: int = 4,
    font_path: str | None = None,
    grid_name: str | None = None,
) -> dict:
    """Extrai frames a cada 0,5s (fps=2), grava timestamps nos cantos e monta grade 4x4."""
    ffmpeg_bin = check_bin("ffmpeg")
    ffprobe_bin = check_bin("ffprobe")
    outdir.mkdir(parents=True, exist_ok=True)

    duration = probe_duration(video_path, ffprobe_bin)
    resolved_font = find_font_path(font_path)
    font = load_font(resolved_font, 26)

    stem = video_path.stem
    tile_w, tile_h = 270, 480

    with tempfile.TemporaryDirectory() as tmpdir:
        tmp = Path(tmpdir)
        pattern = str(tmp / "frame_%04d.png")
        cmd = [
            ffmpeg_bin,
            "-y",
            "-v",
            "error",
            "-i",
            str(video_path),
            "-vf",
            f"fps={fps},scale={tile_w}:{tile_h}:force_original_aspect_ratio=increase,crop={tile_w}:{tile_h}",
            pattern,
        ]
        subprocess.run(cmd, check=True)
        frame_files = sorted(tmp.glob("frame_*.png"))
        if not frame_files:
            raise SystemExit(f"Erro: nenhum frame extraido de {video_path}")

        per_page = cols * rows
        num_pages = math.ceil(len(frame_files) / per_page)
        generated_grids: list[str] = []

        for page in range(num_pages):
            batch = frame_files[page * per_page : (page + 1) * per_page]
            pad = 8
            canvas_w = cols * tile_w + (cols + 1) * pad
            canvas_h = rows * tile_h + (rows + 1) * pad
            sheet = Image.new("RGB", (canvas_w, canvas_h), (18, 18, 22))

            for idx, fp in enumerate(batch):
                global_idx = page * per_page + idx
                ts_sec = (global_idx + 1) / fps
                if ts_sec > duration:
                    ts_sec = duration

                tile = Image.open(fp).convert("RGBA")
                draw = ImageDraw.Draw(tile)
                label = f"{ts_sec:.2f}s"
                draw.text((15, 15), label, font=font, fill=(0, 0, 0, 210))
                draw.text((13, 13), label, font=font, fill=(255, 235, 120, 255))

                r_idx = idx // cols
                c_idx = idx % cols
                x0 = pad + c_idx * (tile_w + pad)
                y0 = pad + r_idx * (tile_h + pad)
                sheet.paste(tile.convert("RGB"), (x0, y0))

            if grid_name and page == 0 and num_pages == 1:
                out_grid = outdir / grid_name
            elif grid_name:
                base_grid = Path(grid_name)
                out_grid = outdir / f"{base_grid.stem}-p{page + 1}{base_grid.suffix}"
            elif num_pages == 1:
                out_grid = outdir / f"qa-{stem}-denso.jpg"
            else:
                out_grid = outdir / f"qa-{stem}-denso-p{page + 1}.jpg"

            sheet.save(out_grid, quality=92)
            generated_grids.append(str(out_grid))

    return {
        "arquivo": str(video_path),
        "duracao_s": round(duration, 3),
        "fps_extracao": fps,
        "total_frames_extraidos": len(frame_files),
        "grades_geradas": generated_grids,
    }


def update_checklist(checklist_path: Path, scan_results: list[dict]) -> dict:
    """Cria ou atualiza qa-checklist-fisica.json preservando auditorias ja preenchidas."""
    if checklist_path.exists():
        data = json.loads(checklist_path.read_text(encoding="utf-8"))
    else:
        data = {
            "versao_schema": "v1",
            "regra_qa": "Auditoria visual obrigatoria em grade densa a cada 0,5s (16 quadros por clipe de 8s).",
            "clipes": {},
        }

    clipes = data.setdefault("clipes", {})
    for res in scan_results:
        clip_name = Path(res["arquivo"]).name
        existing = clipes.get(clip_name, {})
        clipes[clip_name] = {
            "arquivo": res["arquivo"],
            "duracao_s": res["duracao_s"],
            "total_frames_extraidos": res["total_frames_extraidos"],
            "grades_geradas": res["grades_geradas"],
            "produto_identico_ao_anuncio": existing.get("produto_identico_ao_anuncio", None),
            "subpeca_estavel": existing.get("subpeca_estavel", None),
            "sem_interpenetracao_mao": existing.get("sem_interpenetracao_mao", None),
            "escala_e_material_fieis": existing.get("escala_e_material_fieis", None),
            "ancora_continuidade_ok": existing.get("ancora_continuidade_ok", existing.get("ancora_relogio_ok", None)),
            "aprovado_para_corte": existing.get("aprovado_para_corte", False),
            "janelas_limpas": existing.get("janelas_limpas", []),
            "observacoes": existing.get("observacoes", "Preencher apos inspecao visual da grade 4x4 contra o anuncio oficial."),
        }

    checklist_path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return data


def extract_last_frame(
    video_path: Path,
    out_path: Path,
    at_sec: float | None = None,
) -> dict:
    """Extrai um unico frame PNG em alta qualidade para continuidade Start Frame do proximo clipe."""
    ffmpeg_bin = check_bin("ffmpeg")
    ffprobe_bin = check_bin("ffprobe")
    if not video_path.exists():
        raise SystemExit(f"Erro: video nao encontrado: {video_path}")

    duration = probe_duration(video_path, ffprobe_bin)
    ts = float(at_sec) if at_sec is not None else max(0.0, duration - 0.15)
    if ts < 0.0 or ts > duration + 1e-6:
        raise SystemExit(
            f"Erro: timestamp --at ({ts:.2f}s) fora da duracao do video ({duration:.2f}s)."
        )
    if ts > duration:
        ts = max(0.0, duration - 0.05)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        ffmpeg_bin,
        "-y",
        "-v",
        "error",
        "-ss",
        f"{ts:.3f}",
        "-i",
        str(video_path),
        "-frames:v",
        "1",
        str(out_path),
    ]
    subprocess.run(cmd, check=True)
    if not out_path.exists() or out_path.stat().st_size == 0:
        raise SystemExit(f"Erro: falha ao extrair frame PNG em {out_path}")

    return {
        "source": str(video_path),
        "duration_s": round(duration, 3),
        "timestamp_s": round(ts, 3),
        "output": str(out_path),
    }


def collect_inputs(target: Path) -> list[Path]:
    """Coleta arquivo unico .mp4 ou todos os .mp4 em um diretorio."""
    if target.is_file():
        return [target]
    if target.is_dir():
        files = sorted(target.glob("*.mp4"))
        if not files:
            raise SystemExit(f"Nenhum arquivo .mp4 encontrado em {target}")
        return files
    raise SystemExit(f"Entrada nao encontrada: {target}")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Extrai frames a cada 0,5s com timestamp, gera qa-checklist-fisica.json ou extrai last frame PNG."
    )
    parser.add_argument("--input", default=None, help="Caminho de um arquivo .mp4 ou pasta com clipes.")
    parser.add_argument("--outdir", default=None, help="Pasta de saida para grades e qa-checklist-fisica.json.")
    parser.add_argument("--fps", type=float, default=2.0, help="Frames por segundo para extracao (padrao: 2.0 = 0,5s).")
    parser.add_argument("--font", default=None, help="Caminho opcional de fonte TrueType (.ttf).")
    parser.add_argument(
        "--extract-last-frame",
        default=None,
        help="Extrai um unico frame PNG de alta qualidade para Start Frame do proximo clipe.",
    )
    parser.add_argument(
        "--at",
        type=float,
        default=None,
        help="Timestamp opcional (segundos) na janela limpa para --extract-last-frame.",
    )
    parser.add_argument(
        "--out",
        default=None,
        help="Caminho PNG de destino quando --extract-last-frame for usado.",
    )
    args = parser.parse_args()

    if args.extract_last_frame:
        if not args.out:
            raise SystemExit("Erro: --out <caminho.png> e obrigatorio junto com --extract-last-frame.")
        res = extract_last_frame(
            Path(args.extract_last_frame).resolve(),
            Path(args.out).resolve(),
            at_sec=args.at,
        )
        print(json.dumps(res, ensure_ascii=False, indent=2))
        return

    if not args.input or not args.outdir:
        raise SystemExit("Erro: informe --input e --outdir (ou use --extract-last-frame e --out).")

    input_path = Path(args.input).resolve()
    outdir = Path(args.outdir).resolve()
    videos = collect_inputs(input_path)

    results = [extract_dense_qa(v, outdir, fps=args.fps, font_path=args.font) for v in videos]
    checklist_path = outdir / "qa-checklist-fisica.json"
    update_checklist(checklist_path, results)
    print(json.dumps({"checklist": str(checklist_path), "clipes_processados": len(results)}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
