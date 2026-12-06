#!/usr/bin/env python3
"""
check_parado.py — Medidor de Ritmo Visual (Regra dos 2 segundos para Motions)

Analisa um arquivo MP4 de motion graphics comparando cada quadro com 0.5s antes
em baixa resolução (64x36 em tons de cinza com blur leve).
Retorna código de saída 1 se encontrar qualquer trecho visualmente parado por
mais de --lim segundos (padrão: 2.0s).

Uso:
  python3 scripts/check_parado.py caminho/do/motion.mp4 [--lim 2.0] [--thr 1.8]
"""

import argparse
import subprocess
import sys
from pathlib import Path

FPS = 10
W, H = 64, 36


def extract_gray_frames(path: Path) -> list[bytes]:
    cmd = [
        "ffmpeg", "-v", "error",
        "-i", str(path),
        "-vf", f"fps={FPS},scale={W}:{H}:flags=area,gblur=sigma=1",
        "-f", "rawvideo",
        "-pix_fmt", "gray",
        "-",
    ]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    frame_size = W * H
    return [raw[i : i + frame_size] for i in range(0, len(raw) - frame_size + 1, frame_size)]


def main() -> None:
    parser = argparse.ArgumentParser(description="Verifica se há trechos estáticos acima do limite em um MP4 de motion.")
    parser.add_argument("video", help="Caminho do arquivo MP4")
    parser.add_argument("--lim", type=float, default=2.0, help="Limite máximo parado em segundos (padrão: 2.0)")
    parser.add_argument("--thr", type=float, default=1.8, help="Sensibilidade de mudança entre quadros (padrão: 1.8)")
    args = parser.parse_args()

    path = Path(args.video).expanduser().resolve()
    if not path.exists():
        print(f"Erro: arquivo não encontrado: {path}", file=sys.stderr)
        sys.exit(1)

    frames = extract_gray_frames(path)
    lag = FPS // 2
    activity = []
    for i in range(len(frames)):
        if i < lag:
            activity.append(99.0)
            continue
        p, q = frames[i], frames[i - lag]
        activity.append(sum(abs(a - b) for a, b in zip(p, q)) / len(p))

    alive = [False] * len(frames)
    for i, val in enumerate(activity):
        if val > args.thr:
            for j in range(max(0, i - lag), i + 1):
                alive[j] = True

    runs, start = [], None
    for i, is_alive in enumerate(alive + [True]):
        if not is_alive and start is None:
            start = i
        elif is_alive and start is not None:
            runs.append((start / FPS, i / FPS))
            start = None

    dur = len(frames) / FPS
    longest = max((b - a for a, b in runs), default=0.0)
    violations = [(a, b) for a, b in runs if (b - a) > args.lim]

    if violations:
        ranges = ", ".join(f"{a:.1f}s–{b:.1f}s" for a, b in violations)
        print(f"❌ {path.name}: {dur:.1f}s | maior trecho parado: {longest:.1f}s (limite {args.lim}s) → {ranges}")
        sys.exit(1)
    else:
        print(f"✅ {path.name}: {dur:.1f}s | maior trecho parado: {longest:.1f}s (ok ≤ {args.lim}s)")


if __name__ == "__main__":
    main()
