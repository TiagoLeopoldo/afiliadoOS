#!/usr/bin/env python3
"""Montador deterministico oficial do Bloco 6 (AfiliadoOS).

Executa travas rigidas pre-render (aprovacao de roteiro, QA fisico em 0,5s,
compliance sem preco, termos proibidos configuraveis, PPM 165-180, duracao
por formato e cortes secos de 1-3s em janelas limpas), monta o video vertical
1080x1920 30fps via FFmpeg com textos limpos fora da IA (branco com sombra
suave, sem pilula e sem contorno grosso), aplica ducking automatico na musica
quando presente e gera capa, QA denso final e relatorio JSON.
"""

import argparse
import copy
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unicodedata
from pathlib import Path
from PIL import Image, ImageDraw

SCRIPTS_DIR = Path(__file__).resolve().parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from lint_roteiro import analyze_script
from qa_denso import extract_dense_qa, find_font_path, load_font, update_checklist

TARGET_W = 1080
TARGET_H = 1920
TARGET_FPS = 30
PRICE_REGEX = re.compile(r"R\$\s*\d", re.IGNORECASE)


def check_bin(name: str) -> str:
    """Garante disponibilidade do executavel no PATH."""
    resolved = shutil.which(name)
    if not resolved:
        raise SystemExit(f"Erro: '{name}' nao encontrado no PATH do sistema.")
    return resolved


def probe_media(media_path: Path, ffprobe_bin: str) -> dict:
    """Inspeciona arquivo de audio ou video via ffprobe."""
    cmd = [
        ffprobe_bin,
        "-v",
        "error",
        "-show_entries",
        "format=duration,size,bit_rate:stream=codec_type,codec_name,width,height,r_frame_rate,sample_rate,channels",
        "-of",
        "json",
        str(media_path),
    ]
    return json.loads(subprocess.check_output(cmd, text=True))


def count_words(text: str) -> int:
    """Conta palavras faladas na narracao para calculo de PPM."""
    return len(re.findall(r"\S+", text.strip()))


def normalize_nivel(value: str) -> str:
    """Remove acentos e normaliza o texto de nivel_esteira para comparacao segura."""
    nfkd = unicodedata.normalize("NFKD", str(value))
    ascii_str = "".join(ch for ch in nfkd if not unicodedata.combining(ch))
    return re.sub(r"\s+", " ", ascii_str).lower().strip()


def compile_forbidden_patterns(terms: list[str]) -> list[tuple[str, re.Pattern[str]]]:
    """Compila termos proibidos definidos no manifesto (configurados na voz da marca)."""
    patterns: list[tuple[str, re.Pattern[str]]] = []
    for term in terms:
        clean = str(term).strip()
        if clean:
            patterns.append((clean, re.compile(rf"\b{re.escape(clean)}\b", re.IGNORECASE)))
    return patterns


def validate_manifest(
    manifest: dict,
    base_dir: Path,
    allow_ppm_margin: bool = False,
    mock_voice_duration_s: float | None = None,
) -> dict:
    """Aplica todas as travas obrigatorias antes de renderizar."""
    errors: list[str] = []
    warnings: list[str] = []

    # 1. Travas de aprovacao humana e QA fisico
    if manifest.get("approved_roteiro") is not True:
        errors.append("Veto: 'approved_roteiro' precisa ser true antes de renderizar.")
    if manifest.get("qa_fisica_aprovado") is not True:
        errors.append("Veto: 'qa_fisica_aprovado' precisa ser true antes de renderizar.")
    if normalize_nivel(manifest.get("nivel_esteira", "Nivel 1")) == "nivel 1" and manifest.get("dynamic_captions") is True:
        errors.append("Veto: legenda dinamica bloqueada no Nivel 1.")

    # 2. Travas de compliance, proibicao de preco e termos bloqueados da marca
    if manifest.get("price_label"):
        errors.append("Veto: campo 'price_label' detectado. Preco na tela e estritamente proibido.")

    compliance = manifest.get("compliance", {})
    if not compliance.get("publi"):
        errors.append("Veto: '#publi' obrigatorio em 'compliance.publi'.")
    if not compliance.get("simulacao"):
        errors.append("Veto: aviso 'Simulação' obrigatorio em 'compliance.simulacao'.")
    if compliance.get("is_ai_generated") is not True:
        errors.append("Veto: 'compliance.is_ai_generated' deve ser true para ativar rotulo nativo de IA.")

    forbidden_patterns = compile_forbidden_patterns(manifest.get("forbidden_terms", []))

    texts_to_scan = [
        manifest.get("title", ""),
        manifest.get("cta", ""),
        manifest.get("watermark", ""),
        manifest.get("narration_text", ""),
        compliance.get("publi", ""),
        compliance.get("simulacao", ""),
    ]
    for ov in manifest.get("overlays", []):
        texts_to_scan.append(ov.get("text", ""))

    for txt in texts_to_scan:
        if txt and PRICE_REGEX.search(txt):
            errors.append(f"Veto: preco detectado no texto '{txt}'. Preco fica fora do video.")
        if txt:
            for term, pat in forbidden_patterns:
                if pat.search(txt):
                    errors.append(f"Veto: termo proibido '{term}' detectado no texto '{txt}'.")

    # 3. Validacao de voz, linter narrativo (Bloco 4) e PPM (165 a 180 PPM)
    narration_text = manifest.get("narration_text", "").strip()
    fmt = manifest.get("format", "produto_unico")
    lint_result = analyze_script(
        text=narration_text,
        fmt=fmt,
        forbidden_terms=[str(t) for t in manifest.get("forbidden_terms", [])],
        cta_field=manifest.get("cta", ""),
    )
    if lint_result["status"] != "PASS":
        for l_err in lint_result["errors"]:
            errors.append(f"Veto roteiro (lint): {l_err}")
    for l_warn in lint_result["warnings"]:
        warnings.append(f"Aviso roteiro (lint): {l_warn}")
    word_count = count_words(narration_text)

    voice_rel = manifest.get("voice_file")
    if not voice_rel:
        errors.append("Veto: 'voice_file' obrigatorio (arquitetura audio-primeiro).")
        voice_dur = 0.0
    else:
        voice_path = (base_dir / voice_rel).resolve()
        if mock_voice_duration_s is not None:
            voice_dur = float(mock_voice_duration_s)
        elif voice_path.exists():
            ffprobe_bin = check_bin("ffprobe")
            probe = probe_media(voice_path, ffprobe_bin)
            voice_dur = float(probe["format"]["duration"])
        else:
            errors.append(f"Veto: arquivo de voz nao encontrado: {voice_path}")
            voice_dur = 0.0

    ppm = (word_count / (voice_dur / 60.0)) if voice_dur > 0 else 0.0
    min_ppm, max_ppm = (155.0, 190.0) if allow_ppm_margin else (165.0, 180.0)
    if voice_dur > 0 and not (min_ppm <= ppm <= max_ppm):
        errors.append(
            f"Veto: velocidade da narracao em {ppm:.1f} PPM fora da faixa oficial ({min_ppm:.0f}-{max_ppm:.0f} PPM)."
        )
    elif allow_ppm_margin and not (165.0 <= ppm <= 180.0):
        warnings.append(f"Aviso: PPM ({ppm:.1f}) aceito apenas por --allow-ppm-margin.")

    # 4. Validacao de formato e duracao dos cortes
    fmt = manifest.get("format", "produto_unico")
    cuts = manifest.get("cuts", [])
    if not cuts:
        errors.append("Veto: lista 'cuts' vazia.")

    total_cuts_dur = 0.0
    for idx, cut in enumerate(cuts, 1):
        c_in = float(cut["in_sec"])
        c_out = float(cut["out_sec"])
        seg_dur = c_out - c_in
        if seg_dur < 1.0 or seg_dur > 3.0:
            errors.append(
                f"Veto: corte #{idx} ({cut.get('clip')}) tem {seg_dur:.2f}s; cortes secos devem ficar entre 1.0s e 3.0s."
            )
        total_cuts_dur += seg_dur

    if fmt == "produto_unico":
        if not (25.0 <= total_cuts_dur <= 40.0):
            errors.append(
                f"Veto: duracao total de produto_unico ({total_cuts_dur:.2f}s) fora do intervalo permitido (25-35s, teto 40s)."
            )
        elif total_cuts_dur > 35.0:
            warnings.append(f"Aviso: duracao ({total_cuts_dur:.2f}s) acima do alvo 25-35s, dentro do teto de 40s.")
    elif fmt == "lista_3":
        if not (35.0 <= total_cuts_dur <= 50.0):
            errors.append(
                f"Veto: duracao total de lista_3 ({total_cuts_dur:.2f}s) fora do padrao oficial (35-50s)."
            )
    else:
        errors.append(f"Veto: formato desconhecido '{fmt}'. Use 'produto_unico' ou 'lista_3'.")

    # 4b. Trava anti-truncamento de narracao e validacao de overlays
    if voice_dur > 0:
        if total_cuts_dur < voice_dur - 0.3:
            errors.append(
                f"Veto: soma dos cortes ({total_cuts_dur:.2f}s) menor que a duracao da narracao ({voice_dur:.2f}s); cortaria o final da fala/CTA."
            )
        elif total_cuts_dur > voice_dur + 3.0:
            warnings.append(
                f"Aviso: soma dos cortes ({total_cuts_dur:.2f}s) excede a duracao da narracao ({voice_dur:.2f}s) em mais de 3,0s; conferir ritmo final."
            )

    for idx, ov in enumerate(manifest.get("overlays", []), 1):
        try:
            ov_start = float(ov["start"])
            ov_end = float(ov["end"])
        except (KeyError, TypeError, ValueError):
            errors.append(f"Veto: overlay #{idx} com campos 'start'/'end' ausentes ou invalidos.")
            continue
        if not (0.0 <= ov_start < ov_end <= total_cuts_dur + 1e-6):
            errors.append(
                f"Veto: overlay #{idx} ('{ov.get('text', '')}') possui intervalo [{ov_start:.2f}s, {ov_end:.2f}s] invalido para duracao total de {total_cuts_dur:.2f}s."
            )

    # 5. Validacao contra qa-checklist-fisica.json
    qa_rel = manifest.get("qa_checklist_path")
    if not qa_rel:
        errors.append("Veto: 'qa_checklist_path' obrigatorio para validar janelas limpas dos clipes.")
    else:
        qa_path = (base_dir / qa_rel).resolve()
        if not qa_path.exists():
            errors.append(f"Veto: checklist fisico nao encontrado em {qa_path}")
        else:
            qa_data = json.loads(qa_path.read_text(encoding="utf-8"))
            clipes_qa = qa_data.get("clipes", {})
            for idx, cut in enumerate(cuts, 1):
                raw_clip = str(cut["clip"])
                norm_clip = Path(raw_clip).as_posix()
                clip_name = Path(raw_clip).name
                entry = clipes_qa.get(raw_clip) or clipes_qa.get(norm_clip)
                if not entry:
                    entry = clipes_qa.get(clip_name)
                    if entry:
                        same_base = [k for k in clipes_qa if Path(k).name == clip_name]
                        if len(same_base) > 1:
                            warnings.append(
                                f"Aviso: multiplas entradas no checklist para '{clip_name}' ({same_base}); usando '{clip_name}' por fallback."
                            )
                if not entry:
                    errors.append(f"Veto: clipe '{raw_clip}' do corte #{idx} nao consta em qa-checklist-fisica.json.")
                    continue
                for flag in (
                    "produto_identico_ao_anuncio",
                    "subpeca_estavel",
                    "sem_interpenetracao_mao",
                    "escala_e_material_fieis",
                ):
                    if entry.get(flag) is not True:
                        errors.append(f"Veto fisico no clipe '{clip_name}': campo '{flag}' nao esta true.")
                anchor_ok = entry.get("ancora_continuidade_ok")
                if anchor_ok is None:
                    anchor_ok = entry.get("ancora_relogio_ok")
                if anchor_ok is not True:
                    errors.append(
                        f"Veto fisico no clipe '{clip_name}': campo 'ancora_continuidade_ok' nao esta true."
                    )
                if entry.get("aprovado_para_corte") is not True:
                    errors.append(f"Veto fisico no clipe '{clip_name}': 'aprovado_para_corte' nao esta true.")
                windows = entry.get("janelas_limpas", [])
                c_in = float(cut["in_sec"])
                c_out = float(cut["out_sec"])
                inside = any(float(w[0]) - 1e-6 <= c_in and c_out <= float(w[1]) + 1e-6 for w in windows)
                if not inside:
                    errors.append(
                        f"Veto: corte #{idx} [{c_in:.2f}s, {c_out:.2f}s] de '{clip_name}' fora das janelas_limpas {windows}."
                    )

    if errors:
        raise SystemExit("\n".join(errors))

    return {
        "word_count": word_count,
        "voice_duration_s": round(voice_dur, 3),
        "ppm": round(ppm, 2),
        "total_cuts_duration_s": round(total_cuts_dur, 3),
        "warnings": warnings,
    }


def render_clean_text_png(
    out_path: Path,
    text: str,
    font_size: int,
    font_path: str | None,
    max_width: int = 900,
    opacity: int = 255,
    align: str = "center",
) -> tuple[int, int]:
    """Renderiza tipografia branca simples com sombra suave apenas (zero pilula e zero contorno grosso)."""
    font = load_font(font_path, font_size)
    tmp_img = Image.new("RGBA", (10, 10), (0, 0, 0, 0))
    tmp_draw = ImageDraw.Draw(tmp_img)

    words = text.split()
    lines: list[str] = []
    cur: list[str] = []
    for w in words:
        test = " ".join(cur + [w])
        if tmp_draw.textlength(test, font=font) > max_width and cur:
            lines.append(" ".join(cur))
            cur = [w]
        else:
            cur.append(w)
    if cur:
        lines.append(" ".join(cur))

    line_h = int(font_size * 1.24)
    widths = [tmp_draw.textlength(ln, font=font) for ln in lines] or [10]
    pad = 14
    bw = int(max(widths)) + pad * 2
    bh = line_h * len(lines) + pad * 2

    img = Image.new("RGBA", (bw, bh), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    y = pad
    for ln, lw in zip(lines, widths):
        if align == "left":
            x = pad
        elif align == "right":
            x = bw - pad - lw
        else:
            x = (bw - lw) / 2
        draw.text((x + 2, y + 3), ln, font=font, fill=(0, 0, 0, int(opacity * 0.65)))
        draw.text((x, y), ln, font=font, fill=(255, 255, 255, opacity))
        y += line_h

    img.save(out_path)
    return bw, bh


def build_overlays(manifest: dict, ov_dir: Path, total_dur: float, font_path: str | None) -> list[tuple[Path, str, str, float, float]]:
    """Prepara todos os overlays limpos respeitando zonas seguras do Instagram."""
    ov_dir.mkdir(parents=True, exist_ok=True)
    items: list[tuple[Path, str, str, float, float]] = []
    comp = manifest["compliance"]

    # Cantos superiores: #publi e Simulacao
    pub_p = ov_dir / "ov_publi.png"
    render_clean_text_png(pub_p, comp["publi"], font_size=34, font_path=font_path, align="left")
    items.append((pub_p, "54", "110", 0.0, total_dur))

    sim_p = ov_dir / "ov_simulacao.png"
    sw, _ = render_clean_text_png(sim_p, comp["simulacao"], font_size=34, font_path=font_path, align="right")
    items.append((sim_p, f"W-{sw}-54", "110", 0.0, total_dur))

    # Marca d'agua discreta
    wm = manifest.get("watermark", "@seu_perfil")
    wm_p = ov_dir / "ov_watermark.png"
    render_clean_text_png(wm_p, wm, font_size=30, font_path=font_path, opacity=175, align="left")
    items.append((wm_p, "54", "1580", 0.0, total_dur))

    # Titulo digitado na abertura (terco superior)
    if manifest.get("title"):
        t_dur = float(manifest.get("title_duration_s", 3.5))
        t_p = ov_dir / "ov_title.png"
        tw, _ = render_clean_text_png(t_p, manifest["title"], font_size=68, font_path=font_path, max_width=860)
        items.append((t_p, f"(W-{tw})/2", "290", 0.0, min(t_dur, total_dur)))

    # Textos pontuais (ex: medida, limite)
    for idx, ov in enumerate(manifest.get("overlays", []), 1):
        op = ov_dir / f"ov_custom_{idx}.png"
        pos = ov.get("position", "upper_mid")
        y_expr = "460" if pos == "upper_mid" else "1310" if pos == "lower_mid" else "320"
        ow, _ = render_clean_text_png(op, ov["text"], font_size=int(ov.get("font_size", 56)), font_path=font_path, max_width=840)
        items.append((op, f"(W-{ow})/2", y_expr, float(ov["start"]), float(ov["end"])))

    # CTA no terco inferior acima da interface do Instagram
    if manifest.get("cta"):
        cta_start = float(manifest.get("cta_start_s", max(0.0, total_dur - 4.5)))
        cta_p = ov_dir / "ov_cta.png"
        cw, _ = render_clean_text_png(cta_p, manifest["cta"], font_size=64, font_path=font_path, max_width=860)
        items.append((cta_p, f"(W-{cw})/2", "1420", cta_start, total_dur))

    return items


def assemble_video(manifest: dict, base_dir: Path, outdir: Path, preflight: dict, font_path: str | None) -> dict:
    """Executa montagem deterministica completa via FFmpeg e roda QA pos-render."""
    ffmpeg_bin = check_bin("ffmpeg")
    ffprobe_bin = check_bin("ffprobe")
    outdir.mkdir(parents=True, exist_ok=True)

    slug = manifest["slug"]
    out_mp4 = outdir / f"{slug}.mp4"
    total_dur = preflight["total_cuts_duration_s"]
    cuts = manifest["cuts"]

    with tempfile.TemporaryDirectory() as tmpdir:
        tmp = Path(tmpdir)
        overlay_items = build_overlays(manifest, tmp / "overlays", total_dur, font_path)

        inputs: list[str] = []
        filters: list[str] = []

        for i, cut in enumerate(cuts):
            clip_path = (base_dir / cut["clip"]).resolve()
            if not clip_path.exists():
                raise SystemExit(f"Erro: clipe nao encontrado: {clip_path}")
            inputs += ["-i", str(clip_path)]
            c_in = float(cut["in_sec"])
            c_out = float(cut["out_sec"])
            filters.append(
                f"[{i}:v]trim=start={c_in:.3f}:end={c_out:.3f},setpts=PTS-STARTPTS,"
                f"scale={TARGET_W}:{TARGET_H}:force_original_aspect_ratio=increase:flags=lanczos,"
                f"crop={TARGET_W}:{TARGET_H},setsar=1,fps={TARGET_FPS},format=yuv420p[v{i}]"
            )

        concat_in = "".join(f"[v{i}]" for i in range(len(cuts)))
        filters.append(f"{concat_in}concat=n={len(cuts)}:v=1:a=0[base]")

        voice_idx = len(cuts)
        voice_path = (base_dir / manifest["voice_file"]).resolve()
        inputs += ["-i", str(voice_path)]

        music_rel = manifest.get("music_file")
        next_input_idx = voice_idx + 1
        if music_rel:
            music_path = (base_dir / music_rel).resolve()
            if not music_path.exists():
                raise SystemExit(f"Erro: musica nao encontrada: {music_path}")
            music_idx = next_input_idx
            next_input_idx += 1
            inputs += ["-stream_loop", "-1", "-i", str(music_path)]
            music_vol = float(manifest.get("music_volume", 0.18))
            filters.append(f"[{voice_idx}:a]aresample=48000,apad,atrim=duration={total_dur:.3f},asplit=2[v_main][v_sc]")
            filters.append(
                f"[{music_idx}:a]aresample=48000,volume={music_vol:.3f},atrim=duration={total_dur:.3f}[m_base];"
                f"[m_base][v_sc]sidechaincompress=threshold=0.02:ratio=6:attack=50:release=400[m_duck];"
                f"[v_main][m_duck]amix=inputs=2:duration=first:normalize=0,"
                f"loudnorm=I=-16:TP=-1.5:LRA=11,atrim=duration={total_dur:.3f},asetpts=PTS-STARTPTS[aout]"
            )
        else:
            filters.append(
                f"[{voice_idx}:a]aresample=48000,apad,loudnorm=I=-16:TP=-1.5:LRA=11,"
                f"atrim=duration={total_dur:.3f},asetpts=PTS-STARTPTS[aout]"
            )

        last_v = "[base]"
        for k, (ov_path, x_expr, y_expr, s_t, e_t) in enumerate(overlay_items):
            ov_idx = next_input_idx + k
            inputs += ["-i", str(ov_path)]
            out_lbl = f"[ov{k}]"
            filters.append(
                f"{last_v}[{ov_idx}:v]overlay=x='{x_expr}':y='{y_expr}':enable='between(t,{s_t:.2f},{e_t:.2f})'{out_lbl}"
            )
            last_v = out_lbl

        cmd = (
            [ffmpeg_bin, "-y", "-v", "error"]
            + inputs
            + [
                "-filter_complex",
                ";".join(filters),
                "-map",
                last_v,
                "-map",
                "[aout]",
                "-t",
                f"{total_dur:.3f}",
                "-c:v",
                "libx264",
                "-preset",
                "medium",
                "-profile:v",
                "high",
                "-pix_fmt",
                "yuv420p",
                "-r",
                str(TARGET_FPS),
                "-b:v",
                "12M",
                "-maxrate",
                "16M",
                "-bufsize",
                "24M",
                "-c:a",
                "aac",
                "-b:a",
                "192k",
                "-ar",
                "48000",
                "-movflags",
                "+faststart",
                str(out_mp4),
            ]
        )
        subprocess.run(cmd, check=True)

    cover_ts = float(manifest.get("cover_timestamp_s", min(1.5, total_dur / 2)))
    cover_path = outdir / f"{slug}-capa.jpg"
    subprocess.run(
        [ffmpeg_bin, "-y", "-v", "error", "-ss", f"{cover_ts:.2f}", "-i", str(out_mp4), "-frames:v", "1", "-q:v", "2", str(cover_path)],
        check=True,
    )

    dense_info = extract_dense_qa(
        out_mp4,
        outdir,
        fps=2.0,
        font_path=font_path,
        grid_name="qa-final-denso.jpg",
    )

    final_probe = probe_media(out_mp4, ffprobe_bin)
    vol_res = subprocess.run(
        [ffmpeg_bin, "-i", str(out_mp4), "-af", "volumedetect", "-f", "null", "-"],
        capture_output=True,
        text=True,
    )
    vol_lines = [ln.split("] ", 1)[-1] for ln in vol_res.stderr.splitlines() if "volume" in ln.lower()]

    report = {
        "slug": slug,
        "product": manifest.get("product"),
        "format": manifest.get("format"),
        "nivel_esteira": manifest.get("nivel_esteira", "Nivel 1"),
        "preflight": preflight,
        "compliance": manifest["compliance"],
        "outputs": {
            "video_mp4": str(out_mp4),
            "capa_jpg": str(cover_path),
            "qa_final_denso": dense_info["grades_geradas"],
        },
        "ffprobe": final_probe,
        "volumedetect": vol_lines,
    }
    report_path = outdir / "relatorio-qa.json"
    report_path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return report


def generate_demo_voice(
    narration_text: str,
    tmp_audio_dir: Path,
    ffmpeg_bin: str,
    demo_offline: bool = False,
) -> tuple[Path, str]:
    """Gera narracao via edge-tts ou fallback sintetico limpo de 31.0s offline."""
    tmp_audio_dir.mkdir(parents=True, exist_ok=True)
    tts_mp3 = tmp_audio_dir / "narracao-demo.mp3"

    if not demo_offline:
        edge_bin = shutil.which("edge-tts")
        cmd = (
            [
                edge_bin,
                "--voice",
                "pt-BR-AntonioNeural",
                "--rate=+0%",
                "--text",
                narration_text,
                "--write-media",
                str(tts_mp3),
            ]
            if edge_bin
            else [
                sys.executable,
                "-m",
                "edge_tts",
                "--voice",
                "pt-BR-AntonioNeural",
                "--rate=+0%",
                "--text",
                narration_text,
                "--write-media",
                str(tts_mp3),
            ]
        )
        try:
            subprocess.run(cmd, check=True, capture_output=True, text=True, timeout=30)
            if tts_mp3.exists() and tts_mp3.stat().st_size > 0:
                return tts_mp3, "edge_tts"
        except (subprocess.SubprocessError, OSError):
            pass

    fallback_wav = tmp_audio_dir / "narracao-demo-sintetica.wav"
    subprocess.run(
        [
            ffmpeg_bin,
            "-y",
            "-v",
            "error",
            "-f",
            "lavfi",
            "-i",
            "sine=frequency=220:sample_rate=48000:duration=31.0",
            "-ac",
            "2",
            "-af",
            "volume=0.25",
            "-c:a",
            "pcm_s16le",
            str(fallback_wav),
        ],
        check=True,
    )
    return fallback_wav, "synthetic_fallback"


def run_demo(
    outdir: Path,
    font_path: str | None,
    demo_offline: bool = False,
) -> dict:
    """Executa teste ponta a ponta sintetico da esteira completa (--demo)."""
    ffmpeg_bin = check_bin("ffmpeg")
    check_bin("ffprobe")

    example_manifest_path = SCRIPTS_DIR / "manifesto-v1.example.json"
    if not example_manifest_path.exists():
        raise SystemExit(f"Erro: manifesto de exemplo nao encontrado em {example_manifest_path}")

    base_manifest = json.loads(example_manifest_path.read_text(encoding="utf-8"))
    demo_manifest = copy.deepcopy(base_manifest)
    outdir.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory() as tmpdir:
        tmp = Path(tmpdir)
        clips_dir = tmp / "clipes"
        qa_dir = tmp / "qa"
        audio_dir = tmp / "audio"
        clips_dir.mkdir(parents=True, exist_ok=True)
        qa_dir.mkdir(parents=True, exist_ok=True)
        audio_dir.mkdir(parents=True, exist_ok=True)

        # 1. Gera 4 clipes MP4 verticais sinteticos de 8s (720x1280, 30 fps)
        unique_clip_names = sorted({Path(c["clip"]).name for c in demo_manifest.get("cuts", [])})
        generated_clips: list[Path] = []
        for clip_name in unique_clip_names:
            clip_out = clips_dir / clip_name
            subprocess.run(
                [
                    ffmpeg_bin,
                    "-y",
                    "-v",
                    "error",
                    "-f",
                    "lavfi",
                    "-i",
                    "testsrc2=size=720x1280:rate=30:duration=8",
                    "-c:v",
                    "libx264",
                    "-pix_fmt",
                    "yuv420p",
                    str(clip_out),
                ],
                check=True,
            )
            generated_clips.append(clip_out)

        # 2. Gera narracao de teste e trilha instrumental sintetica de 10s para ducking
        voice_path, audio_mode = generate_demo_voice(
            demo_manifest["narration_text"],
            audio_dir,
            ffmpeg_bin,
            demo_offline=demo_offline,
        )
        music_path = audio_dir / "trilha-demo.wav"
        subprocess.run(
            [
                ffmpeg_bin,
                "-y",
                "-v",
                "error",
                "-f",
                "lavfi",
                "-i",
                "sine=frequency=110:sample_rate=48000:duration=10.0",
                "-ac",
                "2",
                "-af",
                "volume=0.25",
                "-c:a",
                "pcm_s16le",
                str(music_path),
            ],
            check=True,
        )

        # 3. Roda qa_denso.py nos clipes sinteticos e preenche qa-checklist-fisica.json
        scan_results = [extract_dense_qa(c, qa_dir, fps=2.0, font_path=font_path) for c in generated_clips]
        checklist_path = qa_dir / "qa-checklist-fisica.json"
        qa_data = update_checklist(checklist_path, scan_results)
        for clip_entry in qa_data.get("clipes", {}).values():
            clip_entry["produto_identico_ao_anuncio"] = True
            clip_entry["subpeca_estavel"] = True
            clip_entry["sem_interpenetracao_mao"] = True
            clip_entry["escala_e_material_fieis"] = True
            clip_entry["ancora_continuidade_ok"] = True
            clip_entry["aprovado_para_corte"] = True
            clip_entry["janelas_limpas"] = [[0.0, 8.0]]
        checklist_path.write_text(json.dumps(qa_data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

        # 4. Ajusta caminhos relativos no manifesto da demo e roda lint + validacao + montagem
        for cut in demo_manifest.get("cuts", []):
            cut["clip"] = f"clipes/{Path(cut['clip']).name}"
        demo_manifest["voice_file"] = f"audio/{voice_path.name}"
        demo_manifest["music_file"] = f"audio/{music_path.name}"
        demo_manifest["qa_checklist_path"] = "qa/qa-checklist-fisica.json"

        preflight = validate_manifest(demo_manifest, tmp)
        report = assemble_video(demo_manifest, tmp, outdir, preflight, font_path)
        report["demo_mode"] = True
        report["audio_mode"] = audio_mode
        (outdir / "relatorio-qa.json").write_text(
            json.dumps(report, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        return report


def main() -> None:
    parser = argparse.ArgumentParser(description="Montador deterministico oficial do Bloco 6.")
    parser.add_argument("--manifest", default=None, help="Caminho do manifesto JSON v1 (opcional com --demo).")
    parser.add_argument("--outdir", required=True, help="Diretorio de saida da peca montada.")
    parser.add_argument("--font", default=None, help="Caminho opcional de fonte TrueType (.ttf).")
    parser.add_argument("--allow-ppm-margin", action="store_true", help="Depuracao: amplia margem de PPM para 155-190.")
    parser.add_argument("--dry-run", action="store_true", help="Executa todas as travas pre-render sem chamar FFmpeg.")
    parser.add_argument("--mock-voice-duration", type=float, default=None, help="Usado apenas com --dry-run para validar schema sem arquivo de audio.")
    parser.add_argument("--demo", action="store_true", help="Roda fluxo sintetico ponta a ponta usando manifesto-v1.example.json.")
    parser.add_argument("--demo-offline", action="store_true", help="Usado com --demo para pular edge-tts e usar audio sintetico offline.")
    args = parser.parse_args()

    outdir = Path(args.outdir).resolve()
    font_path = find_font_path(args.font)

    if args.demo:
        report = run_demo(outdir, font_path, demo_offline=args.demo_offline)
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return

    if not args.manifest:
        parser.error("Informe --manifest <arquivo.json> (ou use --demo).")

    manifest_path = Path(args.manifest).resolve()
    base_dir = manifest_path.parent
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))

    preflight = validate_manifest(
        manifest,
        base_dir,
        allow_ppm_margin=args.allow_ppm_margin,
        mock_voice_duration_s=args.mock_voice_duration if args.dry_run else None,
    )

    if args.dry_run:
        print(json.dumps({"dry_run": "PASS", "preflight": preflight}, ensure_ascii=False, indent=2))
        return

    report = assemble_video(manifest, base_dir, outdir, preflight, font_path)
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
