#!/usr/bin/env python3
"""
audit_cuts.py — Rede de Segurança da Decupagem (Rough-Cut QA)

Analisa cuts.json contra transcript_raw.json (palavras + silêncios reais do FFmpeg)
antes do render final e aponta:
  1. Repetições de palavras/frases e false starts que passaram despercebidos
  2. Muletas isoladas (éé, hum, ahn)
  3. Silêncios reais >= --max-silence (padrão 0.38s) que ainda sobraram dentro de 'keep'

Opcionalmente (--auto-trim-silences), divide automaticamente os trechos 'keep'
nos silêncios reais >= --max-silence preservando margem natural (--pad, padrão 0.09s).

Uso:
  .venv/bin/python scripts/audit_cuts.py -c work/cuts.json -t work/transcript_raw.json
  .venv/bin/python scripts/audit_cuts.py -c work/cuts.json -t work/transcript_raw.json --auto-trim-silences -o work/cuts.json
"""

import argparse
import json
import re
import sys
from pathlib import Path

FILLERS = {"éé", "ééé", "eh", "hum", "humm", "ahn", "ahm", "hã", "ãh"}


def clean_token(word: str) -> str:
    return re.sub(r"[^\wáàâãéêíóôõúç]", "", word.lower())


def fmt_ts(sec: float) -> str:
    m = int(sec // 60)
    s = sec % 60
    return f"{m:02d}:{s:05.2f}"


def words_in_keeps(raw: dict, keeps: list[dict]) -> list[dict]:
    all_words = [w for seg in raw.get("segments", []) for w in seg.get("words", [])]
    kept = []
    for k in keeps:
        s, e = float(k["start"]), float(k["end"])
        for w in all_words:
            mid = (w["start"] + w["end"]) / 2.0
            if s <= mid <= e:
                kept.append(w)
    return kept


def find_repetitions(kept_words: list[dict]) -> list[dict]:
    """Detecta repetições imediatas (1-grama duplicado ou 2-4 gramas repetidos em <= 8s)."""
    alerts = []
    tokens = [clean_token(w["word"]) for w in kept_words]
    n = len(tokens)
    seen_until = -1

    for i in range(n):
        if i <= seen_until or not tokens[i]:
            continue

        # 1) Frase/sequência de 2 a 5 palavras repetida logo à frente (dentro de 12 palavras / 8s)
        found = False
        for gram in (4, 3, 2):
            if i + gram > n:
                continue
            seq = tokens[i : i + gram]
            if any(not t for t in seq):
                continue
            for j in range(i + gram, min(n - gram + 1, i + 16)):
                if kept_words[j]["start"] - kept_words[i]["end"] > 8.0:
                    break
                if tokens[j : j + gram] == seq:
                    snippet = " ".join(w["word"] for w in kept_words[i : j + gram])
                    alerts.append({
                        "type": "repeticao_frase",
                        "start": kept_words[i]["start"],
                        "end": kept_words[j + gram - 1]["end"],
                        "text": snippet,
                    })
                    seen_until = j + gram - 1
                    found = True
                    break
            if found:
                break

        if found:
            continue

        # 2) Palavra idêntica repetida em seguida (gaguejo: "não, não" / "vai, vai")
        if i + 1 < n and tokens[i] == tokens[i + 1] and len(tokens[i]) >= 2:
            if kept_words[i + 1]["start"] - kept_words[i]["end"] <= 1.2:
                alerts.append({
                    "type": "gaguejo",
                    "start": kept_words[i]["start"],
                    "end": kept_words[i + 1]["end"],
                    "text": f"{kept_words[i]['word']} {kept_words[i + 1]['word']}",
                })
                seen_until = i + 1
                continue

        # 3) Muleta escrita isolada
        if tokens[i] in FILLERS:
            alerts.append({
                "type": "muleta",
                "start": kept_words[i]["start"],
                "end": kept_words[i]["end"],
                "text": kept_words[i]["word"],
            })

    return alerts


def find_residual_silences(raw: dict, keeps: list[dict], max_silence: float) -> list[dict]:
    """Encontra vãos reais >= max_silence entre palavras consecutivas dentro dos trechos mantidos.
    Nunca corta no meio de uma palavra detectada pelo Whisper."""
    issues = []
    all_words = [w for seg in raw.get("segments", []) for w in seg.get("words", [])]

    # 1) Vãos entre palavras consecutivas dentro do mesmo trecho keep (100% seguro: nunca corta palavra)
    for k in keeps:
        ks, ke = float(k["start"]), float(k["end"])
        kw = [w for w in all_words if ks <= (w["start"] + w["end"]) / 2.0 <= ke]
        for a, b in zip(kw, kw[1:]):
            gap = b["start"] - a["end"]
            if gap >= max_silence:
                issues.append({
                    "start": round(a["end"], 3),
                    "end": round(b["start"], 3),
                    "duration": round(gap, 3),
                    "source": "word_gap",
                })

    # 2) Silêncios físicos do FFmpeg apenas quando NÃO sobrepõem nenhuma palavra transcrita
    for sil in raw.get("silences", []):
        ss, se = float(sil["start"]), float(sil["end"])
        overlaps_word = any(w["start"] < se and w["end"] > ss for w in all_words)
        if overlaps_word:
            continue
        for k in keeps:
            ks, ke = float(k["start"]), float(k["end"])
            ov_s, ov_e = max(ss, ks), min(se, ke)
            if ov_e - ov_s >= max_silence:
                already = any(abs(x["start"] - ov_s) < 0.25 for x in issues)
                if not already:
                    issues.append({
                        "start": round(ov_s, 3),
                        "end": round(ov_e, 3),
                        "duration": round(ov_e - ov_s, 3),
                        "source": "ffmpeg_silence",
                    })

    issues.sort(key=lambda x: x["start"])
    return issues


def trim_silences_from_keeps(keeps: list[dict], silences: list[dict], pad: float) -> list[dict]:
    """Recorta silêncios internos >= max_silence dos intervalos keep preservando margem pad."""
    result = [[float(k["start"]), float(k["end"])] for k in keeps]
    for sil in silences:
        cut_s = sil["start"] + pad
        cut_e = sil["end"] - pad
        if cut_e <= cut_s + 0.05:
            continue
        new_res = []
        for s, e in result:
            if cut_e <= s or cut_s >= e:
                new_res.append([s, e])
            else:
                if cut_s > s + 0.15:
                    new_res.append([s, cut_s])
                if cut_e < e - 0.15:
                    new_res.append([cut_e, e])
        result = new_res

    return [
        {"id": i + 1, "start": round(s, 3), "end": round(e, 3), "duration": round(e - s, 3)}
        for i, (s, e) in enumerate(result)
        if (e - s) >= 0.20
    ]


def main() -> None:
    parser = argparse.ArgumentParser(description="Audita cuts.json em busca de repetições, gaguejos e silêncios residuais.")
    parser.add_argument("--cuts", "-c", required=True, help="Caminho para cuts.json")
    parser.add_argument("--transcript", "-t", required=True, help="Caminho para transcript_raw.json")
    parser.add_argument("--max-silence", type=float, default=0.38, help="Silêncio máximo tolerado dentro de um corte (padrão: 0.38s)")
    parser.add_argument("--pad", type=float, default=0.09, help="Margem de respiro ao aparar silêncios (padrão: 0.09s)")
    parser.add_argument("--auto-trim-silences", action="store_true", help="Remove automaticamente silêncios residuais >= --max-silence")
    parser.add_argument("--output", "-o", help="Onde salvar o cuts.json aparado (padrão: sobrescreve --cuts se --auto-trim-silences)")
    args = parser.parse_args()

    cuts_path = Path(args.cuts).expanduser().resolve()
    raw_path = Path(args.transcript).expanduser().resolve()

    cuts_data = json.loads(cuts_path.read_text(encoding="utf-8"))
    raw = json.loads(raw_path.read_text(encoding="utf-8"))
    keeps = cuts_data.get("keep", [])

    kept_words = words_in_keeps(raw, keeps)
    reps = find_repetitions(kept_words)
    sils = find_residual_silences(raw, keeps, args.max_silence)

    print(f"=== Auditoria de Cortes ({cuts_path.name}) ===")
    print(f"Trechos: {len(keeps)} | Duração atual: {sum(k['duration'] for k in keeps):.1f}s")
    print()

    if reps:
        print(f"⚠️  {len(reps)} possível(is) repetição/gaguejo/muleta encontrada(s):")
        for r in reps:
            print(f"   - [{r['type']}] {fmt_ts(r['start'])}–{fmt_ts(r['end'])} ({r['start']:.2f}s–{r['end']:.2f}s): \"{r['text']}\"")
    else:
        print("✅ Nenhuma repetição ou gaguejo óbvio detectado.")

    print()
    if sils:
        total_sil = sum(x["duration"] for x in sils)
        print(f"⚠️  {len(sils)} silêncio(s) residual(is) >= {args.max_silence}s (total {total_sil:.1f}s):")
        for s in sils[:20]:
            print(f"   - {fmt_ts(s['start'])}–{fmt_ts(s['end'])} ({s['duration']:.2f}s, {s['source']})")
        if len(sils) > 20:
            print(f"   ... e mais {len(sils) - 20} silêncios.")
    else:
        print(f"✅ Nenhum silêncio residual >= {args.max_silence}s.")

    if args.auto_trim_silences and sils:
        new_keeps = trim_silences_from_keeps(keeps, sils, args.pad)
        new_total = round(sum(k["duration"] for k in new_keeps), 3)
        cuts_data["keep"] = new_keeps
        cuts_data["kept_duration"] = new_total
        if "original_duration" in cuts_data:
            cuts_data["removed_duration"] = round(cuts_data["original_duration"] - new_total, 3)
        out_path = Path(args.output).expanduser().resolve() if args.output else cuts_path
        out_path.write_text(json.dumps(cuts_data, indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"\n✂️  Silêncios residuais aparados → {len(new_keeps)} trechos ({new_total:.1f}s) salvos em {out_path}")

    if reps or (sils and not args.auto_trim_silences):
        sys.exit(2)


if __name__ == "__main__":
    main()
