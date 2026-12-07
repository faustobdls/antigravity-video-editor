#!/usr/bin/env python3
"""
apply_cuts.py — Etapa 3 do Método Antigravity Video Editor (100% Local e Grátis)

Aplica um arquivo cuts.json (lista de trechos 'keep') no vídeo bruto usando FFmpeg,
normaliza o áudio da voz (padrão YouTube -14 LUFS) e recalcula automaticamente todos
os timestamps das palavras e legendas para o novo vídeo cortado.

Saídas geradas em --output-dir:
  - base_cut.mp4            : vídeo limpo (sem silêncios nem erros de fala)
  - transcript_synced.json  : transcrição palavra-por-palavra sincronizada com base_cut.mp4
  - captions.srt            : arquivo .srt pronto para YouTube (CC)
  - captions_groups.json    : grupos curtos (3–5 palavras) prontos para legendas animadas no HyperFrames
"""

import argparse
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path


def format_srt_ts(seconds: float) -> str:
    ms = int(round(max(0.0, seconds) * 1000))
    hours = ms // 3_600_000
    ms %= 3_600_000
    mins = ms // 60_000
    ms %= 60_000
    secs = ms // 1000
    ms %= 1000
    return f"{hours:02d}:{mins:02d}:{secs:02d},{ms:03d}"


def normalize_keep_intervals(keeps: list[dict], merge_threshold: float = 0.08) -> list[dict]:
    cleaned = sorted(
        [(float(k["start"]), float(k["end"])) for k in keeps if float(k["end"]) - float(k["start"]) > 0.05],
        key=lambda x: x[0],
    )
    merged: list[list[float]] = []
    for s, e in cleaned:
        if merged and s <= merged[-1][1] + merge_threshold:
            merged[-1][1] = max(merged[-1][1], e)
        else:
            merged.append([s, e])
    return [{"start": round(s, 3), "end": round(e, 3), "duration": round(e - s, 3)} for s, e in merged]


def remap_words(raw_transcript: dict, keeps: list[dict]) -> list[dict]:
    """Recalcula timestamps de todas as palavras mantidas para a nova timeline contínua."""
    all_words = []
    for seg in raw_transcript.get("segments", []):
        for w in seg.get("words", []):
            all_words.append(w)

    synced_words = []
    cursor = 0.0
    for clip in keeps:
        c_start, c_end = clip["start"], clip["end"]
        for w in all_words:
            mid = (w["start"] + w["end"]) / 2.0
            if c_start <= mid <= c_end:
                new_start = cursor + max(0.0, w["start"] - c_start)
                new_end = cursor + min(c_end - c_start, w["end"] - c_start)
                if new_end <= new_start:
                    new_end = new_start + 0.05
                synced_words.append({
                    "word": w["word"],
                    "start": round(new_start, 3),
                    "end": round(new_end, 3),
                    "prob": w.get("prob", 1.0),
                })
        cursor += (c_end - c_start)

    return synced_words


def group_captions(words: list[dict], max_words: int = 4, max_chars: int = 28, max_gap: float = 0.45) -> list[dict]:
    """Agrupa palavras em blocos curtos ideais para legendas dinâmicas (Shorts/Reels e YouTube)."""
    groups = []
    current: list[dict] = []

    def flush() -> None:
        if not current:
            return
        text = " ".join(w["word"] for w in current).strip()
        groups.append({
            "id": len(groups) + 1,
            "start": current[0]["start"],
            "end": current[-1]["end"],
            "duration": round(current[-1]["end"] - current[0]["start"], 3),
            "text": text,
            "words": current.copy(),
        })
        current.clear()

    for w in words:
        if current:
            gap = w["start"] - current[-1]["end"]
            tentative_text = " ".join([x["word"] for x in current] + [w["word"]])
            ends_sentence = current[-1]["word"].endswith((".", "!", "?", ";"))
            if (
                len(current) >= max_words
                or len(tentative_text) > max_chars
                or gap > max_gap
                or ends_sentence
            ):
                flush()
        current.append(w)
    flush()
    return groups


def write_srt(groups: list[dict], srt_path: Path) -> None:
    lines = []
    for i, g in enumerate(groups, 1):
        lines.append(str(i))
        lines.append(f"{format_srt_ts(g['start'])} --> {format_srt_ts(g['end'])}")
        lines.append(g["text"])
        lines.append("")
    srt_path.write_text("\n".join(lines), encoding="utf-8")


def render_cuts_ffmpeg(
    input_path: Path,
    output_path: Path,
    keeps: list[dict],
    normalize_audio: bool,
    crf: int,
    preset: str,
) -> None:
    filter_lines = []
    concat_inputs = []

    for i, k in enumerate(keeps):
        s, e = k["start"], k["end"]
        filter_lines.append(f"[0:v]trim=start={s}:end={e},setpts=PTS-STARTPTS[v{i}];")
        # Micro fade-in/out de 8ms no áudio para eliminar qualquer estalo nos cortes
        dur = max(0.05, e - s)
        fade_d = min(0.008, dur / 4.0)
        fade_out_start = max(0.0, dur - fade_d)
        filter_lines.append(
            f"[0:a]atrim=start={s}:end={e},asetpts=PTS-STARTPTS,"
            f"afade=t=in:st=0:d={fade_d:.4f},afade=t=out:st={fade_out_start:.4f}:d={fade_d:.4f}[a{i}];"
        )
        concat_inputs.append(f"[v{i}][a{i}]")

    n = len(keeps)
    filter_lines.append(f"{''.join(concat_inputs)}concat=n={n}:v=1:a=1[vout][araw];")

    if normalize_audio:
        # Limpeza leve de graves (rumble < 80Hz) + normalização padrão YouTube (-14 LUFS)
        filter_lines.append(
            "[araw]highpass=f=80,loudnorm=I=-14:TP=-1.5:LRA=11[aout]"
        )
    else:
        filter_lines.append("[araw]anull[aout]")

    filter_script = "\n".join(filter_lines)

    with tempfile.NamedTemporaryFile("w", suffix=".ffmpeg", delete=False, encoding="utf-8") as tf:
        tf.write(filter_script)
        script_path = Path(tf.name)

    try:
        version_output = subprocess.run(
            ["ffmpeg", "-version"], check=True, capture_output=True, text=True
        ).stdout
        match = re.search(r"ffmpeg version (\d+)\.(\d+)", version_output)
        version = (int(match.group(1)), int(match.group(2))) if match else (0, 0)
        filter_option = "-/filter_complex" if version >= (7, 1) else "-filter_complex_script"
        cmd = [
            "ffmpeg", "-y",
            "-i", str(input_path),
            filter_option, str(script_path),
            "-map", "[vout]",
            "-map", "[aout]",
            "-c:v", "libx264",
            "-preset", preset,
            "-crf", str(crf),
            "-pix_fmt", "yuv420p",
            "-c:a", "aac",
            "-b:a", "192k",
            "-movflags", "+faststart",
            str(output_path),
        ]
        subprocess.run(cmd, check=True)
    finally:
        if script_path.exists():
            script_path.unlink()


def main() -> None:
    parser = argparse.ArgumentParser(description="Aplica cuts.json via FFmpeg e ressincroniza legendas.")
    parser.add_argument("--input", "-i", required=True, help="Vídeo bruto original")
    parser.add_argument("--cuts", "-c", required=True, help="Arquivo cuts.json (ou cuts_auto.json)")
    parser.add_argument("--transcript", "-t", required=True, help="Arquivo transcript_raw.json")
    parser.add_argument("--output-dir", "-o", required=True, help="Pasta de saída")
    parser.add_argument("--no-normalize", action="store_true", help="Desativa normalização de áudio -14 LUFS")
    parser.add_argument("--crf", type=int, default=18, help="Qualidade H.264 (menor = melhor, padrão: 18)")
    parser.add_argument("--preset", default="fast", help="Preset x264 (ultrafast, fast, medium; padrão: fast)")
    parser.add_argument("--max-caption-words", type=int, default=4, help="Máximo de palavras por bloco de legenda (padrão: 4)")
    args = parser.parse_args()

    input_path = Path(args.input).expanduser().resolve()
    cuts_path = Path(args.cuts).expanduser().resolve()
    transcript_path = Path(args.transcript).expanduser().resolve()
    out_dir = Path(args.output_dir).expanduser().resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    cuts_data = json.loads(cuts_path.read_text(encoding="utf-8"))
    raw_transcript = json.loads(transcript_path.read_text(encoding="utf-8"))

    keeps = normalize_keep_intervals(cuts_data.get("keep", []))
    if not keeps:
        print("Erro: nenhum intervalo válido encontrado em 'keep'.", file=sys.stderr)
        sys.exit(1)

    total_new_duration = round(sum(k["duration"] for k in keeps), 3)
    base_cut_path = out_dir / "base_cut.mp4"

    print(f"[1/3] Renderizando {len(keeps)} trechos ({total_new_duration:.2f}s) com FFmpeg...")
    render_cuts_ffmpeg(
        input_path=input_path,
        output_path=base_cut_path,
        keeps=keeps,
        normalize_audio=not args.no_normalize,
        crf=args.crf,
        preset=args.preset,
    )

    print("[2/3] Recalculando timestamps das palavras para a nova timeline...")
    synced_words = remap_words(raw_transcript, keeps)
    caption_groups = group_captions(synced_words, max_words=args.max_caption_words)

    synced_payload = {
        "source_cut": str(base_cut_path),
        "duration": total_new_duration,
        "clips_kept": keeps,
        "words": synced_words,
        "full_text": " ".join(w["word"] for w in synced_words),
    }
    (out_dir / "transcript_synced.json").write_text(
        json.dumps(synced_payload, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    (out_dir / "captions_groups.json").write_text(
        json.dumps(caption_groups, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    print("[3/3] Gerando captions.srt (pronto para YouTube CC)...")
    write_srt(caption_groups, out_dir / "captions.srt")

    print(
        f"\nPronto!\n"
        f"- Vídeo cortado: {base_cut_path} ({total_new_duration:.2f}s)\n"
        f"- Legenda SRT  : {out_dir / 'captions.srt'} ({len(caption_groups)} blocos)\n"
        f"- JSON p/ HF   : {out_dir / 'captions_groups.json'}"
    )


if __name__ == "__main__":
    main()
