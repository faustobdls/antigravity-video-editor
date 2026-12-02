#!/usr/bin/env python3
"""
reframe.py — Extrator de Cortes Verticais (16:9 → 9:16)

Recorta um trecho de um vídeo horizontal (base_cut.mp4) em formato vertical
1080x1920 (Shorts / Reels / TikTok) e gera a transcrição e legendas .srt
recalculadas a partir de 0.0s para esse corte.
"""

import argparse
import json
import subprocess
import sys
from pathlib import Path

from apply_cuts import group_captions, write_srt


def main() -> None:
    parser = argparse.ArgumentParser(description="Extrai corte vertical 9:16 (1080x1920) de um vídeo horizontal.")
    parser.add_argument("--input", "-i", required=True, help="Vídeo base horizontal (ex: base_cut.mp4)")
    parser.add_argument("--output-dir", "-o", required=True, help="Pasta de saída do corte vertical")
    parser.add_argument("--start", "-s", type=float, required=True, help="Início do trecho em segundos")
    parser.add_argument("--end", "-e", type=float, required=True, help="Fim do trecho em segundos")
    parser.add_argument("--transcript", "-t", help="Opcional: transcript_synced.json do vídeo base")
    parser.add_argument(
        "--focus-x",
        type=float,
        default=0.5,
        help="Posição horizontal do enquadramento (0.0 = esquerda, 0.5 = centro, 1.0 = direita; padrão: 0.5)",
    )
    parser.add_argument("--crf", type=int, default=18, help="Qualidade H.264 (padrão: 18)")
    args = parser.parse_args()

    if args.end <= args.start:
        print("Erro: --end precisa ser maior que --start.", file=sys.stderr)
        sys.exit(1)

    input_path = Path(args.input).expanduser().resolve()
    out_dir = Path(args.output_dir).expanduser().resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    duration = round(args.end - args.start, 3)
    out_video = out_dir / "short_base.mp4"

    # Crop central (ou deslocado por focus_x) preservando altura total para 9:16, depois escala para 1080x1920
    focus = max(0.0, min(1.0, args.focus_x))
    vf = f"crop=ih*9/16:ih:(iw-ih*9/16)*{focus:.3f}:0,scale=1080:1920:flags=lanczos"

    cmd = [
        "ffmpeg", "-y",
        "-ss", f"{args.start:.3f}",
        "-to", f"{args.end:.3f}",
        "-i", str(input_path),
        "-vf", vf,
        "-c:v", "libx264",
        "-preset", "fast",
        "-crf", str(args.crf),
        "-pix_fmt", "yuv420p",
        "-c:a", "aac",
        "-b:a", "192k",
        "-movflags", "+faststart",
        str(out_video),
    ]
    print(f"[1/2] Gerando corte vertical 9:16 ({duration:.2f}s)...")
    subprocess.run(cmd, check=True)

    if args.transcript:
        print("[2/2] Recortando legendas sincronizadas para o Short...")
        t_data = json.loads(Path(args.transcript).expanduser().resolve().read_text(encoding="utf-8"))
        words = []
        for w in t_data.get("words", []):
            mid = (w["start"] + w["end"]) / 2.0
            if args.start <= mid <= args.end:
                words.append({
                    "word": w["word"],
                    "start": round(max(0.0, w["start"] - args.start), 3),
                    "end": round(min(duration, w["end"] - args.start), 3),
                    "prob": w.get("prob", 1.0),
                })
        groups = group_captions(words, max_words=3, max_chars=20)
        (out_dir / "captions_groups.json").write_text(
            json.dumps(groups, indent=2, ensure_ascii=False), encoding="utf-8"
        )
        write_srt(groups, out_dir / "captions.srt")
        print(f"Legendas salvas: {len(groups)} blocos em {out_dir}")

    print(f"\nPronto! Corte vertical salvo em: {out_video}")


if __name__ == "__main__":
    main()
