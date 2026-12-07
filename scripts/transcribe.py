#!/usr/bin/env python3
"""
transcribe.py — Etapa 1 do Método Antigravity Video Editor (100% Local e Grátis)

Extrai áudio do vídeo bruto, detecta silêncios via FFmpeg e gera transcrição
palavra-por-palavra usando faster-whisper localmente.

Saídas geradas em --output-dir:
  - media_info.json         : metadados técnicos do vídeo (resolução, fps, duração)
  - transcript_raw.json     : transcrição completa com timestamps por palavra + silêncios
  - transcript_readable.md  : transcrição legível com pausas marcadas para revisão/decupagem
  - cuts_auto.json          : rascunho automático de cortes (EDL) removendo apenas silêncios
"""

import argparse
import json
import os
import re
import subprocess
import sys
import wave
from pathlib import Path

MODEL_REVISIONS = {
    "tiny": "d90ca5fe260221311c53c58e660288d3deb8d356",
    "base": "ebe41f70d5b6dfa9166e2c581c45c9c0cfc57b66",
    "small": "536b0662742c02347bc0e980a01041f333bce120",
    "medium": "08e178d48790749d25932bbc082711ddcfdfbc4f",
    "large-v3": "edaa852ec7e145841d8ffdb056a99866b5f0a478",
}


def run_cmd(cmd: list[str], capture: bool = True) -> subprocess.CompletedProcess:
    return subprocess.run(
        cmd,
        stdout=subprocess.PIPE if capture else None,
        stderr=subprocess.PIPE if capture else None,
        text=True,
        check=True,
    )


def format_ts(seconds: float) -> str:
    mins = int(seconds // 60)
    secs = seconds % 60
    return f"{mins:02d}:{secs:05.2f}"


def probe_media(input_path: Path) -> dict:
    cmd = [
        "ffprobe",
        "-v", "quiet",
        "-print_format", "json",
        "-show_format",
        "-show_streams",
        str(input_path),
    ]
    res = run_cmd(cmd)
    data = json.loads(res.stdout)

    video_stream = next((s for s in data.get("streams", []) if s.get("codec_type") == "video"), {})
    audio_stream = next((s for s in data.get("streams", []) if s.get("codec_type") == "audio"), {})

    fps_raw = video_stream.get("r_frame_rate", "30/1")
    num, den = fps_raw.split("/") if "/" in fps_raw else (fps_raw, "1")
    fps = round(float(num) / float(den), 3) if float(den) else 30.0

    width = int(video_stream.get("width", 1920))
    height = int(video_stream.get("height", 1080))
    duration = float(data.get("format", {}).get("duration", 0.0))

    return {
        "file": str(input_path.resolve()),
        "filename": input_path.name,
        "duration": round(duration, 3),
        "width": width,
        "height": height,
        "aspect": "9:16" if height > width else "16:9",
        "fps": fps,
        "has_audio": bool(audio_stream),
        "audio_sample_rate": int(audio_stream.get("sample_rate", 48000)) if audio_stream else None,
    }


def extract_audio_wav(input_path: Path, wav_path: Path) -> None:
    cmd = [
        "ffmpeg", "-y",
        "-i", str(input_path),
        "-vn",
        "-ac", "1",
        "-ar", "16000",
        "-c:a", "pcm_s16le",
        str(wav_path),
    ]
    run_cmd(cmd)


def detect_silences(wav_path: Path, noise_db: float, min_silence: float, duration: float) -> list[dict]:
    cmd = [
        "ffmpeg",
        "-i", str(wav_path),
        "-af", f"silencedetect=noise={noise_db}dB:d={min_silence}",
        "-f", "null", "-",
    ]
    res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    stderr = res.stderr

    silences = []
    current_start = None
    for line in stderr.splitlines():
        m_start = re.search(r"silence_start:\s*([0-9.]+)", line)
        if m_start:
            current_start = float(m_start.group(1))
        m_end = re.search(r"silence_end:\s*([0-9.]+)\s*\|\s*silence_duration:\s*([0-9.]+)", line)
        if m_end and current_start is not None:
            silences.append({
                "start": round(current_start, 3),
                "end": round(float(m_end.group(1)), 3),
                "duration": round(float(m_end.group(2)), 3),
            })
            current_start = None

    if current_start is not None and duration > current_start:
        silences.append({
            "start": round(current_start, 3),
            "end": round(duration, 3),
            "duration": round(duration - current_start, 3),
        })
    return silences


def build_auto_cuts(segments: list[dict], duration: float, pad: float, merge_gap: float) -> list[dict]:
    """Cria lista de trechos a MANTER com base nas falas detectadas + margem de respiro."""
    if not segments:
        return [{"start": 0.0, "end": round(duration, 3), "reason": "sem falas detectadas"}]

    raw_keeps = []
    for seg in segments:
        words = seg.get("words") or []
        s = words[0]["start"] if words else seg["start"]
        e = words[-1]["end"] if words else seg["end"]
        raw_keeps.append([max(0.0, s - pad), min(duration, e + pad)])

    merged = []
    for s, e in raw_keeps:
        if merged and s - merged[-1][1] <= merge_gap:
            merged[-1][1] = max(merged[-1][1], e)
        else:
            merged.append([s, e])

    return [
        {
            "id": i + 1,
            "start": round(s, 3),
            "end": round(e, 3),
            "duration": round(e - s, 3),
        }
        for i, (s, e) in enumerate(merged)
        if (e - s) >= 0.15
    ]


def write_readable_markdown(segments: list[dict], media_info: dict, md_path: Path) -> None:
    lines = [
        f"# Transcrição Bruta — {media_info['filename']}",
        "",
        f"- **Duração original:** {format_ts(media_info['duration'])} ({media_info['duration']}s)",
        f"- **Resolução:** {media_info['width']}x{media_info['height']} ({media_info['aspect']}) @ {media_info['fps']} fps",
        "",
        "---",
        "",
        "## Segmentos com timestamps",
        "",
    ]

    prev_end = 0.0
    for idx, seg in enumerate(segments, 1):
        gap = seg["start"] - prev_end
        if gap >= 0.6:
            lines.append(f"> *[PAUSA / SILÊNCIO: {gap:.2f}s — {format_ts(prev_end)} → {format_ts(seg['start'])}]*")
            lines.append("")
        lines.append(f"**[{idx:03d}] `{format_ts(seg['start'])} → {format_ts(seg['end'])}`** ({seg['start']:.2f}s–{seg['end']:.2f}s)")
        lines.append(f"{seg['text'].strip()}")
        lines.append("")
        prev_end = seg["end"]

    tail_gap = media_info["duration"] - prev_end
    if tail_gap >= 0.6:
        lines.append(f"> *[SILÊNCIO FINAL: {tail_gap:.2f}s — {format_ts(prev_end)} → {format_ts(media_info['duration'])}]*")

    md_path.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Transcreve vídeo localmente (faster-whisper) e mapeia silêncios.")
    parser.add_argument("--input", "-i", required=True, help="Caminho do vídeo bruto (.mp4, .mov, .mkv)")
    parser.add_argument("--output-dir", "-o", required=True, help="Pasta de saída para os arquivos de análise")
    parser.add_argument("--model", "-m", choices=("tiny", "base", "small", "medium", "large-v3"), default="small", help="Modelo Whisper local: tiny, base, small, medium, large-v3 (padrão: small)")
    parser.add_argument("--language", "-l", default="pt", help="Idioma do áudio (padrão: pt)")
    parser.add_argument("--silence-db", type=float, default=-35.0, help="Limiar de silêncio em dB (padrão: -35)")
    parser.add_argument("--min-silence", type=float, default=0.55, help="Duração mínima de silêncio em segundos (padrão: 0.55)")
    parser.add_argument("--pad", type=float, default=0.12, help="Margem de respiro antes/depois da fala em segundos (padrão: 0.12)")
    parser.add_argument("--merge-gap", type=float, default=0.35, help="Une segmentos cuja pausa entre eles seja menor que isso (padrão: 0.35)")
    args = parser.parse_args()

    input_path = Path(args.input).expanduser().resolve()
    if not input_path.exists():
        print(f"Erro: arquivo não encontrado: {input_path}", file=sys.stderr)
        sys.exit(1)

    out_dir = Path(args.output_dir).expanduser().resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    print(f"[1/4] Lendo metadados de {input_path.name}...")
    media_info = probe_media(input_path)
    if not media_info["has_audio"]:
        print("Erro: o vídeo não possui faixa de áudio.", file=sys.stderr)
        sys.exit(1)
    (out_dir / "media_info.json").write_text(json.dumps(media_info, indent=2, ensure_ascii=False), encoding="utf-8")

    wav_path = out_dir / "audio_16k.wav"
    print("[2/4] Extraindo áudio 16kHz mono e detectando silêncios via FFmpeg...")
    extract_audio_wav(input_path, wav_path)
    silences = detect_silences(wav_path, args.silence_db, args.min_silence, media_info["duration"])

    print(f"[3/4] Transcrevendo localmente com faster-whisper (modelo='{args.model}', idioma='{args.language}')...")
    try:
        import numpy as np
        from faster_whisper import WhisperModel
        from faster_whisper.utils import download_model
    except ImportError:
        print("Erro: faster-whisper não instalado. Rode ./scripts/setup.sh ou ative o .venv.", file=sys.stderr)
        sys.exit(1)

    with wave.open(str(wav_path), "rb") as wf:
        raw_pcm = wf.readframes(wf.getnframes())
    audio_array = np.frombuffer(raw_pcm, dtype=np.int16).astype(np.float32) / 32768.0

    model_path = download_model(args.model, revision=MODEL_REVISIONS[args.model])
    model = WhisperModel(model_path, device="auto", compute_type="int8")
    segments_iter, info = model.transcribe(
        audio_array,
        language=args.language,
        word_timestamps=True,
        vad_filter=True,
        vad_parameters={"min_silence_duration_ms": int(args.min_silence * 1000)},
    )

    segments = []
    for idx, seg in enumerate(segments_iter, 1):
        words = []
        if seg.words:
            for w in seg.words:
                words.append({
                    "word": w.word.strip(),
                    "start": round(float(w.start), 3),
                    "end": round(float(w.end), 3),
                    "prob": round(float(w.probability), 3),
                })
        segments.append({
            "id": idx,
            "start": round(float(seg.start), 3),
            "end": round(float(seg.end), 3),
            "text": seg.text.strip(),
            "words": words,
        })

    print("[4/4] Salvando transcrição, guia legível e rascunho cuts_auto.json...")
    transcript_data = {
        "media": media_info,
        "model": args.model,
        "model_revision": MODEL_REVISIONS[args.model],
        "language": info.language,
        "language_probability": round(float(info.language_probability), 3),
        "silences": silences,
        "segments": segments,
    }
    (out_dir / "transcript_raw.json").write_text(
        json.dumps(transcript_data, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    write_readable_markdown(segments, media_info, out_dir / "transcript_readable.md")

    auto_cuts = {
        "source": str(input_path),
        "original_duration": media_info["duration"],
        "notes": "Gerado automaticamente removendo silêncios. Edite a lista 'keep' para remover erros de fala e takes repetidos.",
        "keep": build_auto_cuts(segments, media_info["duration"], args.pad, args.merge_gap),
    }
    kept_total = round(sum(c["duration"] for c in auto_cuts["keep"]), 3)
    auto_cuts["kept_duration"] = kept_total
    auto_cuts["removed_duration"] = round(media_info["duration"] - kept_total, 3)

    (out_dir / "cuts_auto.json").write_text(
        json.dumps(auto_cuts, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    # Remove WAV temporário para economizar espaço
    if wav_path.exists():
        wav_path.unlink()

    print(
        f"\nConcluído! {len(segments)} segmentos transcritos.\n"
        f"Duração original: {format_ts(media_info['duration'])} → "
        f"Pré-corte automático: {format_ts(kept_total)} "
        f"(economia de {auto_cuts['removed_duration']:.1f}s)\n"
        f"Arquivos salvos em: {out_dir}"
    )


if __name__ == "__main__":
    main()
